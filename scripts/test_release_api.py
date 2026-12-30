#!/usr/bin/env python3
"""build_release_api.py のテスト。

    python -m unittest discover -s scripts -p "test_*.py"

ここで押さえているのは、どれも「壊れてもエラーにならない」たぐいの性質:
本文を既定で公開しないこと、週をまたいだ同じ機能が展開先の多いほうに畳まれる
こと、中身が同じなら書き直さないこと。
"""

import json
import os
import sys
import tempfile
import unittest
import unittest.mock
from datetime import date
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import build_release_api as api  # noqa: E402


def fake_deep_link(path, item, window=None):
    return f"https://help.zscaler.com{path}?id={item['id']}"


def make_item(entry_id="1001", *, path="/zia/release-upgrade-summary-2026",
              deployments=None, **kw):
    """digest の build_services が作る item と同じ形。"""
    item = {
        "id": entry_id,
        "title": "URL Filtering Policy Enhancements",
        "description": "<p>You can now <b>pin</b> a rule.</p>",
        "extra": "",
        "kind": "new-features",
        "status": "available",
        "status_label": "GA",
        "version": "6.2",
        # [] と未指定を取り違えると「展開先なし」のテストが素通りする
        "deployments": [{"category": "zscaler.net", "category_id": "128", "date": "2026-12-22"}]
        if deployments is None else deployments,
        "path": path,
        "page_title": "ZIA Release Upgrade Summary (2026)",
        "late": False,
    }
    item.update(kw)
    return item


def make_services(items, *, stem="zia", name="ZIA (Internet & SaaS)",
                  category_label="Cloud", path="/zia/release-upgrade-summary-2026"):
    return {
        stem: {
            "name": name,
            "pages": [{"path": path, "page_title": "ZIA Release Upgrade Summary (2026)",
                       "product_type": "ZIA", "category_label": category_label}],
            "items": items,
        }
    }


WINDOW = (date(2026, 12, 19), date(2026, 12, 25))


class EntryShape(unittest.TestCase):
    def test_deployments_become_targets_and_a_date_range(self):
        item = make_item(deployments=[
            {"category": "zscalerthree.net", "category_id": "130", "date": "2026-12-25"},
            {"category": "zscaler.net", "category_id": "128", "date": "2026-12-22"},
        ])
        entry = api.build_entry(item, product="zia", product_name="ZIA", axis="cloud",
                                url=fake_deep_link(item["path"], item))
        self.assertEqual(entry["targets"], ["zscaler.net", "zscalerthree.net"])
        self.assertEqual(entry["first_deployed"], "2026-12-22")
        self.assertEqual(entry["last_deployed"], "2026-12-25")
        # 展開は日付順。クラウドごとのずれを読み取るのが API の肝なので順序は契約の一部
        self.assertEqual([d["date"] for d in entry["deployments"]],
                         ["2026-12-22", "2026-12-25"])

    def test_id_is_the_page_path_and_entry_id(self):
        entry = api.build_entry(make_item("77"), product="zia", product_name="ZIA",
                                axis="cloud", url="x")
        self.assertEqual(entry["id"], "/zia/release-upgrade-summary-2026#77")
        self.assertEqual(entry["entry_id"], "77")

    def test_summary_is_plain_text_and_capped(self):
        item = make_item(description="<p>" + "あ" * 900 + "</p>")
        entry = api.build_entry(item, product="zia", product_name="ZIA", axis="cloud", url="x")
        self.assertNotIn("<", entry["summary"])
        self.assertLessEqual(len(entry["summary"]), api.SUMMARY_CHARS)
        self.assertTrue(entry["summary"].endswith("…"))

    def test_summary_does_not_leave_a_space_before_punctuation(self):
        item = make_item(description='<p>See <a href="/zia/x">About URL Filtering</a>.</p>')
        entry = api.build_entry(item, product="zia", product_name="ZIA", axis="cloud", url="x")
        self.assertEqual(entry["summary"], "See About URL Filtering.")

    def test_summary_falls_back_to_extra_when_there_is_no_description(self):
        item = make_item(description="", extra="<p>See the admin guide.</p>")
        entry = api.build_entry(item, product="zia", product_name="ZIA", axis="cloud", url="x")
        self.assertEqual(entry["summary"], "See the admin guide.")

    def test_an_entry_with_no_deployments_does_not_crash(self):
        entry = api.build_entry(make_item(deployments=[]), product="zia", product_name="ZIA",
                                axis="cloud", url="x")
        self.assertEqual(entry["first_deployed"], "")
        self.assertEqual(entry["targets"], [])


class Axis(unittest.TestCase):
    def test_zcc_pages_are_keyed_by_os_not_cloud(self):
        self.assertEqual(api.axis_for("Supported OS"), "os")
        self.assertEqual(api.axis_for("Cloud"), "cloud")
        self.assertEqual(api.axis_for(""), "cloud")

    def test_collect_entries_reads_the_axis_off_the_page(self):
        services = make_services([make_item(path="/zscaler-client-connector/x-release-summary-2026")],
                                 stem="zscaler-client-connector", name="ZCC",
                                 category_label="Supported OS",
                                 path="/zscaler-client-connector/x-release-summary-2026")
        entries = api.collect_entries(services, WINDOW, deep_link=fake_deep_link)
        self.assertEqual(entries[0]["axis"], "os")


class BodyIsNotPublished(unittest.TestCase):
    """既定で本文を載せないこと。

    ここが壊れても例外は出ず、Pages に Zscaler のドキュメント全文が並ぶだけに
    なる。notebooklm_docs を公開していないのと同じ理由で、それは起きてはいけない。
    """

    def test_no_body_markdown_by_default(self):
        entries = api.collect_entries(make_services([make_item()]), WINDOW,
                                      deep_link=fake_deep_link, to_markdown=lambda h: "FULL BODY")
        self.assertNotIn("body_markdown", entries[0])
        self.assertNotIn("FULL BODY", json.dumps(entries, ensure_ascii=False))

    def test_full_text_is_opt_in(self):
        entries = api.collect_entries(make_services([make_item()]), WINDOW,
                                      deep_link=fake_deep_link, to_markdown=lambda h: "FULL BODY",
                                      full_text=True)
        self.assertEqual(entries[0]["body_markdown"], "FULL BODY")


class WeekIdentity(unittest.TestCase):
    def test_the_week_is_named_after_its_friday(self):
        # 集計期間は土〜金で ISO 週とずれるので、W番号ではなく締め日で呼ぶ
        self.assertEqual(api.week_id(WINDOW), "2026-12-25")
        self.assertEqual(api.week_path(WINDOW, Path("api")).name, "2026-12-25.json")

    def test_week_document_carries_both_ends(self):
        doc = api.week_document(WINDOW, [api.build_entry(make_item(), product="zia",
                                                         product_name="ZIA", axis="cloud", url="x")])
        self.assertEqual(doc["week"], {"id": "2026-12-25", "start": "2026-12-19",
                                       "end": "2026-12-25"})
        self.assertEqual(doc["total"], 1)
        self.assertEqual(doc["products"], [{"id": "zia", "name": "ZIA", "total": 1}])


def week_doc(end, entries):
    window = (date.fromisoformat(end), date.fromisoformat(end))
    return api.week_document(window, entries)


def entry(entry_id, *, product="zia", name="ZIA", deployments, title="t"):
    return api.build_entry(make_item(entry_id, deployments=deployments, title=title),
                           product=product, product_name=name, axis="cloud", url="x")


class MergeAcrossWeeks(unittest.TestCase):
    def test_the_richer_record_wins(self):
        """同じ機能が別のクラウドに届いた週に再登場する。展開先の多いほうを採る。"""
        first = week_doc("2026-12-18", [entry("1", deployments=[
            {"category": "zscaler.net", "category_id": "128", "date": "2026-12-15"}])])
        second = week_doc("2026-12-25", [entry("1", deployments=[
            {"category": "zscaler.net", "category_id": "128", "date": "2026-12-15"},
            {"category": "zscalerthree.net", "category_id": "130", "date": "2026-12-23"}])])
        merged = api.merge_entries([first, second])
        self.assertEqual(len(merged), 1)
        self.assertEqual(merged[0]["targets"], ["zscaler.net", "zscalerthree.net"])

    def test_a_shrinking_record_does_not_overwrite_a_fuller_one(self):
        rich = week_doc("2026-12-18", [entry("1", deployments=[
            {"category": "zscaler.net", "category_id": "128", "date": "2026-12-15"},
            {"category": "zscalerthree.net", "category_id": "130", "date": "2026-12-16"}])])
        thin = week_doc("2026-12-25", [entry("1", deployments=[
            {"category": "zscaler.net", "category_id": "128", "date": "2026-12-15"}])])
        merged = api.merge_entries([rich, thin])
        self.assertEqual(merged[0]["targets"], ["zscaler.net", "zscalerthree.net"])

    def test_newest_first(self):
        old = week_doc("2026-12-18", [entry("1", title="old", deployments=[
            {"category": "zscaler.net", "category_id": "1", "date": "2026-12-15"}])])
        new = week_doc("2026-12-25", [entry("2", title="new", deployments=[
            {"category": "zscaler.net", "category_id": "1", "date": "2026-12-24"}])])
        self.assertEqual([e["title"] for e in api.merge_entries([old, new])], ["new", "old"])


class Rebuild(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name) / "releases"
        (self.root / "weeks").mkdir(parents=True)
        self.addCleanup(self.tmp.cleanup)

    def write_week(self, end, entries):
        api.write_json(self.root / "weeks" / f"{end}.json", week_doc(end, entries))

    def test_index_products_and_feed_are_built_from_the_week_files(self):
        self.write_week("2026-12-25", [
            entry("1", deployments=[{"category": "zscaler.net", "category_id": "1",
                                     "date": "2026-12-24"}]),
            entry("2", product="zpa", name="ZPA",
                  deployments=[{"category": "zscaler.net", "category_id": "1",
                                "date": "2026-12-23"}]),
        ])
        api.rebuild(self.root)

        index = json.loads((self.root / "index.json").read_text("utf-8"))
        self.assertEqual(index["total_entries"], 2)
        self.assertEqual([w["id"] for w in index["weeks"]], ["2026-12-25"])
        self.assertEqual({p["id"] for p in index["products"]}, {"zia", "zpa"})
        self.assertTrue(index["generated"])

        self.assertTrue((self.root / "products" / "zia.json").exists())
        self.assertTrue((self.root / "products" / "zpa.json").exists())
        feed = json.loads((self.root / "feed.json").read_text("utf-8"))
        self.assertEqual(feed["version"], "https://jsonfeed.org/version/1.1")
        self.assertEqual(len(feed["items"]), 2)
        self.assertEqual(feed["items"][0]["date_published"], "2026-12-24T00:00:00Z")

    def test_weeks_are_listed_newest_first(self):
        for end, eid in (("2026-12-18", "1"), ("2026-12-25", "2"), ("2026-12-11", "3")):
            self.write_week(end, [entry(eid, deployments=[
                {"category": "zscaler.net", "category_id": "1", "date": end}])])
        api.rebuild(self.root)
        index = json.loads((self.root / "index.json").read_text("utf-8"))
        self.assertEqual([w["id"] for w in index["weeks"]],
                         ["2026-12-25", "2026-12-18", "2026-12-11"])

    def test_product_order_follows_the_newest_week(self):
        self.write_week("2026-12-18", [entry("1", product="aem", name="AEM", deployments=[
            {"category": "zscaler.net", "category_id": "1", "date": "2026-12-17"}])])
        self.write_week("2026-12-25", [
            entry("2", deployments=[{"category": "zscaler.net", "category_id": "1",
                                     "date": "2026-12-24"}]),
            entry("3", product="zpa", name="ZPA",
                  deployments=[{"category": "zscaler.net", "category_id": "1",
                                "date": "2026-12-23"}]),
        ])
        api.rebuild(self.root)
        index = json.loads((self.root / "index.json").read_text("utf-8"))
        # 新しい週の並び (digest が並べた順) が先、それ以外は後ろ
        self.assertEqual([p["id"] for p in index["products"]], ["zia", "zpa", "aem"])

    def test_a_product_that_disappears_loses_its_file(self):
        self.write_week("2026-12-18", [entry("1", product="zpa", name="ZPA", deployments=[
            {"category": "zscaler.net", "category_id": "1", "date": "2026-12-17"}])])
        api.rebuild(self.root)
        self.assertTrue((self.root / "products" / "zpa.json").exists())

        (self.root / "weeks" / "2026-12-18.json").unlink()
        self.write_week("2026-12-25", [entry("2", deployments=[
            {"category": "zscaler.net", "category_id": "1", "date": "2026-12-24"}])])
        api.rebuild(self.root)
        self.assertFalse((self.root / "products" / "zpa.json").exists())
        self.assertTrue((self.root / "products" / "zia.json").exists())

    def test_a_corrupt_week_file_is_skipped_not_fatal(self):
        self.write_week("2026-12-25", [entry("1", deployments=[
            {"category": "zscaler.net", "category_id": "1", "date": "2026-12-24"}])])
        (self.root / "weeks" / "broken.json").write_text("{ not json", "utf-8")
        api.rebuild(self.root)
        index = json.loads((self.root / "index.json").read_text("utf-8"))
        self.assertEqual(index["total_entries"], 1)


class StableOutput(unittest.TestCase):
    """中身が同じなら書き直さない。

    毎週タイムスタンプだけが変わるファイルをコミットすると、差分が「本当に
    何か変わったか」を示さなくなる。
    """

    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name) / "releases"
        (self.root / "weeks").mkdir(parents=True)
        self.addCleanup(self.tmp.cleanup)

    def test_write_json_reports_no_change_for_identical_content(self):
        path = self.root / "x.json"
        self.assertTrue(api.write_json(path, {"a": 1}))
        self.assertFalse(api.write_json(path, {"a": 1}))
        self.assertTrue(api.write_json(path, {"a": 2}))

    def test_index_is_not_rewritten_just_to_move_its_timestamp(self):
        api.write_json(self.root / "weeks" / "2026-12-25.json",
                       week_doc("2026-12-25", [entry("1", deployments=[
                           {"category": "zscaler.net", "category_id": "1",
                            "date": "2026-12-24"}])]))
        weeks = api.load_weeks(self.root)
        self.assertTrue(api.write_index(weeks, self.root))
        stamp = json.loads((self.root / "index.json").read_text("utf-8"))["generated"]
        self.assertFalse(api.write_index(weeks, self.root))
        self.assertEqual(json.loads((self.root / "index.json").read_text("utf-8"))["generated"],
                         stamp)

    def test_rebuild_twice_changes_nothing_the_second_time(self):
        api.write_json(self.root / "weeks" / "2026-12-25.json",
                       week_doc("2026-12-25", [entry("1", deployments=[
                           {"category": "zscaler.net", "category_id": "1",
                            "date": "2026-12-24"}])]))
        self.assertTrue(api.rebuild(self.root))
        self.assertEqual(api.rebuild(self.root), [])


class Caps(unittest.TestCase):
    def test_the_feed_is_capped(self):
        entries = [entry(str(n), deployments=[{"category": "zscaler.net", "category_id": "1",
                                               "date": "2026-12-24"}])
                   for n in range(api.FEED_LIMIT + 20)]
        feed = api.feed_document([week_doc("2026-12-25", entries)])
        self.assertEqual(len(feed["items"]), api.FEED_LIMIT)

    def test_a_product_file_reports_the_full_total_even_when_truncated(self):
        entries = [entry(str(n), deployments=[{"category": "zscaler.net", "category_id": "1",
                                               "date": "2026-12-24"}])
                   for n in range(api.PRODUCT_LIMIT + 5)]
        docs = api.product_documents([week_doc("2026-12-25", entries)])
        self.assertEqual(docs["zia"]["total"], api.PRODUCT_LIMIT + 5)
        self.assertEqual(docs["zia"]["returned"], api.PRODUCT_LIMIT)
        self.assertEqual(len(docs["zia"]["entries"]), api.PRODUCT_LIMIT)


class SiteUrl(unittest.TestCase):
    """公開 URL に所有者名を直書きしないこと。

    直書きすると、フォークや移管のあと feed.json が他人のサイトを指したまま
    配信される。どちらも例外は出ない。
    """

    def test_absolute_urls_are_built_from_the_repository(self):
        with unittest.mock.patch.dict(os.environ, {"GITHUB_REPOSITORY": "someone/their-repo"},
                                      clear=True):
            self.assertEqual(api._default_site_url(), "https://someone.github.io/their-repo")

    def test_no_repository_means_no_guessed_url(self):
        with unittest.mock.patch.dict(os.environ, {}, clear=True):
            self.assertEqual(api._default_site_url(), "")

    def test_the_feed_omits_the_urls_rather_than_inventing_them(self):
        with unittest.mock.patch.object(api, "SITE_URL", ""):
            feed = api.feed_document([])
        self.assertNotIn("home_page_url", feed)
        self.assertNotIn("feed_url", feed)

    def test_the_feed_carries_them_when_known(self):
        with unittest.mock.patch.object(api, "SITE_URL", "https://example.test/r"):
            feed = api.feed_document([])
        self.assertEqual(feed["feed_url"], "https://example.test/r/api/v1/releases/feed.json")


if __name__ == "__main__":
    unittest.main()
