#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x4e212496

# Compiled with Coconut version 3.4.0-post_dev142
# This file was compiled from ../../prelude-source/tests/test_feed.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Tests of Text.Atom, Text.RSS, Text.RSS1, and Text.Feed, some of them the Haskell package's.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev142', '39', True)
    _coconut_cached__coconut__ = _coconut_sys.modules.get('__coconut__')
    _coconut_file_dir = _coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.abspath(__file__)))
    _coconut_pop_path = False
    _coconut_other_header = None
    if _coconut_cached__coconut__ is None or getattr(_coconut_cached__coconut__, "_coconut_header_info", None) != _coconut_header_info and _coconut_os.path.dirname(_coconut_cached__coconut__.__file__ or "") != _coconut_file_dir:
        # (when the header in sys.modules is another package's, compiled by another version of Coconut or with other options,
        #  use the header that was already loaded for this package if there is one, since running it again would give
        #  this module different built-ins than the rest of its package, and put the other package's header back afterwards)
        _coconut_other_header = _coconut_cached__coconut__
        if _coconut_other_header is not None:
            _coconut_sys.modules['_coconut_cached__coconut__'] = _coconut_other_header
        _coconut_headers = _coconut_sys.__dict__.setdefault("_coconut_headers", {})
        _coconut_loaded_header = _coconut_headers.get(_coconut_header_info, _coconut_headers.get(_coconut_file_dir))
        if _coconut_loaded_header is not None:
            _coconut_sys.modules['__coconut__'] = _coconut_loaded_header
        else:
            _coconut_sys.modules.pop('__coconut__', None)
            _coconut_sys.path.insert(0, _coconut_file_dir)
            _coconut_pop_path = True
            # (pickling what the header defines needs the name that other processes can import it by)
            _coconut_module_name = ".".join((__name__ if "__path__" in globals() else __name__.rpartition(".")[0]).split(".")[:-1])
            if not _coconut_module_name:
                _coconut_module_name = _coconut_os.path.splitext(_coconut_os.path.basename(_coconut_file_dir))[0]
                if not (_coconut_module_name[:1].isalpha() and _coconut_module_name.replace("_", "").isalnum() and _coconut_os.path.exists(_coconut_os.path.join(_coconut_file_dir, "__init__.py"))):
                    _coconut_module_name = None
            if _coconut_module_name:
                _coconut_full_module_name = str(_coconut_module_name + ".__coconut__")
                import __coconut__ as _coconut__coconut__
                _coconut__coconut__.__name__ = _coconut_full_module_name
                for _coconut_v in vars(_coconut__coconut__).values():
                    if getattr(_coconut_v, "__module__", None) == '__coconut__':
                        try:
                            _coconut_v.__module__ = _coconut_full_module_name
                        except AttributeError:
                            _coconut_v_type = type(_coconut_v)
                            if getattr(_coconut_v_type, "__module__", None) == '__coconut__':
                                _coconut_v_type.__module__ = _coconut_full_module_name
                _coconut_sys.modules[_coconut_full_module_name] = _coconut__coconut__
from __coconut__ import *  # pyright: ignore[reportAssignmentType, reportWildcardImportFromLibrary]
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _coconut_unionable, _coconut_except_star, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_iter, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_lazy_list, _coconut_isinstance, _coconut_checkable, _coconut_matched_class, _coconut_self_match_types, _coconut_self_match, _coconut_iterable_types, _coconut_match_take, _coconut_match_rest, _coconut_match_iterators, _coconut_pattern_iterators, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_matched_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_fields_eq, _coconut_fields_hash, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_chain, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotated, _coconut_lazy_annotated_method, _coconut_lazy_annotated_in, _coconut_lazy_annotate_namespace, _coconut_type_alias, _coconut_star_import, _coconut_header_vars
if not TYPE_CHECKING:
    if _coconut_pop_path:
        _coconut_sys.path.pop(0)
        _coconut_loaded_header = _coconut_sys.modules.get('__coconut__')
        if _coconut_loaded_header is not None:
            _coconut_headers = _coconut_sys.__dict__.setdefault("_coconut_headers", {})
            _coconut_headers.setdefault(getattr(_coconut_loaded_header, "_coconut_header_info", None), _coconut_loaded_header)
            _coconut_headers.setdefault(_coconut_os.path.dirname(getattr(_coconut_loaded_header, "__file__", None) or ""), _coconut_loaded_header)
    if _coconut_other_header is not None:
        _coconut_sys.modules['__coconut__'] = _coconut_other_header
if not TYPE_CHECKING:
    try:
        __file__ = _coconut_os.path.abspath(__file__) if __file__ else __file__
    except NameError:
        pass
    else:
        if __file__ and '__coconut_cache__' in __file__:
            _coconut_file_comps = []
            while __file__:
                __file__, _coconut_file_comp = _coconut_os.path.split(__file__)
                if not _coconut_file_comp:
                    _coconut_file_comps.append(__file__)
                    break
                if _coconut_file_comp != '__coconut_cache__':
                    _coconut_file_comps.append(_coconut_file_comp)
            __file__ = _coconut_os.path.join(*reversed(_coconut_file_comps))

# Compiled Coconut: -----------------------------------------------------------



if TYPE_CHECKING:  #5 (line in Coconut source)
    import typing as T  #5 (line in Coconut source)
else:  #5 (line in Coconut source)
    try:  #5 (line in Coconut source)
        T = _coconut.typing  #5 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #5 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #5 (line in Coconut source)

import pytest  #7 (line in Coconut source)

_coconut_star_import_0 = _coconut_star_import(_coconut.globals(), "prelude")  # NOQA (all of it is tested)  #9 (line in Coconut source)
from prelude import *  # NOQA (all of it is tested)  #9 (line in Coconut source)
_coconut_star_import_0.finish()  # NOQA (all of it is tested)  #9 (line in Coconut source)
from prelude.base.feeds import leaf  #10 (line in Coconut source)
from prelude.base.feeds import mkAttr  #10 (line in Coconut source)
from prelude.Data.Maybe import fromJust  #11 (line in Coconut source)
from prelude.Data.Time import fromGregorian  #12 (line in Coconut source)
from prelude.Data.Time import secondsToDiffTime  #12 (line in Coconut source)
from prelude.Data.Time import UTCTime  #12 (line in Coconut source)
from prelude.Data.XML.Types import Element  #13 (line in Coconut source)
from prelude.Data.XML.Types import Name  #13 (line in Coconut source)
from prelude.tests.helpers import raised  #14 (line in Coconut source)
import prelude.Text.Atom.Feed as Atom  #15 (line in Coconut source)
from prelude.Text.Atom.Feed.Export import xmlEntry  #16 (line in Coconut source)
import prelude.Text.Atom.Feed.Export as AtomExport  #17 (line in Coconut source)
from prelude.Text.Atom.Feed.Import import elementFeed  #18 (line in Coconut source)
from prelude.Text.Atom.Feed.Import import pEntry  #18 (line in Coconut source)
from prelude.Text.Atom.Feed.Link import LinkEditMedia  #19 (line in Coconut source)
from prelude.Text.Atom.Feed.Link import LinkOther  #19 (line in Coconut source)
from prelude.Text.Atom.Feed.Link import LinkSelf  #19 (line in Coconut source)
from prelude.Text.Atom.Feed.Link import showLinkAttr  #19 (line in Coconut source)
from prelude.Text.Atom.Feed.Link import showLinkRelation  #19 (line in Coconut source)
from prelude.Text.Atom.Feed.Validate import flattenT  #26 (line in Coconut source)
from prelude.Text.Atom.Feed.Validate import validateEntry  #26 (line in Coconut source)
from prelude.Text.Atom.Pub import Accept  #27 (line in Coconut source)
from prelude.Text.Atom.Pub import CategoriesExternal  #27 (line in Coconut source)
from prelude.Text.Atom.Pub import CategoriesInline  #27 (line in Coconut source)
from prelude.Text.Atom.Pub import Collection  #27 (line in Coconut source)
from prelude.Text.Atom.Pub import Service  #27 (line in Coconut source)
from prelude.Text.Atom.Pub import Workspace  #27 (line in Coconut source)
from prelude.Text.Atom.Pub.Export import xmlService  #35 (line in Coconut source)
from prelude.Text.DublinCore.Types import DC_Creator  #36 (line in Coconut source)
from prelude.Text.DublinCore.Types import DC_Date  #36 (line in Coconut source)
from prelude.Text.DublinCore.Types import dc_element_names  #36 (line in Coconut source)
from prelude.Text.DublinCore.Types import DC_Other  #36 (line in Coconut source)
from prelude.Text.DublinCore.Types import DCItem  #36 (line in Coconut source)
from prelude.Text.DublinCore.Types import infoToTag  #36 (line in Coconut source)
from prelude.Text.DublinCore.Types import tagToInfo  #36 (line in Coconut source)
_coconut_star_import_1 = _coconut_star_import(_coconut.globals(), "prelude.Text.Feed.Constructor")  # NOQA (all of it is tested)  #45 (line in Coconut source)
from prelude.Text.Feed.Constructor import *  # NOQA (all of it is tested)  #45 (line in Coconut source)
_coconut_star_import_1.finish()  # NOQA (all of it is tested)  #45 (line in Coconut source)
from prelude.Text.Feed.Export import textFeed  #46 (line in Coconut source)
from prelude.Text.Feed.Import import parseFeedFromFile  #47 (line in Coconut source)
from prelude.Text.Feed.Import import parseFeedSource  #47 (line in Coconut source)
from prelude.Text.Feed.Import import parseFeedString  #47 (line in Coconut source)
_coconut_star_import_2 = _coconut_star_import(_coconut.globals(), "prelude.Text.Feed.Query")  # NOQA (all of it is tested)  #48 (line in Coconut source)
from prelude.Text.Feed.Query import *  # NOQA (all of it is tested)  #48 (line in Coconut source)
_coconut_star_import_2.finish()  # NOQA (all of it is tested)  #48 (line in Coconut source)
from prelude.Text.Feed.Translate import translateFeedTo  #49 (line in Coconut source)
from prelude.Text.Feed.Translate import translateItemTo  #49 (line in Coconut source)
from prelude.Text.Feed.Translate import withAtomEntry  #49 (line in Coconut source)
from prelude.Text.Feed.Translate import withRSS1Item  #49 (line in Coconut source)
from prelude.Text.Feed.Translate import withRSSItem  #49 (line in Coconut source)
from prelude.Text.Feed.Types import AtomFeed  #56 (line in Coconut source)
from prelude.Text.Feed.Types import AtomItem  #56 (line in Coconut source)
from prelude.Text.Feed.Types import AtomKind  #56 (line in Coconut source)
from prelude.Text.Feed.Types import Feed  #56 (line in Coconut source)
from prelude.Text.Feed.Types import FeedKind  #56 (line in Coconut source)
from prelude.Text.Feed.Types import RDFKind  #56 (line in Coconut source)
from prelude.Text.Feed.Types import RSS1Feed  #56 (line in Coconut source)
from prelude.Text.Feed.Types import RSSFeed  #56 (line in Coconut source)
from prelude.Text.Feed.Types import RSSKind  #56 (line in Coconut source)
from prelude.Text.Feed.Types import XMLFeed  #56 (line in Coconut source)
from prelude.Text.Feed.Util import toFeedDateStringUTC  #68 (line in Coconut source)
import prelude.Text.RSS.Syntax as RSS  #69 (line in Coconut source)
from prelude.Text.RSS.Import import elementToCloud  #70 (line in Coconut source)
from prelude.Text.RSS.Import import elementToRSS  #70 (line in Coconut source)
from prelude.Text.RSS.Export import xmlRSS  #71 (line in Coconut source)
import prelude.Text.RSS1.Syntax as RSS1  #72 (line in Coconut source)
import prelude.Text.RSS1.Export as RSS1Export  #73 (line in Coconut source)
from prelude.Text.RSS1.Import import elementToFeed  #74 (line in Coconut source)
from prelude.Text.XML import parseText_  #75 (line in Coconut source)
from prelude.Text.XML import ParseSettings  #75 (line in Coconut source)
from prelude.Text.XML import toXMLElement  #75 (line in Coconut source)

_ATOM = """\
<?xml version="1.0" encoding="UTF-8"?>
<feed xmlns="http://www.w3.org/2005/Atom" xml:lang="en">
  <title type="text">Example Feed</title>
  <id>urn:uuid:60a76c80-d399-11d9-b91C-0003939e0af6</id>
  <updated>2003-12-13T18:30:02Z</updated>
  <link href="http://example.org/feed/" rel="self"/>
  <link href="http://example.org/"/>
  <author><name>Jane Doe</name></author>
  <category term="robots" scheme="http://example.org/topics"/>
  <generator uri="http://example.org/made" version="2">Maker</generator>
  <logo>http://example.org/logo.png</logo>
  <subtitle type="text">A subtitle.</subtitle>
  <entry>
    <id>urn:uuid:1225c695-cfb8-4ebb-aaaa-80da344efa6a</id>
    <title type="html">Atom-Powered &lt;b&gt;Robots&lt;/b&gt;</title>
    <updated>2003-12-13T18:30:00.25+01:00</updated>
    <author><name>John Doe</name><email>johndoe@example.com</email></author>
    <category term="news"/>
    <content type="xhtml"><div xmlns="http://www.w3.org/1999/xhtml"><p>This is <b>it</b>.</p></div></content>
    <link href="http://example.org/2003/12/13/atom03.html" rel="alternate" type="text/html"/>
    <link href="http://example.org/2003/12/13/atom03/edit" rel="edit"/>
    <link href="http://example.org/a.mp3" rel="enclosure" type="audio/mpeg" length="1337"/>
    <link href="http://example.org/replies" rel="replies"/>
    <rights>Mine</rights>
    <source><id>http://example.org/other</id><title>Other</title></source>
    <summary>All about robots.</summary>
    <thr:in-reply-to xmlns:thr="http://purl.org/syndication/thread/1.0" ref="urn:1" href="http://example.org/1"/>
    <thr:total xmlns:thr="http://purl.org/syndication/thread/1.0">3</thr:total>
    <mood xmlns="http://example.org/moods">good</mood>
  </entry>
</feed>
"""  #109 (line in Coconut source)

_RSS = """\
<?xml version="1.0"?>
<rss version="2.0" xmlns:content="http://purl.org/rss/1.0/modules/content/" xmlns:dc="http://purl.org/dc/elements/1.1/">
  <channel>
    <title>Notes</title>
    <link>http://example.com/</link>
    <description>Some notes</description>
    <dc:language>en-us</dc:language>
    <managingEditor>ada@example.com (Ada)</managingEditor>
    <pubDate>Sat, 07 Sep 2002 00:00:01 GMT</pubDate>
    <category domain="Syndic8">1765</category>
    <generator>By hand</generator>
    <cloud domain="rpc.example.com" port="80" path="/RPC2" registerProcedure="notify" protocol="xml-rpc"/>
    <ttl> 60 </ttl>
    <image><url>http://example.com/i.png</url><title>I</title><link>http://example.com/</link><width>88</width></image>
    <textInput><title>Search</title><description>For notes</description><name>q</name><link>http://example.com/s</link></textInput>
    <skipHours><hour>0</hour><hour>23</hour></skipHours>
    <skipDays><day>Sunday</day></skipDays>
    <item>
      <title>One</title>
      <link>http://example.com/1</link>
      <description>&lt;p&gt;The first&lt;/p&gt;</description>
      <content:encoded><![CDATA[<p>The first, and <b>all</b> of it</p>]]></content:encoded>
      <dc:creator>Ada</dc:creator>
      <category>maths</category>
      <comments>http://example.com/1#comments</comments>
      <enclosure url="http://example.com/1.mp3" length="12216320" type="audio/mpeg"/>
      <guid isPermaLink="false">note-1</guid>
      <pubDate>Sat, 07 Sep 2002 00:00:01 +0200</pubDate>
      <source url="http://example.net/feed">Elsewhere</source>
    </item>
    <item><description>Only this</description></item>
  </channel>
</rss>
"""  #145 (line in Coconut source)

_RDF = """\
<?xml version="1.0"?>
<rdf:RDF xmlns:rdf="http://www.w3.org/1999/02/22-rdf-syntax-ns#" xmlns="http://purl.org/rss/1.0/"
    xmlns:dc="http://purl.org/dc/elements/1.1/" xmlns:sy="http://purl.org/rss/1.0/modules/syndication/"
    xmlns:taxo="http://purl.org/rss/1.0/modules/taxonomy/" xmlns:content="http://purl.org/rss/1.0/modules/content/">
  <channel rdf:about="http://example.com/rdf">
    <title>Meerkat</title>
    <link>http://example.com/</link>
    <description>An open service</description>
    <dc:publisher>The Company</dc:publisher>
    <dc:creator>Rael</dc:creator>
    <dc:date>2000-01-01T12:00+00:00</dc:date>
    <sy:updatePeriod>daily</sy:updatePeriod>
    <sy:updateFrequency>2</sy:updateFrequency>
    <sy:updateBase>2000-01-01T12:00+00:00</sy:updateBase>
    <image rdf:resource="http://example.com/i.jpg"/>
    <items><rdf:Seq><rdf:li rdf:resource="http://example.com/1"/><rdf:li>http://example.com/2</rdf:li></rdf:Seq></items>
    <textinput rdf:resource="http://example.com/search"/>
  </channel>
  <image rdf:about="http://example.com/i.jpg">
    <title>Powered</title><url>http://example.com/i.jpg</url><link>http://example.com/</link>
  </image>
  <item rdf:about="http://example.com/1">
    <title>One</title>
    <link>http://example.com/1</link>
    <description>The first</description>
    <dc:subject>XML RSS</dc:subject>
    <dc:rights>Copyright</dc:rights>
    <taxo:topics><rdf:Bag><rdf:li rdf:resource="http://example.com/xml"/></rdf:Bag></taxo:topics>
    <content:items><rdf:Bag><rdf:li>
      <content:item rdf:about="http://example.com/1.html">
        <content:format rdf:resource="http://www.w3.org/1999/xhtml"/>
        <rdf:value>&lt;b&gt;1&lt;/b&gt;</rdf:value>
      </content:item>
    </rdf:li></rdf:Bag></content:items>
  </item>
  <textinput rdf:about="http://example.com/search">
    <title>Search</title><description>For things</description><name>q</name><link>http://example.com/search</link>
  </textinput>
  <taxo:topic rdf:about="http://example.com/xml">
    <taxo:link>http://example.com/xml</taxo:link>
    <title>XML</title>
  </taxo:topic>
</rdf:RDF>
"""  #191 (line in Coconut source)

_MADE_UP = """\
<news><channel><title>Odd</title><link>http://example.com/</link><description>D</description>
<item><title>I</title><link>http://example.com/i</link><guid>i</guid><category>c</category></item></channel></news>
"""  #196 (line in Coconut source)

_ALL = [_ATOM, _RSS, _RDF, _MADE_UP]  #198 (line in Coconut source)
_KINDS: _coconut.typing.Sequence[FeedKind] = [AtomKind(), RSSKind(), RDFKind()]  #199 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #199 (line in Coconut source)


@_coconut_tco  #202 (line in Coconut source)
def _parsed(source: str) -> T.Any:  #202 (line in Coconut source)
    return _coconut_tail_call_of(fromJust)(parseFeedString(source))  #202 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_parsed)  #202 (line in Coconut source)


@_coconut_tco  #205 (line in Coconut source)
def _text(feed: Feed) -> str:  #205 (line in Coconut source)
    return _coconut_tail_call_of(fromJust)(textFeed(feed))  #205 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_text)  #205 (line in Coconut source)


@_coconut_tco  #208 (line in Coconut source)
def _root(source: str) -> Element:  #208 (line in Coconut source)
    return _coconut_tail_call_of(toXMLElement)(  #208 (line in Coconut source)
        parseText_(ParseSettings(), source).documentRoot)  #209 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_root)  #208 (line in Coconut source)


def test_what_kind_of_feed_it_is():  #213 (line in Coconut source)
    assert [type(_parsed(s)) for s in _ALL] == [AtomFeed, RSSFeed, RSS1Feed, XMLFeed]  #214 (line in Coconut source)
    assert parseFeedString("not XML") == nothing  #215 (line in Coconut source)
    assert parseFeedSource(_ATOM.encode()) == parseFeedString(_ATOM)  #216 (line in Coconut source)
    assert [getFeedKind(_parsed(s)) for s in _ALL] == [  #217 (line in Coconut source)
        AtomKind(), RSSKind(), RDFKind(), RSSKind(Just("2.0"))]  #218 (line in Coconut source)



def test_reading_a_file(tmp_path):  #222 (line in Coconut source)
    path = tmp_path / "feed.xml"  #223 (line in Coconut source)
    path.write_bytes(_RSS.encode("utf-16"))  #224 (line in Coconut source)
    assert unIO(parseFeedFromFile(str(path))) == parseFeedString(_RSS)  #225 (line in Coconut source)



@pytest.mark.parametrize("source", _ALL)  #228 (line in Coconut source)
def test_writing_what_was_read(source):  #229 (line in Coconut source)
    feed = _parsed(source)  #230 (line in Coconut source)
    assert _parsed(_text(feed)) == feed  #231 (line in Coconut source)



def test_atom():  #234 (line in Coconut source)
    feed = _parsed(_ATOM).feed  #235 (line in Coconut source)
    entry = feed.feedEntries[0]  #236 (line in Coconut source)
    assert feed.feedGenerator == Just(  #237 (line in Coconut source)
        Atom.Generator(Just("http://example.org/made"), Just("2"), "Maker"))  #238 (line in Coconut source)
    assert entry.entryTitle == Atom.HTMLString("Atom-Powered <b>Robots</b>")  #240 (line in Coconut source)
    assert entry.entryInReplyTo == Just(  #241 (line in Coconut source)
        Atom.InReplyTo("urn:1", Just("http://example.org/1")))  #242 (line in Coconut source)
    assert entry.entryInReplyTotal == Just(Atom.InReplyTotal(3))  #244 (line in Coconut source)
    assert [e.elementName.nameLocalName for e in entry.entryOther] == ["mood",]  #245 (line in Coconut source)
    assert entry.entryLinks[1] == Atom.Link(  #246 (line in Coconut source)
        "http://example.org/2003/12/13/atom03/edit", Just(Right("edit")))  #247 (line in Coconut source)
    assert entry.entryContent.x.element.elementName == "{http://www.w3.org/1999/xhtml}div", TYPE_CHECKING or _coconut_assert_msg('entry.entryContent.x.element.elementName == "{http://www.w3.org/1999/xhtml}div"', 'entry.entryContent.x.element.elementName', entry.entryContent.x.element.elementName)  #249 (line in Coconut source)



def test_atom_from_nothing():  #254 (line in Coconut source)
    feed = Atom.nullFeed(  #255 (line in Coconut source)
        "https://example.com/", Atom.TextString("Notes"), "2026-01-31T12:00:00Z")  #256 (line in Coconut source)
    entry = Atom.nullEntry(  #258 (line in Coconut source)
        "https://example.com/1", Atom.TextString("1 < 2"), "2026-01-31T12:00:00Z")  #259 (line in Coconut source)
    assert AtomExport.textFeed(feed._replace(feedEntries=[entry,])) == Just(  #261 (line in Coconut source)
        '<?xml version="1.0" encoding="UTF-8"?><feed xmlns="http://www.w3.org/2005/Atom">'  #262 (line in Coconut source)
        + '<title type="text">Notes</title><id>https://example.com/</id>'  #263 (line in Coconut source)
        + '<updated>2026-01-31T12:00:00Z</updated><entry><id>https://example.com/1</id>'  #264 (line in Coconut source)
        + '<title type="text">1 &lt; 2</title><updated>2026-01-31T12:00:00Z</updated>'  #265 (line in Coconut source)
        + "</entry></feed>")  #266 (line in Coconut source)
    assert elementFeed(AtomExport.xmlFeed(feed)) == Just(feed)  #268 (line in Coconut source)
    assert Atom.txtToString(Atom.HTMLString("<b>")) == "<b>"  #269 (line in Coconut source)



def test_atom_content():  #272 (line in Coconut source)
    div = _root('<div xmlns="http://www.w3.org/1999/xhtml">x<i>y</i></div>')  #273 (line in Coconut source)
    contents: _coconut.typing.Sequence[Atom.EntryContent] = [  #274 (line in Coconut source)
        Atom.PlainContent("a < b"),  #275 (line in Coconut source)
        Atom.HTMLContent("<b>c</b>"),  #276 (line in Coconut source)
        Atom.XHTMLContent(div),  #277 (line in Coconut source)
        Atom.MixedContent(Just("image/svg+xml"), tuple(div.elementNodes)),  #278 (line in Coconut source)
        Atom.ExternalContent(Just("image/png"), "http://example.com/i.png")]  #279 (line in Coconut source)
    entries = [  #281 (line in Coconut source)
        Atom.Entry("i", Atom.TextString("t"), "u", entryContent=Just(content))  #282 (line in Coconut source)
        for content in contents]  #283 (line in Coconut source)
    assert [pEntry(xmlEntry(entry)) for entry in entries] == [*map(Just, entries),]  #285 (line in Coconut source)
    assert [getItemContent(AtomItem(entry)) for entry in entries] == [*map(Just, [  #286 (line in Coconut source)
        "a < b", "<b>c</b>", "xy", "xy", "http://example.com/i.png"]),]  #287 (line in Coconut source)



def test_link_relations():  #291 (line in Coconut source)
    assert showLinkRelation(LinkEditMedia()) == "edit-media"  #292 (line in Coconut source)
    assert showLinkRelation(LinkOther("x")) == "x"  #293 (line in Coconut source)
    assert showLinkAttr(LinkSelf(), 'a"b') == 'self="a&quot;b"'  #294 (line in Coconut source)



_ENTRY = (  #297 (line in Coconut source)
    '<entry xmlns="http://www.w3.org/2005/Atom"><id>http://example.com</id>'  #298 (line in Coconut source)
    + '<title type="text">example</title><updated>2000-01-01T00:00:00Z</updated>'  #299 (line in Coconut source)
    + "<author><name>Nobody</name></author>")  #300 (line in Coconut source)


def test_validating_entries():  #304 (line in Coconut source)
    assert flattenT(validateEntry(_root(  #305 (line in Coconut source)
        _ENTRY  #306 (line in Coconut source)
        + '<content type="xhtml"><div xmlns="http://www.w3.org/1999/xhtml">This is <b>XHTML</b> content.</div></content>'  #307 (line in Coconut source)
        + '<category term="t"/></entry>'  #308 (line in Coconut source)
        ))) == []  #309 (line in Coconut source)
    assert flattenT(validateEntry(_root(_ENTRY + "</entry>"))) == [(  #310 (line in Coconut source)
            True,  #312 (line in Coconut source)
            "An 'entry' element with no 'content' element must have at least one 'alternate' link"),]  #313 (line in Coconut source)
    assert flattenT(validateEntry(_root(_ENTRY + '<link href="x"/></entry>'))) == []  #316 (line in Coconut source)
    assert [message for _, message in flattenT(validateEntry(_root(  #317 (line in Coconut source)
        '<entry xmlns="http://www.w3.org/2005/Atom"><id/><id/><content src="x"/>'  #318 (line in Coconut source)
        + '<content type="text"><b/></content><category/><contributor/>'  #319 (line in Coconut source)
        + '<link rel="alternate" type="t" hreflang="h"/><link type="t" hreflang="h"/></entry>'  #320 (line in Coconut source)
        )))] == [  #321 (line in Coconut source)
        "Required 'author' element missing (no 'source' either)",  #322 (line in Coconut source)
        "required attribute 'term' missing from 'category' element",  #323 (line in Coconut source)
        "expected at most one 'content' element inside 'entry', found: 2",  #324 (line in Coconut source)
        "It is advisable to provide a 'type' along with a 'src' attribute",  #325 (line in Coconut source)
        "content with type 'text' cannot have child elements, text only.",  #326 (line in Coconut source)
        "required field 'name' missing from 'author' element",  #327 (line in Coconut source)
        "only one 'id' field expected in 'entry' element, found: 2",  #328 (line in Coconut source)
        "An 'entry' element cannot have duplicate 'link-rel-alternate-type-hreflang' elements",  #329 (line in Coconut source)
        "required field 'title' missing from 'entry' element",  #330 (line in Coconut source)
        "required field 'updated' missing from 'entry' element"]  #331 (line in Coconut source)



def test_service_documents():  #335 (line in Coconut source)
    service = xmlService(Service([Workspace(Atom.TextString("Main"), [  #336 (line in Coconut source)
        Collection(  #337 (line in Coconut source)
            "http://example.com/blog",  #338 (line in Coconut source)
            Atom.TextString("Blog"),  #339 (line in Coconut source)
            [Accept("image/png"),], [  #340 (line in Coconut source)
                CategoriesExternal("http://example.com/cats"),  #342 (line in Coconut source)
                CategoriesInline(Just(True), nothing, [Atom.newCategory("fun"),])]),]),]))  #343 (line in Coconut source)
    assert _text(XMLFeed(service)).split("?>")[1] == (  #347 (line in Coconut source)
        '<app:service xmlns:app="http://www.w3.org/2007/app"><app:workspace>'  #348 (line in Coconut source)
        + '<title type="text" xmlns="http://www.w3.org/2005/Atom">Main</title>'  #349 (line in Coconut source)
        + '<app:collection href="http://example.com/blog">'  #350 (line in Coconut source)
        + '<title type="text" xmlns="http://www.w3.org/2005/Atom">Blog</title>'  #351 (line in Coconut source)
        + "<app:accept>image/png</app:accept>"  #352 (line in Coconut source)
        + '<app:categories href="http://example.com/cats"/><app:categories fixed="yes">'  #353 (line in Coconut source)
        + '<category label="fun" term="fun" xmlns="http://www.w3.org/2005/Atom"/>'  #354 (line in Coconut source)
        + "</app:categories></app:collection></app:workspace></app:service>")  #355 (line in Coconut source)



def test_rss():  #359 (line in Coconut source)
    channel = _parsed(_RSS).feed.rssChannel  #360 (line in Coconut source)
    assert channel.rssTTL == Just(60)  #361 (line in Coconut source)
    assert channel.rssLanguage == Just("en-us")  #362 (line in Coconut source)
    assert channel.rssSkipHours == Just((0, 23))  #363 (line in Coconut source)
    assert channel.rssSkipDays == Just(("Sunday",))  #364 (line in Coconut source)
    assert channel.rssImage.x.rssImageWidth == Just(88)  #365 (line in Coconut source)
    assert channel.rssTextInput == Just(  #366 (line in Coconut source)
        RSS.RSSTextInput("Search", "For notes", "q", "http://example.com/s"))  #367 (line in Coconut source)
    first, second = channel.rssItems  #369 (line in Coconut source)
    assert first.rssItemContent == Just("<p>The first, and <b>all</b> of it</p>")  #370 (line in Coconut source)
    assert first.rssItemGuid == Just(RSS.RSSGuid(Just(False), (), "note-1"))  #371 (line in Coconut source)
    assert second == RSS.RSSItem(rssItemDescription=Just("Only this"))  #372 (line in Coconut source)



def test_rss_clouds():  #375 (line in Coconut source)
    attr = mkAttr("attr", "text for attr")  #376 (line in Coconut source)
    assert elementToCloud(Element(Name("notCloud"))) == nothing  #377 (line in Coconut source)
    assert elementToCloud(leaf(Name("cloud"), "", [  #378 (line in Coconut source)
        mkAttr("domain", "domain cloud"),  #379 (line in Coconut source)
        mkAttr("port", "port cloud"),  #380 (line in Coconut source)
        mkAttr("path", "path cloud"),  #381 (line in Coconut source)
        mkAttr("registerProcedure", "register cloud"),  #382 (line in Coconut source)
        mkAttr("protocol", "protocol cloud"),  #383 (line in Coconut source)
        attr  #384 (line in Coconut source)
        ])) == Just(RSS.RSSCloud(  #385 (line in Coconut source)
        Just("domain cloud"),  #386 (line in Coconut source)
        Just("port cloud"),  #387 (line in Coconut source)
        Just("path cloud"),  #388 (line in Coconut source)
        Just("register cloud"),  #389 (line in Coconut source)
        Just("protocol cloud"),  #390 (line in Coconut source)
        (attr,)))  #391 (line in Coconut source)



def test_rss_from_nothing():  #395 (line in Coconut source)
    feed = RSS.nullRSS("Notes", "http://example.com/")  #396 (line in Coconut source)
    assert elementToRSS(xmlRSS(feed)) == Just(feed)  #397 (line in Coconut source)
    assert elementToRSS(Element(Name("rss"))) == nothing  #398 (line in Coconut source)



def test_rss1():  #401 (line in Coconut source)
    feed = _parsed(_RDF).feed  #402 (line in Coconut source)
    channel = feed.feedChannel  #403 (line in Coconut source)
    assert channel.channelItemURIs == ("http://example.com/1", "http://example.com/2")  #404 (line in Coconut source)
    assert channel.channelImageURI == Just("http://example.com/i.jpg")  #405 (line in Coconut source)
    assert channel.channelTextInputURI == Just("http://example.com/search")  #406 (line in Coconut source)
    assert channel.channelUpdatePeriod == Just(RSS1.Update_Daily())  #407 (line in Coconut source)
    assert channel.channelUpdateFreq == Just(2)  #408 (line in Coconut source)
    assert channel.channelDC[1] == DCItem(DC_Creator(), "Rael")  #409 (line in Coconut source)
    item = feed.feedItems[0]  #410 (line in Coconut source)
    assert item.itemTopics == ("http://example.com/xml",)  #411 (line in Coconut source)
    assert item.itemContent == (RSS1.ContentInfo(  #412 (line in Coconut source)
        Just("http://example.com/1.html"),  #413 (line in Coconut source)
        Just("http://www.w3.org/1999/xhtml"),  #414 (line in Coconut source)
        nothing,  #415 (line in Coconut source)
        Just("<b>1</b>")),)  #416 (line in Coconut source)
    assert feed.feedTopics == (RSS1.TaxonomyTopic(  #418 (line in Coconut source)
        "http://example.com/xml", "http://example.com/xml", Just("XML")),)  #419 (line in Coconut source)
    assert (channel.channelOther, item.itemOther, feed.feedOther) == ((), (), ())  #421 (line in Coconut source)
    made = RSS1.nullFeed("http://example.com/", "T")  #422 (line in Coconut source)
    assert elementToFeed(RSS1Export.xmlFeed(made)) == Just(made)  #423 (line in Coconut source)



def test_dublin_core():  #426 (line in Coconut source)
    assert [infoToTag(tagToInfo(tag)) for tag in [*dc_element_names, "x"]] == [  #427 (line in Coconut source)
        *dc_element_names, "x"]  #428 (line in Coconut source)
    assert (tagToInfo("date"), tagToInfo("x")) == (DC_Date(), DC_Other("x"))  #430 (line in Coconut source)



def test_feed_getters():  #433 (line in Coconut source)
    getters: _coconut.typing.Sequence[(_coconut.typing.Callable[[Feed], T.Any])] = [  #434 (line in Coconut source)
        getFeedTitle,  #435 (line in Coconut source)
        getFeedAuthor,  #436 (line in Coconut source)
        getFeedHome,  #437 (line in Coconut source)
        getFeedHTML,  #438 (line in Coconut source)
        getFeedDescription,  #439 (line in Coconut source)
        getFeedPubDate,  #440 (line in Coconut source)
        getFeedLastUpdate,  #441 (line in Coconut source)
        getFeedLogoLink,  #442 (line in Coconut source)
        getFeedLanguage,  #443 (line in Coconut source)
        getFeedCategories,  #444 (line in Coconut source)
        getFeedGenerator]  #445 (line in Coconut source)
    assert [getter(_parsed(_ATOM)) for getter in getters] == [  #447 (line in Coconut source)
        "Example Feed",  #448 (line in Coconut source)
        Just("Jane Doe"),  #449 (line in Coconut source)
        Just("http://example.org/feed/"),  #450 (line in Coconut source)
        Just("http://example.org/"),  #451 (line in Coconut source)
        Just("A subtitle."),  #452 (line in Coconut source)
        Just("2003-12-13T18:30:02Z"),  #453 (line in Coconut source)
        Just("2003-12-13T18:30:02Z"),  #454 (line in Coconut source)
        Just("http://example.org/logo.png"),  #455 (line in Coconut source)
        Just("en"),  #456 (line in Coconut source)
        [("robots", Just("http://example.org/topics")),],  #457 (line in Coconut source)
        Just("http://example.org/made")]  #458 (line in Coconut source)
    assert [getter(_parsed(_RSS)) for getter in getters] == [  #460 (line in Coconut source)
        "Notes",  #461 (line in Coconut source)
        Just("ada@example.com (Ada)"),  #462 (line in Coconut source)
        Just("http://example.com/"),  #463 (line in Coconut source)
        Just("http://example.com/"),  #464 (line in Coconut source)
        Just("Some notes"),  #465 (line in Coconut source)
        Just("Sat, 07 Sep 2002 00:00:01 GMT"),  #466 (line in Coconut source)
        Just("Sat, 07 Sep 2002 00:00:01 GMT"),  #467 (line in Coconut source)
        Just("http://example.com/i.png"),  #468 (line in Coconut source)
        Just("en-us"),  #469 (line in Coconut source)
        [("1765", Just("Syndic8")),],  #470 (line in Coconut source)
        Just("By hand")]  #471 (line in Coconut source)
    assert [getter(_parsed(_RDF)) for getter in getters] == [  #473 (line in Coconut source)
        "Meerkat",  #474 (line in Coconut source)
        Just("Rael"),  #475 (line in Coconut source)
        Just("http://example.com/rdf"),  #476 (line in Coconut source)
        Just("http://example.com/"),  #477 (line in Coconut source)
        Just("An open service"),  #478 (line in Coconut source)
        Just("2000-01-01T12:00+00:00"),  #479 (line in Coconut source)
        Just("2000-01-01T12:00+00:00"),  #480 (line in Coconut source)
        Just("http://example.com/i.jpg"),  #481 (line in Coconut source)
        nothing, [],  #482 (line in Coconut source)
        nothing]  #484 (line in Coconut source)
    assert [getter(_parsed(_MADE_UP)) for getter in getters] == [  #486 (line in Coconut source)
        "Odd",  #487 (line in Coconut source)
        nothing,  #488 (line in Coconut source)
        Just("http://example.com/"),  #489 (line in Coconut source)
        Just("http://example.com/"),  #490 (line in Coconut source)
        Just("D"),  #491 (line in Coconut source)
        nothing,  #492 (line in Coconut source)
        nothing,  #493 (line in Coconut source)
        nothing,  #494 (line in Coconut source)
        nothing,  #495 (line in Coconut source)
        [("c", nothing),],  #496 (line in Coconut source)
        nothing]  #497 (line in Coconut source)



def test_item_getters():  #501 (line in Coconut source)
    getters: _coconut.typing.Sequence[(_coconut.typing.Callable[[T.Any], T.Any])] = [  #502 (line in Coconut source)
        getItemTitle,  #503 (line in Coconut source)
        getItemLink,  #504 (line in Coconut source)
        getItemPublishDateString,  #505 (line in Coconut source)
        getItemAuthor,  #506 (line in Coconut source)
        getItemCommentLink,  #507 (line in Coconut source)
        getItemEnclosure,  #508 (line in Coconut source)
        getItemFeedLink,  #509 (line in Coconut source)
        getItemId,  #510 (line in Coconut source)
        getItemCategories,  #511 (line in Coconut source)
        getItemRights,  #512 (line in Coconut source)
        getItemContent,  #513 (line in Coconut source)
        getItemDescription]  #514 (line in Coconut source)
    first = [[getter(feedItems(_parsed(s))[0]) for getter in getters] for s in _ALL]  #516 (line in Coconut source)
    assert first[0] == [  #517 (line in Coconut source)
        Just("Atom-Powered <b>Robots</b>"),  #518 (line in Coconut source)
        Just("http://example.org/2003/12/13/atom03.html"),  #519 (line in Coconut source)
        Just("2003-12-13T18:30:00.25+01:00"),  #520 (line in Coconut source)
        Just("John Doe"),  #521 (line in Coconut source)
        Just("http://example.org/replies"),  #522 (line in Coconut source)
        Just(("http://example.org/a.mp3", Just("audio/mpeg"), Just(1337))),  #523 (line in Coconut source)
        Just("http://example.org/other"),  #524 (line in Coconut source)
        Just((True, "urn:uuid:1225c695-cfb8-4ebb-aaaa-80da344efa6a")),  #525 (line in Coconut source)
        ["news",],  #526 (line in Coconut source)
        Just("Mine"),  #527 (line in Coconut source)
        Just("This is it."),  #528 (line in Coconut source)
        Just("All about robots.")]  #529 (line in Coconut source)
    assert first[1] == [  #531 (line in Coconut source)
        Just("One"),  #532 (line in Coconut source)
        Just("http://example.com/1"),  #533 (line in Coconut source)
        Just("Sat, 07 Sep 2002 00:00:01 +0200"),  #534 (line in Coconut source)
        Just("Ada"),  #535 (line in Coconut source)
        Just("http://example.com/1#comments"),  #536 (line in Coconut source)
        Just(("http://example.com/1.mp3", Just("audio/mpeg"), Just(12216320))),  #537 (line in Coconut source)
        Just("http://example.net/feed"),  #538 (line in Coconut source)
        Just((False, "note-1")),  #539 (line in Coconut source)
        ["maths",],  #540 (line in Coconut source)
        nothing,  #541 (line in Coconut source)
        Just("<p>The first, and <b>all</b> of it</p>"),  #542 (line in Coconut source)
        Just("<p>The first</p>")]  #543 (line in Coconut source)
    assert first[2] == [  #545 (line in Coconut source)
        Just("One"),  #546 (line in Coconut source)
        Just("http://example.com/1"),  #547 (line in Coconut source)
        nothing,  #548 (line in Coconut source)
        nothing,  #549 (line in Coconut source)
        nothing,  #550 (line in Coconut source)
        Just(  #551 (line in Coconut source)
            ("http://example.com/1.html", Just("http://www.w3.org/1999/xhtml"), nothing)),  #552 (line in Coconut source)
        nothing,  #554 (line in Coconut source)
        nothing,  #555 (line in Coconut source)
        ["XML", "RSS"],  #556 (line in Coconut source)
        Just("Copyright"),  #557 (line in Coconut source)
        nothing,  #558 (line in Coconut source)
        Just("The first")]  #559 (line in Coconut source)
    assert first[3][:2] + first[3][7:9] == [  #561 (line in Coconut source)
        Just("I"), Just("http://example.com/i"), Just((True, "i")), ["c",]]  #562 (line in Coconut source)



def test_dates():  #566 (line in Coconut source)
    noon = UTCTime(fromGregorian(2016, 1, 7), secondsToDiffTime(56009))  #567 (line in Coconut source)
    assert [toFeedDateStringUTC(kind, noon) for kind in _KINDS] == [  #568 (line in Coconut source)
        "2016-01-07T15:33:29Z", "Thu, 07 Jan 2016 15:33:29 GMT", "2016-01-07T15:33:29Z"]  #569 (line in Coconut source)
    assert [parseFeedDate(s) for s in [  #571 (line in Coconut source)
        "2016-01-07T15:33:29Z",  #572 (line in Coconut source)
        "2016-01-07T16:33:29.0+01:00",  #573 (line in Coconut source)
        " Thu, 07 Jan 2016 15:33:29 GMT\n",  #574 (line in Coconut source)
        "7 Jan 2016 10:33:29 EST"  #575 (line in Coconut source)
        ]] == [Just(noon),] * 4  #576 (line in Coconut source)
    assert parseFeedDate("2016-01-07") == Just(  #577 (line in Coconut source)
        UTCTime(fromGregorian(2016, 1, 7), secondsToDiffTime(0)))  #578 (line in Coconut source)
    assert parseFeedDate("last Tuesday") == nothing  #580 (line in Coconut source)
    undated = feedItems(_parsed(_RDF))[0]  #581 (line in Coconut source)
    assert getItemPublishDate(undated) == nothing  #582 (line in Coconut source)
    assert getItemPublishDate(withItemPubDate("?", undated)) == Just(nothing)  #583 (line in Coconut source)



@_coconut_tco  #586 (line in Coconut source)
def _made(kind: FeedKind) -> Feed:  #586 (line in Coconut source)
    item = (  #587 (line in Coconut source)
        (withItemRights)("R",  #600 (line in Coconut source)
        (withItemContent)("<p>C</p>",  #599 (line in Coconut source)
        (withItemDescription)("D",  #598 (line in Coconut source)
        (withItemCategories)([("c", nothing),],  #597 (line in Coconut source)
        (withItemId)(True, "http://example.com/id",  #596 (line in Coconut source)
        (withItemFeedLink)("Other", "http://example.com/o",  #595 (line in Coconut source)
        (withItemEnclosure)("http://example.com/f", Just("text/x"), Just(7),  #594 (line in Coconut source)
        (withItemCommentLink)("http://example.com/c",  #593 (line in Coconut source)
        (withItemAuthor)("Ada",  #592 (line in Coconut source)
        (withItemPubDate)("today",  #591 (line in Coconut source)
        (withItemLink)("http://example.com/1",  #590 (line in Coconut source)
        (withItemTitle)("One",  #589 (line in Coconut source)
        newItem(kind))))))))))))))  #588 (line in Coconut source)
    return _coconut_tail_call_of((addItem))((withItemTitle)("Zero", item),  #602 (line in Coconut source)
        (withFeedItems)([item, (withItemTitle)("Two", item)],  #614 (line in Coconut source)
        (withFeedGenerator)(("G", Just("http://example.com/g")),  #613 (line in Coconut source)
        (withFeedCategories)([("x", nothing),],  #612 (line in Coconut source)
        (withFeedLanguage)("nl",  #611 (line in Coconut source)
        (withFeedLanguage)("en",  #610 (line in Coconut source)
        (withFeedLogoLink)("http://example.com/i.png", "http://example.com/",  #609 (line in Coconut source)
        (withFeedDate)("now",  #608 (line in Coconut source)
        (withFeedDescription)("About",  #607 (line in Coconut source)
        (withFeedHTML)("http://example.com/",  #606 (line in Coconut source)
        (withFeedHome)("http://example.com/",  #605 (line in Coconut source)
        (withFeedTitle)("Notes",  #604 (line in Coconut source)
        newFeed(kind)))))))))))))  #603 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_made)  #586 (line in Coconut source)


def test_making_feeds():  #619 (line in Coconut source)
    made = [_parsed(_text(_made(kind))) for kind in _KINDS]  #620 (line in Coconut source)
    assert [getFeedTitle(f) for f in made] == ["Notes",] * 3  #621 (line in Coconut source)
    assert [getter(f) for f in made for getter in [getFeedHome, getFeedHTML]] == (  #622 (line in Coconut source)
        [Just("http://example.com/"),] * 6)  #623 (line in Coconut source)
    assert [getFeedDescription(f) for f in made] == [Just("About"),] * 3  #625 (line in Coconut source)
    assert [getter(f) for f in made for getter in [getFeedPubDate, getFeedLastUpdate]] == (  #626 (line in Coconut source)
        [Just("now"),] * 6)  #627 (line in Coconut source)
    assert [getFeedLogoLink(f) for f in made] == [Just("http://example.com/i.png"),] * 3  #629 (line in Coconut source)
    assert [getFeedLanguage(f) for f in made] == [Just("nl"),] * 3  #630 (line in Coconut source)
    assert [getFeedCategories(f) for f in made] == [[("x", nothing),],] * 3  #631 (line in Coconut source)
    assert [getFeedGenerator(f) for f in made] == [  #632 (line in Coconut source)
        Just("http://example.com/g"), Just("G"), Just("G")]  #633 (line in Coconut source)
    assert [[getItemTitle(item) for item in feedItems(f)] for f in made] == (  #635 (line in Coconut source)
        [[Just("Zero"), Just("One"), Just("Two")],] * 3)  #636 (line in Coconut source)
    items = [feedItems(f)[1] for f in made]  #638 (line in Coconut source)
    assert [getItemLink(i) for i in items] == [Just("http://example.com/1"),] * 3  #639 (line in Coconut source)
    assert [getItemDate(i) for i in items] == [Just("today"),] * 3  #640 (line in Coconut source)
    assert [getItemAuthor(i) for i in items] == [Just("Ada"),] * 3  #641 (line in Coconut source)
    assert [getItemCommentLink(i) for i in items] == [Just("http://example.com/c"),] * 3  #642 (line in Coconut source)
    assert [getItemEnclosure(i) for i in items] == [  #643 (line in Coconut source)
        Just(("http://example.com/f", Just("text/x"), length))  #644 (line in Coconut source)
        for length in (Just(7), Just(7), nothing)]  #645 (line in Coconut source)
    assert [getItemFeedLink(i) for i in items] == [  #647 (line in Coconut source)
        Just("http://example.com/o"), Just("http://example.com/o"), nothing]  #648 (line in Coconut source)
    assert [getItemId(i) for i in items] == [Just((True, "http://example.com/id")),] * 3  #650 (line in Coconut source)
    assert [getItemCategories(i) for i in items] == [["c",],] * 3  #651 (line in Coconut source)
    assert [getItemSummary(i) for i in items] == [Just("D"),] * 3  #652 (line in Coconut source)
    assert [getItemContent(i) for i in items] == [Just("<p>C</p>"),] * 3  #653 (line in Coconut source)
    assert [getItemRights(i) for i in items] == [Just("R"), nothing, Just("R")]  #654 (line in Coconut source)



def test_changing_xml_that_is_not_a_known_feed():  #657 (line in Coconut source)
    feed = _parsed(_MADE_UP)  #658 (line in Coconut source)
    item = (  #659 (line in Coconut source)
        (withItemPubDate)("p",  #666 (line in Coconut source)
        (withItemCategories)([("d", Just("e")),],  #665 (line in Coconut source)
        (withItemFeedLink)("t", "s",  #664 (line in Coconut source)
        (withItemId)(False, "j",  #663 (line in Coconut source)
        (withItemEnclosure)("u", nothing, Just(3),  #662 (line in Coconut source)
        (withItemTitle)("New",  #661 (line in Coconut source)
        feedItems(feed)[0])))))))  #660 (line in Coconut source)
    changed = (  #668 (line in Coconut source)
        (addItem)(item,  #673 (line in Coconut source)
        (withFeedLogoLink)("i", "l",  #672 (line in Coconut source)
        (withFeedLanguage)("en",  #671 (line in Coconut source)
        (withFeedTitle)("Odder", feed)))))  #670 (line in Coconut source)
    assert _text(changed).split("?>")[1].replace("\n", "") == (  #675 (line in Coconut source)
        "<news><channel><title>Odder</title><link>http://example.com/</link>"  #676 (line in Coconut source)
        + "<description>D</description>"  #677 (line in Coconut source)
        + "<item><title>New</title><link>http://example.com/i</link>"  #678 (line in Coconut source)
        + '<guid isPermaLink="false">j</guid><category>c</category>'  #679 (line in Coconut source)
        + '<enclosure length="3" type="text/html" url="u"/><source url="s">t</source>'  #680 (line in Coconut source)
        + '<category domain="e">d</category><pubDate>p</pubDate></item>'  #681 (line in Coconut source)
        + "<item><title>I</title><link>http://example.com/i</link><guid>i</guid>"  #682 (line in Coconut source)
        + "<category>c</category></item><language>en</language>"  #683 (line in Coconut source)
        + "<image><url>i</url><title>Odder</title><link>l</link></image></channel></news>")  #684 (line in Coconut source)
    assert feedItems(withFeedItems([item,], feed)) == [item,]  #686 (line in Coconut source)
    assert getFeedLogoLink(changed) == Just("i")  #687 (line in Coconut source)



def test_items_only_go_into_feeds_of_their_kind():  #690 (line in Coconut source)
    assert (  #691 (line in Coconut source)
        (isinstance)(  #693 (line in Coconut source)
        raised(lambda: addItem(newItem(RSSKind()), newFeed(AtomKind()))),  #692 (line in Coconut source)
        ValueError))  #693 (line in Coconut source)
    item = translateItemTo(AtomKind(), newItem(RSSKind()))  #695 (line in Coconut source)
    assert feedItems(addItem(item, newFeed(AtomKind()))) == [item,]  #696 (line in Coconut source)



def test_translating():  #699 (line in Coconut source)
    atom = _parsed(_ATOM)  #700 (line in Coconut source)
    assert (  #701 (line in Coconut source)
        [translateFeedTo(getFeedKind(f), f) == f for f in map(_parsed, _ALL[:3])]  #702 (line in Coconut source)
        == [True,] * 3)  #703 (line in Coconut source)
    translated = {  #705 (line in Coconut source)
        type(kind): translateFeedTo(kind, atom) for kind in _KINDS}  #706 (line in Coconut source)
    rss = _parsed(_text(translated[RSSKind]))  #708 (line in Coconut source)
    rdf = _parsed(_text(translated[RDFKind]))  #709 (line in Coconut source)
    assert [getFeedTitle(f) for f in (rss, rdf)] == ["Example Feed",] * 2  #710 (line in Coconut source)
    assert getFeedHome(rss) == Just("http://example.org/")  #711 (line in Coconut source)
    assert getFeedHome(rdf) == Just("http://example.org/feed/")  #712 (line in Coconut source)
    assert getFeedPubDate(rss) == Just("Sat, 13 Dec 2003 18:30:02 GMT")  #713 (line in Coconut source)
    item = feedItems(rss)[0]  #714 (line in Coconut source)
    assert getItemPublishDateString(item) == Just("Sat, 13 Dec 2003 17:30:00 GMT")  #715 (line in Coconut source)
    assert getItemContent(item) == Just(  #716 (line in Coconut source)
        '<div xmlns="http://www.w3.org/1999/xhtml"><p>This is <b>it</b>.</p></div>')  #717 (line in Coconut source)
    assert getItemId(item) == Just(  #719 (line in Coconut source)
        (False, "urn:uuid:1225c695-cfb8-4ebb-aaaa-80da344efa6a"))  #720 (line in Coconut source)
    back: T.Any = translateFeedTo(AtomKind(), _parsed(_RSS))  #722 (line in Coconut source)
    assert back.feed.feedId == "http://example.com/", TYPE_CHECKING or _coconut_assert_msg('back.feed.feedId == "http://example.com/"', 'back.feed.feedId', back.feed.feedId)  #723 (line in Coconut source)
    first = back.feed.feedEntries[0]  #724 (line in Coconut source)
    assert first.entrySummary == Just(Atom.HTMLString("<p>The first</p>"))  #725 (line in Coconut source)
    assert first.entryId == "note-1", TYPE_CHECKING or _coconut_assert_msg('first.entryId == "note-1"', 'first.entryId', first.entryId)  #726 (line in Coconut source)
    assert first.entryUpdated == "2002-09-06T22:00:01Z", TYPE_CHECKING or _coconut_assert_msg('first.entryUpdated == "2002-09-06T22:00:01Z"', 'first.entryUpdated', first.entryUpdated)  #727 (line in Coconut source)
    assert back.feed.feedEntries[1].entryId == "entry-id-not-filled-in", TYPE_CHECKING or _coconut_assert_msg('back.feed.feedEntries[1].entryId == "entry-id-not-filled-in"', 'back.feed.feedEntries[1].entryId', back.feed.feedEntries[1].entryId)  #728 (line in Coconut source)



def test_changing_one_kind_of_item():  #731 (line in Coconut source)
    items = [newItem(kind) for kind in _KINDS]  #732 (line in Coconut source)
    changed: T.List[T.Any] = [  #733 (line in Coconut source)
        (withRSS1Item)(((lambda _coconut_obj: _coconut_obj._replace(itemURI="new")) if TYPE_CHECKING else _coconut.operator.methodcaller("_replace", itemURI="new")),  #737 (line in Coconut source)
        (withRSSItem)(_coconut.operator.methodcaller("_replace", rssItemLink=Just("new")),  #736 (line in Coconut source)
        (withAtomEntry)(((lambda _coconut_obj: _coconut_obj._replace(entryId="new")) if TYPE_CHECKING else _coconut.operator.methodcaller("_replace", entryId="new")), item)))  #735 (line in Coconut source)
        for item in items]  #738 (line in Coconut source)
    assert changed[0].item.entryId == "new", TYPE_CHECKING or _coconut_assert_msg('changed[0].item.entryId == "new"', 'changed[0].item.entryId', changed[0].item.entryId)  #740 (line in Coconut source)
    assert changed[1].item.rssItemLink == Just("new")  #741 (line in Coconut source)
    assert changed[2].item.itemURI == "new", TYPE_CHECKING or _coconut_assert_msg('changed[2].item.itemURI == "new"', 'changed[2].item.itemURI', changed[2].item.itemURI)  #742 (line in Coconut source)
