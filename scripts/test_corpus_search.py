#!/usr/bin/env python3
"""corpus_search.py のテスト。

    python -m unittest discover -s scripts -p "test_*.py"

本物の 110MB のコーパスは使わない。週次ビルドで中身が変わるので、それを相手に
すると「順位が変わった」のがコードの変更なのか本文の変更なのか分からなくなる。
一時ディレクトリに同じ形の小さな part ファイルを作って当てる。
"""

import tempfile
import unittest
from pathlib import Path

import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
import corpus_search as cs  # noqa: E402


def block(marker: str, url: str, title: str, body: str, meta: dict | None = None,
          extra_marker: dict | None = None) -> str:
    head = {"url": url, **(extra_marker or {})}
    import json as _json
    lines = [f"<!-- {marker} {_json.dumps(head, ensure_ascii=False, separators=(',', ':'))} -->",
             f"## {title}"]
    for key, value in (meta or {}).items():
        lines.append(f"- {key}: {value}")
    lines += ["", body, f"<!-- /{marker} -->"]
    return "\n".join(lines)


def write_part(path: Path, blocks: list[str]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text("# header\n\n---\n\n" + "\n\n---\n\n".join(blocks) + "\n", "utf-8")


class CorpusFixture(unittest.TestCase):
    """3つの情報源それぞれに1ファイルずつ置いた、本物と同じ形の小さなコーパス。"""

    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.root = Path(self.tmp.name)

        write_part(self.root / "notebooklm_docs/zia/zia_part1.md", [
            block("ZS-ARTICLE", "/zia/about-url-filtering", "About URL Filtering",
                  "The URL Filtering policy consists of rules that allow or block traffic.",
                  {"Source": "https://help.zscaler.com/zia/about-url-filtering",
                   "Product": "Internet & SaaS (ZIA)",
                   "Last modified": "2026-09-17T04:58Z",
                   "Summary": "How URL Filtering works."}),
            block("ZS-ARTICLE", "/zia/firewall-rules", "Configuring Firewall Rules",
                  "A rule can block traffic. Rules are evaluated in order.",
                  {"Product": "Internet & SaaS (ZIA)"}),
            # 1語しか当たらないのに、その語が題にも本文にも大量に出てくる記事。
            # 頻度を支配的にするとこれが 3 語そろった記事より上に来てしまう
            block("ZS-ARTICLE", "/zia/rule-rule-rule", "Rule Rule Rule Rule Rule",
                  "rule " * 200, {"Product": "Internet & SaaS (ZIA)"}),
        ])
        write_part(self.root / "notebooklm_docs/zpa/zpa_part1.md", [
            block("ZS-ARTICLE", "/zpa/about-connectors", "About App Connectors",
                  "App Connectors broker connections for Private Access.",
                  {"Product": "Private Access (ZPA)"}),
            block("ZS-ARTICLE", "/zpa/deployment-notes", "Deployment Notes",
                  "Deploy connectors in pairs. connectors connectors connectors.",
                  {"Product": "Private Access (ZPA)"}),
        ])
        write_part(self.root / "community_docs/zia/community_zia_part1.md", [
            block("ZS-POST", "https://community.zscaler.com/s/question/123/url-filtering-help",
                  "URL filtering not blocking a site",
                  "Someone asked why URL Filtering did not block a site.",
                  {"Type": "Question", "Last activity": "2024-03-14T09:36:00.000Z"},
                  {"id": "123"}),
        ])
        write_part(self.root
                   / "mslearn_docs/entra/authentication/mslearn_entra_authentication_part1.md", [
            block("MSL-PAGE", "entra/identity/authentication/howto-mfa",
                  "Microsoft Entra の多要素認証を設定する",
                  "多要素認証 (MFA) のエンド ユーザー エクスペリエンスを条件付きアクセスで制御します。",
                  {"Service": "entra-id / authentication", "Article date": "2025-11-05"}),
        ])

    def search(self, query, **kw):
        return cs.search(query, root=self.root, **kw)


class Query(unittest.TestCase):
    def test_terms_are_split_and_lowercased(self):
        self.assertEqual(cs.parse_query("URL Filtering Policy"), ["url", "filtering", "policy"])

    def test_quoted_text_stays_one_term(self):
        self.assertEqual(cs.parse_query('"url filtering" policy'), ["url filtering", "policy"])

    def test_an_empty_query_is_an_error_not_an_empty_result(self):
        for bad in ("", "   ", '""'):
            with self.assertRaises(cs.SearchError):
                cs.parse_query(bad)


class Ranking(CorpusFixture):
    def test_matching_every_term_beats_matching_one_term_often(self):
        """これが順位付けの肝。

        "url filtering rule" で、三語そろう About URL Filtering が、"rule" だけを
        何度も含む Configuring Firewall Rules より上に来ること。頻度を支配的に
        すると、長いだけの記事が常に上に来る。
        """
        hits = self.search("url filtering rule")
        self.assertEqual(hits[0].title, "About URL Filtering")
        self.assertEqual(hits[0].matched_terms, 3)
        # 題にも本文にも "rule" を大量に持つ記事より上であること
        spam = next(h for h in hits if h.title == "Rule Rule Rule Rule Rule")
        self.assertGreater(hits[0].score, spam.score)
        self.assertEqual(spam.matched_terms, 1)

    def test_a_title_match_outranks_a_body_only_match(self):
        """どちらも 1 語しか当たらないので、題に出るかどうかだけで決まる。

        対抗馬のほうが本文の出現回数は多い。
        """
        hits = self.search("connectors")
        self.assertEqual(hits[0].title, "About App Connectors")
        other = next(h for h in hits if h.title == "Deployment Notes")
        self.assertEqual((hits[0].matched_terms, other.matched_terms), (1, 1))
        self.assertGreater(hits[0].score, other.score)

    def test_blocks_matching_nothing_are_not_returned(self):
        self.assertEqual(self.search("zzz-nothing-matches-this"), [])

    def test_limit_is_clamped(self):
        hits = self.search("rule", limit=10_000)
        self.assertLessEqual(len(hits), cs.MAX_LIMIT)


class Filters(CorpusFixture):
    def test_source_filter(self):
        hits = self.search("url filtering", source="community")
        self.assertTrue(hits)
        self.assertEqual({h.source for h in hits}, {"community"})

    def test_an_unknown_source_names_the_valid_ones(self):
        with self.assertRaises(cs.SearchError) as ctx:
            self.search("x", source="zscaler")
        for valid in ("help", "community", "mslearn"):
            self.assertIn(valid, str(ctx.exception))

    def test_category_filter(self):
        self.assertEqual({h.category for h in self.search("rule", category="zia")}, {"zia"})

    def test_an_unknown_category_is_an_error_not_silence(self):
        """綴り違いで 0 件になると「資料が無い」と読めてしまう。"""
        with self.assertRaises(cs.SearchError) as ctx:
            self.search("rule", category="ZIA")
        self.assertIn("zia", str(ctx.exception))

    def test_category_is_scoped_to_the_chosen_source(self):
        hits = self.search("多要素認証", source="mslearn", category="entra/authentication")
        self.assertEqual(len(hits), 1)


class Japanese(CorpusFixture):
    def test_japanese_is_matched_as_a_substring(self):
        """分かち書きしないので、トークナイザを挟むと引けなくなる語を押さえる。"""
        hits = self.search("条件付きアクセス")
        self.assertEqual(len(hits), 1)
        self.assertEqual(hits[0].source, "mslearn")

    def test_a_japanese_term_inside_a_longer_word_still_matches(self):
        self.assertTrue(self.search("多要素"))


class Provenance(CorpusFixture):
    """community の扱いを間違えると、未検証の投稿が公式のように引用される。"""

    def test_community_hits_are_marked_unofficial_and_carry_the_caveat(self):
        hit = self.search("url filtering", source="community")[0]
        self.assertFalse(hit.official)
        self.assertIn("公式見解ではない", hit.note)
        self.assertIn("公式見解ではない", hit.as_dict()["note"])

    def test_help_hits_are_official_and_carry_no_caveat(self):
        hit = self.search("url filtering", source="help")[0]
        self.assertTrue(hit.official)
        self.assertNotIn("note", hit.as_dict())

    def test_community_hits_expose_the_post_date(self):
        # 投稿日が分からないと、何年も前の回答を今の話として読んでしまう
        self.assertEqual(self.search("url filtering", source="community")[0]
                         .as_dict()["last_activity"], "2024-03-14T09:36:00.000Z")


class Urls(CorpusFixture):
    def test_help_paths_become_absolute(self):
        hit = self.search("url filtering", source="help")[0]
        self.assertEqual(hit.url, "https://help.zscaler.com/zia/about-url-filtering")

    def test_mslearn_paths_become_absolute_with_the_locale(self):
        hit = self.search("条件付きアクセス")[0]
        self.assertEqual(
            hit.url,
            "https://learn.microsoft.com/ja-jp/entra/identity/authentication/howto-mfa")

    def test_community_urls_are_already_absolute_and_left_alone(self):
        hit = self.search("url filtering", source="community")[0]
        self.assertEqual(hit.url,
                         "https://community.zscaler.com/s/question/123/url-filtering-help")


class Snippets(CorpusFixture):
    def test_the_snippet_contains_the_match(self):
        hit = self.search("broker", source="help")[0]
        self.assertIn("broker", hit.snippet.lower())

    def test_the_snippet_is_bounded(self):
        hit = self.search("rule", source="help", snippet_chars=60)[0]
        self.assertLessEqual(len(hit.snippet), 60 + 2)  # 前後の省略記号ぶん

    def test_a_metadata_only_match_still_gets_a_snippet(self):
        # "Internet & SaaS" はメタ情報にしか出てこない
        hit = self.search('"internet & saas"', source="help")[0]
        self.assertTrue(hit.snippet)


class Documents(CorpusFixture):
    def test_the_search_id_round_trips_to_the_full_text(self):
        hit = self.search("url filtering", source="help")[0]
        doc = cs.get_document(hit.id, root=self.root)
        self.assertEqual(doc["title"], hit.title)
        self.assertIn("allow or block traffic", doc["text"])
        self.assertEqual(doc["part_file"], "notebooklm_docs/zia/zia_part1.md")

    def test_metadata_comes_back_parsed(self):
        doc = cs.get_document("help:/zia/about-url-filtering", root=self.root)
        self.assertEqual(doc["metadata"]["product"], "Internet & SaaS (ZIA)")
        self.assertEqual(doc["metadata"]["last modified"], "2026-09-17T04:58Z")

    def test_an_id_holding_an_http_url_round_trips(self):
        """community の url は絶対 URL なので id が 'community:https://…' になる。

        id を最後のコロンで割る・全部のコロンで割るといった実装だと、ここだけが
        壊れる (help と mslearn はパスなので気付けない)。
        """
        hit = self.search("url filtering", source="community")[0]
        self.assertTrue(hit.id.startswith("community:https://"))
        doc = cs.get_document(hit.id, root=self.root)
        self.assertEqual(doc["title"], hit.title)
        self.assertEqual(doc["url"], hit.url)

    def test_an_mslearn_id_round_trips(self):
        hit = self.search("条件付きアクセス")[0]
        doc = cs.get_document(hit.id, root=self.root)
        self.assertEqual(doc["title"], hit.title)
        self.assertEqual(doc["category"], "entra/authentication")

    def test_a_malformed_id_says_what_the_shape_is(self):
        with self.assertRaises(cs.SearchError) as ctx:
            cs.get_document("about-url-filtering", root=self.root)
        self.assertIn("<source>:<url>", str(ctx.exception))

    def test_a_missing_document_is_an_error(self):
        with self.assertRaises(cs.SearchError):
            cs.get_document("help:/zia/no-such-article", root=self.root)

    def test_a_url_that_is_a_prefix_of_another_is_not_confused_for_it(self):
        """ファイル内の素朴な文字列一致でファイルを絞ってから、url は完全一致で選ぶ。"""
        doc = cs.get_document("help:/zia/firewall-rules", root=self.root)
        self.assertEqual(doc["title"], "Configuring Firewall Rules")


class Blocks(unittest.TestCase):
    def test_split_block_separates_title_metadata_and_body(self):
        title, meta, body = cs.split_block(
            "## A Title\n- Source: https://x/y\n- Product: ZIA\n\nThe body.\nMore body.")
        self.assertEqual(title, "A Title")
        self.assertEqual(meta, {"source": "https://x/y", "product": "ZIA"})
        self.assertEqual(body, "The body.\nMore body.")

    def test_a_body_bullet_list_is_not_eaten_as_metadata(self):
        # 本文が箇条書きで始まっても、空行より後はすべて本文
        title, meta, body = cs.split_block("## T\n- Product: ZIA\n\n- step one\n- step two")
        self.assertEqual(meta, {"product": "ZIA"})
        self.assertEqual(body, "- step one\n- step two")


class Inventory(CorpusFixture):
    def test_counts_every_source(self):
        inv = cs.inventory(self.root)
        by_id = {s["id"]: s for s in inv["sources"]}
        self.assertEqual(by_id["help"]["documents"], 5)
        self.assertEqual(by_id["community"]["documents"], 1)
        self.assertEqual(by_id["mslearn"]["documents"], 1)
        self.assertEqual(inv["total_documents"], 7)

    def test_help_categories_are_one_level_deep(self):
        inv = cs.inventory(self.root)
        help_source = next(s for s in inv["sources"] if s["id"] == "help")
        self.assertEqual({c["category"] for c in help_source["categories"]}, {"zia", "zpa"})

    def test_mslearn_categories_are_docset_and_category(self):
        """mslearn_docs は <docset>/<category>/ の二階層。深さを間違えると
        カテゴリー名が docset 名に潰れて、絞り込みが効かなくなる。"""
        inv = cs.inventory(self.root)
        ms = next(s for s in inv["sources"] if s["id"] == "mslearn")
        self.assertEqual([c["category"] for c in ms["categories"]], ["entra/authentication"])

    def test_the_community_note_rides_along(self):
        inv = cs.inventory(self.root)
        community = next(s for s in inv["sources"] if s["id"] == "community")
        self.assertFalse(community["official"])
        self.assertIn("公式見解ではない", community["note"])


if __name__ == "__main__":
    unittest.main()
