#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x4f48965f

# Compiled with Coconut version 3.4.0-post_dev142
# This file was compiled from ../../prelude-source/tests/test_pandoc.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Tests for Text.Pandoc (pandoc-types) and Commonmark.Pandoc (commonmark-pandoc).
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



import json  #5 (line in Coconut source)
import shutil  #6 (line in Coconut source)
import subprocess  #7 (line in Coconut source)
import sys  #8 (line in Coconut source)
if TYPE_CHECKING:  #9 (line in Coconut source)
    import typing as T  #9 (line in Coconut source)
else:  #9 (line in Coconut source)
    try:  #9 (line in Coconut source)
        T = _coconut.typing  #9 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #9 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #9 (line in Coconut source)
from pathlib import Path  #10 (line in Coconut source)

import pytest  #12 (line in Coconut source)

from prelude import IO  #14 (line in Coconut source)
from prelude import Just  #14 (line in Coconut source)
from prelude import Left  #14 (line in Coconut source)
from prelude import mappend  #14 (line in Coconut source)
from prelude import Nothing  #14 (line in Coconut source)
from prelude import nothing  #14 (line in Coconut source)
from prelude import Right  #14 (line in Coconut source)
from prelude import show  #14 (line in Coconut source)
from prelude import unIO  #14 (line in Coconut source)
from prelude.Commonmark import commonmark  #15 (line in Coconut source)
from prelude.Commonmark import commonmarkWith  #15 (line in Coconut source)
from prelude.Commonmark import defaultSyntaxSpec  #15 (line in Coconut source)
from prelude.Commonmark.Extensions import alertSpec  #16 (line in Coconut source)
from prelude.Commonmark.Extensions import attributesSpec  #16 (line in Coconut source)
from prelude.Commonmark.Extensions import definitionListSpec  #16 (line in Coconut source)
from prelude.Commonmark.Extensions import emojiSpec  #16 (line in Coconut source)
from prelude.Commonmark.Extensions import fencedDivSpec  #16 (line in Coconut source)
from prelude.Commonmark.Extensions import footnoteSpec  #16 (line in Coconut source)
from prelude.Commonmark.Extensions import mathSpec  #16 (line in Coconut source)
from prelude.Commonmark.Extensions import pipeTableSpec  #16 (line in Coconut source)
from prelude.Commonmark.Extensions import smartPunctuationSpec  #16 (line in Coconut source)
from prelude.Commonmark.Extensions import strikethroughSpec  #16 (line in Coconut source)
from prelude.Commonmark.Extensions import taskListSpec  #16 (line in Coconut source)
from prelude.Commonmark.Pandoc import Cm  #29 (line in Coconut source)
from prelude.Commonmark.Pandoc import RangedCm  #29 (line in Coconut source)
from prelude.Commonmark.Types import toPlainText  #30 (line in Coconut source)
from prelude.Data.Aeson import eitherDecode  #31 (line in Coconut source)
from prelude.Data.Aeson import encode  #31 (line in Coconut source)
from prelude.Data.Version import makeVersion  #32 (line in Coconut source)
from prelude.Test.QuickCheck import arbitrary  #33 (line in Coconut source)
from prelude.Test.QuickCheck import forAll  #33 (line in Coconut source)
from prelude.Test.QuickCheck import isSuccess  #33 (line in Coconut source)
from prelude.Test.QuickCheck import quickCheckWithResult  #33 (line in Coconut source)
from prelude.Test.QuickCheck import stdArgs  #33 (line in Coconut source)
import prelude.Text.Pandoc.Arbitrary  #36 (line in Coconut source)
_coconut_star_import_0 = _coconut_star_import(_coconut.globals(), "prelude.Text.Pandoc.Builder")  # NOQA (all of it is tested)  #37 (line in Coconut source)
from prelude.Text.Pandoc.Builder import *  # NOQA (all of it is tested)  #37 (line in Coconut source)
_coconut_star_import_0.finish()  # NOQA (all of it is tested)  #37 (line in Coconut source)
from prelude.Text.Pandoc.Generic import bottomUp  #38 (line in Coconut source)
from prelude.Text.Pandoc.Generic import queryWith  #38 (line in Coconut source)
from prelude.Text.Pandoc.Generic import topDown  #38 (line in Coconut source)
import prelude.Text.Pandoc.MetaFields as MF  #39 (line in Coconut source)
from prelude.Text.Pandoc.Walk import query  #40 (line in Coconut source)
from prelude.Text.Pandoc.Walk import walk  #40 (line in Coconut source)
from prelude.Text.Pandoc.Walk import walkM  #40 (line in Coconut source)
from prelude.Text.Read import readMaybe  #41 (line in Coconut source)

assert prelude.Text.Pandoc.Arbitrary  #43 (line in Coconut source)


@_coconut_tco  #46 (line in Coconut source)
def _holds(tp: T.Any, prop: _coconut.typing.Callable[[T.Any], bool]) -> bool:  #46 (line in Coconut source)
    return _coconut_tail_call_of(isSuccess)(unIO(  #46 (line in Coconut source)
        quickCheckWithResult(stdArgs._replace(maxSuccess=50), forAll(arbitrary(tp), prop))))  #47 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_holds)  #46 (line in Coconut source)


@_coconut_tco  #51 (line in Coconut source)
def _blocks(tp: T.Any, markdown: str, *specs: T.Any) -> _coconut.typing.Sequence[Block]:  #51 (line in Coconut source)
    _coconut_where_found_0: T.Any = commonmarkWith(  #53 (line in Coconut source)
        tp, reduce(mappend, [*specs, defaultSyntaxSpec]), "", markdown)  #54 (line in Coconut source)


    # Documents and their JSON:


    return _coconut_tail_call_of(toList)(_coconut_where_found_0.x.unCm)  #52 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_blocks)  #51 (line in Coconut source)


def test_json_properties():  #61 (line in Coconut source)
    assert _holds(Pandoc, lambda doc: decodePandoc(encodePandoc(doc)) == Right(doc))  #62 (line in Coconut source)
    assert _holds(Pandoc, lambda doc: eitherDecode(Pandoc, encode(doc)) == Right(doc))  #63 (line in Coconut source)
    assert _holds(Block, lambda block: readMaybe(show(block), Block) == Just(block))  #64 (line in Coconut source)



def _table() -> Block:  #67 (line in Coconut source)
    return toList(simpleTable(["h",], [["a",],]))[0]  #68 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_table)  #67 (line in Coconut source)


_examples: T.List[(_coconut.typing.Tuple[T.Any, T.Any, str])] = [  #71 (line in Coconut source)
    (Inline, Space(), '{"t":"Space"}'),  #72 (line in Coconut source)
    (Inline, Str("hi"), '{"t":"Str","c":"hi"}'),  #73 (line in Coconut source)
    (Inline, Math(InlineMath(), "x"), '{"t":"Math","c":[{"t":"InlineMath"},"x"]}'),  #74 (line in Coconut source)
    (Inline, RawInline(Format("tex"), "x"), '{"t":"RawInline","c":["tex","x"]}'), (  #75 (line in Coconut source)
        Inline,  #77 (line in Coconut source)
        Link(("i", ["c",], [("k", "v"),]), [Str("x"),], ("u", "t")),  #78 (line in Coconut source)
        '{"t":"Link","c":[["i",["c"],[["k","v"]]],[{"t":"Str","c":"x"}],["u","t"]]}'), (  #79 (line in Coconut source)
        Inline,  #82 (line in Coconut source)
        Cite([Citation("id", [], [Space(),], NormalCitation(), 1, 2),], []),  #83 (line in Coconut source)
        '{"t":"Cite","c":[[{"citationId":"id","citationPrefix":[],"citationSuffix":'  #84 (line in Coconut source)
        + '[{"t":"Space"}],"citationMode":{"t":"NormalCitation"},"citationNoteNum":1,'  #85 (line in Coconut source)
        + '"citationHash":2}],[]]}'), (  #86 (line in Coconut source)
        Block,  #89 (line in Coconut source)
        OrderedList((1, Decimal(), Period()), [[], [HorizontalRule(),]]),  #90 (line in Coconut source)
        '{"t":"OrderedList","c":[[1,{"t":"Decimal"},{"t":"Period"}],[[],[{"t":"HorizontalRule"}]]]}'), (  #91 (line in Coconut source)
        Block,  #94 (line in Coconut source)
        _table(),  #95 (line in Coconut source)
        '{"t":"Table","c":[["",[],[]],[null,[]],[[{"t":"AlignDefault"},'  #96 (line in Coconut source)
        + '{"t":"ColWidthDefault"}]],[["",[],[]],[[["",[],[]],[[["",[],[]],'  #97 (line in Coconut source)
        + '{"t":"AlignDefault"},1,1,[{"t":"Plain","c":[{"t":"Str","c":"h"}]}]]]]]],'  #98 (line in Coconut source)
        + '[[["",[],[]],0,[],[[["",[],[]],[[["",[],[]],{"t":"AlignDefault"},1,1,'  #99 (line in Coconut source)
        + '[{"t":"Plain","c":[{"t":"Str","c":"a"}]}]]]]]]],[["",[],[]],[]]]}'), (  #100 (line in Coconut source)
        Block,  #103 (line in Coconut source)
        Figure(nullAttr, Caption(Just([Str("s"),]), []), []),  #104 (line in Coconut source)
        '{"t":"Figure","c":[["",[],[]],[[{"t":"Str","c":"s"}],[]],[]]}'),  #105 (line in Coconut source)
    (AnyColWidth, ColWidth(0.5), '{"t":"ColWidth","c":0.5}'), (  #107 (line in Coconut source)
        MetaValue,  #109 (line in Coconut source)
        MetaMap({"a": MetaBool(True)}),  #110 (line in Coconut source)
        '{"t":"MetaMap","c":{"a":{"t":"MetaBool","c":true}}}'),  #111 (line in Coconut source)
    (Meta, Meta({"b": MetaString("x"), "a": MetaList([])}),  #113 (line in Coconut source)
     '{"b":{"t":"MetaString","c":"x"},"a":{"t":"MetaList","c":[]}}')]  #114 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #71 (line in Coconut source)


@pytest.mark.parametrize("i", range(len(_examples)))  #118 (line in Coconut source)
def test_json_examples(i):  #119 (line in Coconut source)
    tp, x, text_ = _examples[i]  #120 (line in Coconut source)
    assert json.loads(encode(x)) == json.loads(text_)  #121 (line in Coconut source)
    assert eitherDecode(tp, text_) == Right(x)  #122 (line in Coconut source)
    assert readMaybe(show(x), tp) == Just(x)  #123 (line in Coconut source)



def test_versions():  #126 (line in Coconut source)
    page = doc(para("x"))  #127 (line in Coconut source)
    other = makeVersion([1, 23, 1])  #128 (line in Coconut source)
    assert json.loads(encodePandoc(page)) == {  #129 (line in Coconut source)
        "pandoc-api-version": [1, 24],  #130 (line in Coconut source)
        "meta": {},  #131 (line in Coconut source)
        "blocks": [{"t": "Para", "c": [{"t": "Str", "c": "x"},]},]}  #132 (line in Coconut source)
    assert decodeVersioned(encodePandoc(page, other)) == Right((other, page))  #134 (line in Coconut source)
    assert decodePandoc('{"pandoc-api-version":[1,21],"meta":{},"blocks":[]}') == Left(  #135 (line in Coconut source)
        "Incompatible API versions: encoded with [1, 21] but attempted to decode with [1, 24].")  #136 (line in Coconut source)
    assert decodePandoc('{"meta":{},"blocks":[]}') == Left(  #138 (line in Coconut source)
        "JSON missing pandoc-api-version.")  #139 (line in Coconut source)
    assert decodePandoc('{"pandoc-api-version":[1,24],"meta":{},"blocks":[{"t":"Para","c":[3]}]}') == Left(  #141 (line in Coconut source)
        "Error in $.blocks[0].c[0]: expected an object with a \"t\", but found 3")  #142 (line in Coconut source)
    assert (isinstance)(decodePandoc("x"), Left)  #144 (line in Coconut source)
    # (fields can also be a list, and keep their order)
    assert (  #146 (line in Coconut source)
        list)(((T.cast)(T.Any,  #148 (line in Coconut source)
        decodePandoc(  #146 (line in Coconut source)
        '{"pandoc-api-version":[1,24],"meta":[["b",{"t":"MetaBool","c":true}],["a",{"t":"MetaList","c":[]}]],"blocks":[]}')  #147 (line in Coconut source)
        )).x.meta.unMeta) == ["b", "a"]  #148 (line in Coconut source)



def test_show():  #151 (line in Coconut source)
    assert show(Cell(nullAttr, AlignLeft(), RowSpan(1), ColSpan(2), [])) == (  #152 (line in Coconut source)
        'Cell ("",[],[]) AlignLeft (RowSpan 1) (ColSpan 2) []')  #153 (line in Coconut source)
    assert show([(AlignLeft(), ColWidth(0.25)),]) == "[(AlignLeft,ColWidth 0.25)]"  #155 (line in Coconut source)
    assert show(Meta({"b": MetaBool(True), "a": MetaString("x")})) == (  #156 (line in Coconut source)
        'Meta {unMeta = fromList [("a",MetaString "x"),("b",MetaBool True)]}')  #157 (line in Coconut source)
    assert Format("HTML") == Format("html") != Format("tex")  #159 (line in Coconut source)
    assert len({Format("HTML"), Format("html")}) == 1  #160 (line in Coconut source)



def test_read_is_linear():  #163 (line in Coconut source)
    """Space, Str, and others are constructors of several types, at every level."""  #164 (line in Coconut source)
    nested = reduce(lambda x, _: Emph([x, Space(), Str("a")]), range(40), Space())  #165 (line in Coconut source)
    assert readMaybe(show(nested), Inline) == Just(nested)  #166 (line in Coconut source)



def test_metadata():  #169 (line in Coconut source)
    page = (  #170 (line in Coconut source)
        (setMeta)("n", {"b": True, "xs": ["a", para("p")]},  #175 (line in Coconut source)
        (setDate)("today",  #174 (line in Coconut source)
        (setAuthors)(["Me", "You"],  #173 (line in Coconut source)
        (setTitle)("A " + emph("title"),  #172 (line in Coconut source)
        doc("text"))))))  #171 (line in Coconut source)
    assert docTitle(page.meta) == [Str("A"), Space(), Emph([Str("title"),])]  #177 (line in Coconut source)
    assert docAuthors(page.meta) == [[Str("Me"),], [Str("You"),]]  #178 (line in Coconut source)
    assert docDate(page.meta) == [Str("today"),]  #179 (line in Coconut source)
    assert lookupMeta("n", page.meta) == Just(MetaMap({  #180 (line in Coconut source)
        "b": MetaBool(True),  #181 (line in Coconut source)
        "xs": MetaList([MetaString("a"), MetaBlocks([Para([Str("p"),]),])])}))  #182 (line in Coconut source)
    assert docTitle(deleteMeta("title", page).meta) == []  #184 (line in Coconut source)
    assert isNullMeta(nullMeta) and not isNullMeta(page.meta)  #185 (line in Coconut source)
    both = mappend(page, doc("more"))  #186 (line in Coconut source)
    assert both.meta == page.meta, TYPE_CHECKING or _coconut_assert_msg('both.meta == page.meta', 'both.meta', both.meta, 'page.meta', page.meta)  #187 (line in Coconut source)
    assert both.blocks == [Plain([Str("text"),]), Plain([Str("more"),])]  #188 (line in Coconut source)



def test_fields():  #191 (line in Coconut source)
    xs = MF.fromList([("b", 1), ("a", 2)])  #192 (line in Coconut source)
    assert MF.toList(MF.insert("b", 3, xs)) == [("b", 3), ("a", 2)]  #193 (line in Coconut source)
    assert MF.toList(MF.insertWith((_coconut.operator.add), "a", 3, xs)) == [("b", 1), ("a", 5)]  #194 (line in Coconut source)
    assert MF.toList(MF.delete("b", xs)) == [("a", 2),]  #195 (line in Coconut source)
    assert MF.toList(MF.adjust((_coconut_complex_partial(_coconut.operator.mul, {1: 2}, 2, ())), "a", xs)) == [("b", 1), ("a", 4)]  #196 (line in Coconut source)
    assert MF.alter(const(nothing), "a", xs) == MF.singleton("b", 1)  #197 (line in Coconut source)
    assert MF.lookup("c", MF.alter(const(Just(0)), "c", xs)) == Just(0)  #198 (line in Coconut source)
    assert MF.toList(MF.union(xs, {"a": 0, "c": 0})) == [("b", 1), ("a", 2), ("c", 0)]  #199 (line in Coconut source)
    assert MF.unionWith((_coconut.operator.add), xs, xs) == {"b": 2, "a": 4}  #200 (line in Coconut source)
    assert MF.foldrWithKey(lambda k, x, acc: k + str(x) + acc, "", xs) == "b1a2"  #201 (line in Coconut source)
    assert MF.filter((_coconut_complex_partial(_coconut.operator.gt, {1: 1}, 2, ())), xs) == {"a": 2}  #202 (line in Coconut source)
    assert MF.traverseWithKey(lambda k, x: Just(k * x), xs) == Just({"b": "b", "a": "aa"})  #203 (line in Coconut source)
    assert MF.findWithDefault(9, "z", xs) == 9  #204 (line in Coconut source)
    assert (MF.size(xs), MF.null(xs), MF.member("a", xs)) == (2, False, True)  #205 (line in Coconut source)
    assert (MF.keys(xs), MF.elems(xs)) == (["b", "a"], [1, 2])  #206 (line in Coconut source)


# Walking:



if TYPE_CHECKING:  #212 (line in Coconut source)
    @_coconut_tco  #212 (line in Coconut source)
    def _upper(x: Inline) -> Inline:  #212 (line in Coconut source)

        _coconut_case_fields_0 = _coconut_match_fields(None, Str, 'Str', 1)  # type: _coconut_matched_fields  #214 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, Emph, 'Emph', 1)  # type: _coconut_matched_fields  #215 (line in Coconut source)
        if _coconut.isinstance(x, Str):  #214 (line in Coconut source)
            s = _coconut.data_fields_tuple(_coconut.fields_of(Str)(x))[0]  #214 (line in Coconut source)
            return Str(s.upper())  #214 (line in Coconut source)
        if _coconut.isinstance(x, Emph):  #215 (line in Coconut source)
            xs = _coconut.data_fields_tuple(_coconut.fields_of(Emph)(x))[0]  #215 (line in Coconut source)
            return Strong(xs)  #215 (line in Coconut source)
        return x  #216 (line in Coconut source)


else:  #212 (line in Coconut source)
    @_coconut_tco  #212 (line in Coconut source)
    @_coconut_match_params('0 x', {"x": 'Inline', "return": 'Inline'})  #212 (line in Coconut source)
    def _upper(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #212 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #212 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #212 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #212 (line in Coconut source)
        if not _coconut_match_check_0:  #214 (line in Coconut source)
            if _coconut_match_args_len == 1:  #214 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #214 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, Str if TYPE_CHECKING or _coconut_type(Str) is _coconut_type else _coconut_checkable(Str)):  #214 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_fields(_coconut_match_temp_0, Str, 'Str', 1)  # type: _coconut_matched_fields  #214 (line in Coconut source)
                    if _coconut_match_temp_1 is not None:  #214 (line in Coconut source)
                        _coconut_match_set_name_s = _coconut_match_temp_1[0]  #214 (line in Coconut source)
                        if not _coconut_match_kwargs:  #214 (line in Coconut source)
                            _coconut_match_check_0 = True  #214 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_1 is None:  #214 (line in Coconut source)
                        _coconut_match_check_0 = None  #214 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_0, Str, 'Str', 1, ())  #214 (line in Coconut source)
            if _coconut_match_check_0:  #214 (line in Coconut source)
                s = _coconut_match_set_name_s  #214 (line in Coconut source)

                return _coconut_tail_call_of(Str)(s.upper())  #214 (line in Coconut source)

        if not _coconut_match_check_0:  #215 (line in Coconut source)
            if _coconut_match_args_len == 1:  #215 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0]  #215 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_2, Emph if TYPE_CHECKING or _coconut_type(Emph) is _coconut_type else _coconut_checkable(Emph)):  #215 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_fields(_coconut_match_temp_2, Emph, 'Emph', 1)  # type: _coconut_matched_fields  #215 (line in Coconut source)
                    if _coconut_match_temp_3 is not None:  #215 (line in Coconut source)
                        _coconut_match_set_name_xs = _coconut_match_temp_3[0]  #215 (line in Coconut source)
                        if not _coconut_match_kwargs:  #215 (line in Coconut source)
                            _coconut_match_check_0 = True  #215 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_3 is None:  #215 (line in Coconut source)
                        _coconut_match_check_0 = None  #215 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_2, Emph, 'Emph', 1, ())  #215 (line in Coconut source)
            if _coconut_match_check_0:  #215 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #215 (line in Coconut source)

                return _coconut_tail_call_of(Strong)(xs)  #215 (line in Coconut source)

        if not _coconut_match_check_0:  #216 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #216 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #216 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_4  #216 (line in Coconut source)
                if not _coconut_match_kwargs:  #216 (line in Coconut source)
                    _coconut_match_check_0 = True  #216 (line in Coconut source)
            if _coconut_match_check_0:  #216 (line in Coconut source)
                x = _coconut_match_set_name_x  #216 (line in Coconut source)

                return x  #216 (line in Coconut source)



        if not _coconut_match_check_0:  #212 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _upper', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #212 (line in Coconut source)




if TYPE_CHECKING:  #219 (line in Coconut source)
    def _strs(x: Inline) -> T.List[str]:  #219 (line in Coconut source)

        _coconut_case_fields_2 = _coconut_match_fields(None, Str, 'Str', 1)  # type: _coconut_matched_fields  #221 (line in Coconut source)
        if _coconut.isinstance(x, Str):  #221 (line in Coconut source)
            s = _coconut.data_fields_tuple(_coconut.fields_of(Str)(x))[0]  #221 (line in Coconut source)
            return [s,]  #221 (line in Coconut source)
        return []  #222 (line in Coconut source)


else:  #219 (line in Coconut source)
    @_coconut_match_params('1 x', {"x": 'Inline', "return": 'T.List[str]'})  #219 (line in Coconut source)
    def _strs(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #219 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #219 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #219 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #219 (line in Coconut source)
        if not _coconut_match_check_1:  #221 (line in Coconut source)
            if _coconut_match_args_len == 1:  #221 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[0]  #221 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_5, Str if TYPE_CHECKING or _coconut_type(Str) is _coconut_type else _coconut_checkable(Str)):  #221 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_fields(_coconut_match_temp_5, Str, 'Str', 1)  # type: _coconut_matched_fields  #221 (line in Coconut source)
                    if _coconut_match_temp_6 is not None:  #221 (line in Coconut source)
                        _coconut_match_set_name_s = _coconut_match_temp_6[0]  #221 (line in Coconut source)
                        if not _coconut_match_kwargs:  #221 (line in Coconut source)
                            _coconut_match_check_1 = True  #221 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_6 is None:  #221 (line in Coconut source)
                        _coconut_match_check_1 = None  #221 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_5, Str, 'Str', 1, ())  #221 (line in Coconut source)
            if _coconut_match_check_1:  #221 (line in Coconut source)
                s = _coconut_match_set_name_s  #221 (line in Coconut source)

                return [s,]  #221 (line in Coconut source)

        if not _coconut_match_check_1:  #222 (line in Coconut source)
            if _coconut_match_args_len == 1:  #222 (line in Coconut source)
                if not _coconut_match_kwargs:  #222 (line in Coconut source)
                    _coconut_match_check_1 = True  #222 (line in Coconut source)
            if _coconut_match_check_1:  #222 (line in Coconut source)

                return []  #222 (line in Coconut source)



        if not _coconut_match_check_1:  #219 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _strs', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_1 is None and _coconut_match_left_out_1)  #219 (line in Coconut source)




def test_walk():  #225 (line in Coconut source)
    page = setTitle("t", doc(  #226 (line in Coconut source)
        para("a " + emph("b") + note("c"))  #227 (line in Coconut source)
        + bulletList(["d", "e"])  #228 (line in Coconut source)
        + simpleTable(["f",], [["g",],])))  #229 (line in Coconut source)
    changed = walk(Inline, _upper, page)  #231 (line in Coconut source)
    assert query(Inline, _strs, changed) == list("TABCDEFG")  #232 (line in Coconut source)
    assert queryWith(Inline, _strs, page) == list("tabcdefg")  #233 (line in Coconut source)
    _coconut_type_expr_0 = lambda: not TYPE_CHECKING and _coconut.typing.Sequence[Block]  #234 (line in Coconut source)
    assert (show)(query(Block, lambda _: 1, (T.cast)(_coconut.Annotated['_coconut.typing.Sequence[Block]', _coconut_type_expr_0], []))) == "mempty"  #234 (line in Coconut source)
    assert walk(Inline, _upper, Emph([Str("x"),])) == Strong([Str("X"),])  #235 (line in Coconut source)
    assert walk(Inline, _upper, [Str("x"),]) == [Str("X"),]  #236 (line in Coconut source)
    assert walk(Inline, _upper, str_("x")) == str_("X")  #237 (line in Coconut source)
    _coconut_type_expr_1 = lambda: not TYPE_CHECKING and _coconut.typing.Sequence[Inline]  #238 (line in Coconut source)
    assert walk(_coconut.Annotated['_coconut.typing.Sequence[Inline]', _coconut_type_expr_1], lambda xs: xs[1:], page.blocks[0]) == Para(  #238 (line in Coconut source)
        [Space(), Emph([]), Note([Plain([]),])])  #239 (line in Coconut source)
    _coconut_type_expr_2 = lambda: not TYPE_CHECKING and _coconut.typing.Sequence[Block]  #241 (line in Coconut source)
    assert walk(_coconut.Annotated['_coconut.typing.Sequence[Block]', _coconut_type_expr_2], lambda xs: [*xs, HorizontalRule()], doc("x")).blocks == [  #241 (line in Coconut source)
        Plain([Str("x"),]), HorizontalRule()]  #242 (line in Coconut source)
    assert unIO(walkM(Inline, _coconut_forward_compose(_upper, const, IO), page)) == changed  #244 (line in Coconut source)
    assert walkM(Block, const(Nothing()), page) == Nothing()  #245 (line in Coconut source)
    assert walk(MetaValue, const(MetaBool(True)), page.meta) == Meta({  #246 (line in Coconut source)
        "title": MetaBool(True)})  #247 (line in Coconut source)
    assert walk(Meta, const(nullMeta), page) == Pandoc(nullMeta, page.blocks)  #249 (line in Coconut source)



def test_walk_properties():  #252 (line in Coconut source)
    assert _holds(Pandoc, lambda doc: walk(Inline, ident, doc) == doc)  #253 (line in Coconut source)
    _coconut_type_expr_3 = lambda: not TYPE_CHECKING and _coconut.typing.Sequence[Block]  #254 (line in Coconut source)
    assert _holds(Pandoc, lambda doc: walk(_coconut.Annotated['_coconut.typing.Sequence[Block]', _coconut_type_expr_3], ident, doc) == doc)  #254 (line in Coconut source)
    assert _holds(  #255 (line in Coconut source)
        Pandoc, lambda doc: query(Inline, _strs, walk(Inline, _upper, doc))  #256 (line in Coconut source)
        == [s.upper() for s in query(Inline, _strs, doc)]  #257 (line in Coconut source)
        or not query(Inline, _strs, doc))  #258 (line in Coconut source)



def test_directions():  #262 (line in Coconut source)
    if TYPE_CHECKING:  #263 (line in Coconut source)
        def unwrap(x: Inline) -> Inline:  #263 (line in Coconut source)

            _coconut_case_fields_3 = _coconut_match_fields(None, Emph, 'Emph', 1)  # type: _coconut_matched_fields  #265 (line in Coconut source)
            if _coconut.isinstance(x, Emph) and _coconut.bool():  #265 (line in Coconut source)
                _coconut_case_item_0 = _coconut.data_fields_tuple(_coconut.fields_of(Emph)(x))[0]  #265 (line in Coconut source)
                assert _coconut.isinstance(_coconut_case_item_0, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_0, (_coconut.str, _coconut.bytes))  #265 (line in Coconut source)
                assert _coconut.len(_coconut_case_item_0) == 1  #265 (line in Coconut source)
                _coconut_case_x_0 = _coconut_case_item_0[0]  # pyright: ignore[reportGeneralTypeIssues]  #265 (line in Coconut source)
                return _coconut_case_x_0  #265 (line in Coconut source)
            return x  #266 (line in Coconut source)

    else:  #263 (line in Coconut source)
        @_coconut_match_params('0 x', {"x": 'Inline', "return": 'Inline'}, closure={"Inline": lambda: Inline})  #263 (line in Coconut source)
        def unwrap(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #263 (line in Coconut source)

            _coconut_match_check_2 = False  # type: _coconut.bool  #263 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #263 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #263 (line in Coconut source)
            if not _coconut_match_check_2:  #265 (line in Coconut source)
                if _coconut_match_args_len == 1:  #265 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_args[0]  #265 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_7, Emph if TYPE_CHECKING or _coconut_type(Emph) is _coconut_type else _coconut_checkable(Emph)):  #265 (line in Coconut source)
                        _coconut_match_temp_8 = _coconut_match_fields(_coconut_match_temp_7, Emph, 'Emph', 1)  # type: _coconut_matched_fields  #265 (line in Coconut source)
                        if _coconut_match_temp_8 is not None:  #265 (line in Coconut source)
                            _coconut_match_temp_9 = _coconut_match_temp_8[0]  #265 (line in Coconut source)
                            if ((_coconut.isinstance(_coconut_match_temp_9, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_9, _coconut.list) or _coconut.isinstance(_coconut_match_temp_9, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_9, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_9) == 1):  #265 (line in Coconut source)
                                _coconut_match_set_name_x = _coconut_match_temp_9[0]  #265 (line in Coconut source)
                                if not _coconut_match_kwargs:  #265 (line in Coconut source)
                                    _coconut_match_check_2 = True  #265 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_8 is None:  #265 (line in Coconut source)
                            _coconut_match_check_2 = None  #265 (line in Coconut source)
                            _coconut_match_left_out_2 = (_coconut_match_temp_7, Emph, 'Emph', 1, ())  #265 (line in Coconut source)
                if _coconut_match_check_2:  #265 (line in Coconut source)
                    x = _coconut_match_set_name_x  #265 (line in Coconut source)
                    if _coconut_match_check_2 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_9, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_9, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_9, _coconut.str_like_types)):  #265 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(Emph([x]))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #265 (line in Coconut source)

                    return x  #265 (line in Coconut source)

            if not _coconut_match_check_2:  #266 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #266 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #266 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_10  #266 (line in Coconut source)
                    if not _coconut_match_kwargs:  #266 (line in Coconut source)
                        _coconut_match_check_2 = True  #266 (line in Coconut source)
                if _coconut_match_check_2:  #266 (line in Coconut source)
                    x = _coconut_match_set_name_x  #266 (line in Coconut source)

                    return x  #266 (line in Coconut source)


            if not _coconut_match_check_2:  #263 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def unwrap', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_2 is None and _coconut_match_left_out_2)  #263 (line in Coconut source)




    nested = Emph([Emph([Emph([Str("x"), Str("y")]),]),])  #268 (line in Coconut source)
    assert bottomUp(Inline, unwrap, nested) == Emph([Str("x"), Str("y")])  #269 (line in Coconut source)
    assert topDown(Inline, unwrap, nested) == Emph([Emph([Str("x"), Str("y")]),])  #270 (line in Coconut source)


# Building:



def test_inlines():  #276 (line in Coconut source)
    assert text("a  b\n c") == Inlines([  #277 (line in Coconut source)
        Str("a"), Space(), Str("b"), SoftBreak(), Str("c")])  #278 (line in Coconut source)
    assert "a" + str_("b") + "c " + " d" == Inlines([Str("abc"), Space(), Str("d")])  #280 (line in Coconut source)
    assert emph("a") + emph(" b") + strong("c") == Inlines([  #281 (line in Coconut source)
        Emph([Str("a"), Space(), Str("b")]), Strong([Str("c"),])])  #282 (line in Coconut source)
    breaks = [space, softbreak, linebreak]  #284 (line in Coconut source)
    assert [toList(a + b) for a in breaks for b in breaks] == [  #285 (line in Coconut source)
        [Space(),], [SoftBreak(),], [LineBreak(),],  #286 (line in Coconut source)
        [SoftBreak(),], [SoftBreak(),], [LineBreak(),]  #287 (line in Coconut source)
        , [LineBreak(),], [LineBreak(),], [LineBreak(), LineBreak()]]  #288 (line in Coconut source)
    assert trimInlines(" a b \n") == text("a b")  #290 (line in Coconut source)
    assert isNull(plain("")) and not isNull(para(""))  #291 (line in Coconut source)
    assert singleton(Str("a")) == fromList([Str("a"),]) == text("a")  #292 (line in Coconut source)
    assert singleton(HorizontalRule()) == horizontalRule  #293 (line in Coconut source)
    assert _holds(Inlines, lambda xs: xs + Inlines([]) == xs == Inlines([]) + xs)  #294 (line in Coconut source)



def test_tables():  #297 (line in Coconut source)
    @_coconut_tco  #298 (line in Coconut source)
    def named(name: str, height: int, width: int) -> Cell:  #298 (line in Coconut source)
        return _coconut_tail_call_of(cellWith)((name, [], []), AlignDefault(), height, width, "")  #299 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(named, None, lambda: {"str": lambda: str, "int": lambda: int, "Cell": lambda: Cell})  #298 (line in Coconut source)


    def rows(*cells: T.Any) -> _coconut.typing.Sequence[Row]:  #301 (line in Coconut source)
        return [Row(nullAttr, list(row)) for row in cells]  #301 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(rows, None, lambda: {"T": lambda: T, "_coconut": lambda: _coconut, "Row": lambda: Row})  #301 (line in Coconut source)


    heads = rows(  #302 (line in Coconut source)
        [named("a", 1, 1), named("b", 3, 2)], [named("c", 2, 2), named("d", 1, 1)])  #303 (line in Coconut source)
    final = rows([named("a", 1, 1), named("b", 2, 2)], [named("c", 1, 1),])  #305 (line in Coconut source)
    body = TableBody(  #306 (line in Coconut source)
        nullAttr,  #307 (line in Coconut source)
        RowHeadColumns(1),  #308 (line in Coconut source)
        rows([], [named("g", -7, 0), named("h", 4, 1)]),  #309 (line in Coconut source)
        rows([named("e", 4, 3), named("f", 4, 3)], [], [emptyCell,]))  #310 (line in Coconut source)
    final_body = TableBody(  #312 (line in Coconut source)
        nullAttr,  #313 (line in Coconut source)
        RowHeadColumns(1),  #314 (line in Coconut source)
        rows([emptyCell,] * 3, [named("g", 1, 1), named("h", 1, 1), emptyCell]),  #315 (line in Coconut source)
        rows([named("e", 3, 1), named("f", 3, 2)], [], []))  #316 (line in Coconut source)
    columns = [(AlignDefault(), ColWidthDefault()),] * 3  #318 (line in Coconut source)
    made = table(  #319 (line in Coconut source)
        emptyCaption,  #320 (line in Coconut source)
        columns,  #321 (line in Coconut source)
        TableHead(nullAttr, heads),  #322 (line in Coconut source)
        [body,],  #323 (line in Coconut source)
        TableFoot(nullAttr, heads))  #324 (line in Coconut source)
    assert made == singleton(Table(  #326 (line in Coconut source)
        nullAttr,  #327 (line in Coconut source)
        emptyCaption,  #328 (line in Coconut source)
        columns,  #329 (line in Coconut source)
        TableHead(nullAttr, final),  #330 (line in Coconut source)
        [final_body,],  #331 (line in Coconut source)
        TableFoot(nullAttr, final)))  #332 (line in Coconut source)
    assert _holds(TableBody, lambda x: (  #334 (line in Coconut source)
        normalizeTableBody(4, normalizeTableBody(4, x)) == normalizeTableBody(4, x)))  #335 (line in Coconut source)
    assert _holds(TableHead, lambda x: (  #337 (line in Coconut source)
        [sum((c.colSpan for c in row.cells)) for row in normalizeTableHead(4, x).rows[:1]]  #338 (line in Coconut source)
        == [4,] * len(x.rows[:1])))  #339 (line in Coconut source)



def test_figures():  #343 (line in Coconut source)
    assert simpleFigure("c", "u", "t") == singleton(Figure(  #344 (line in Coconut source)
        nullAttr,  #345 (line in Coconut source)
        Caption(nothing, [Plain([Str("c"),]),]),  #346 (line in Coconut source)
        [Plain([Image(nullAttr, [], ("u", "t")),]),]))  #347 (line in Coconut source)
    old = SimpleFigure(nullAttr, [Str("c"),], ("u", "t"))  #349 (line in Coconut source)
    assert old == Para([Image(nullAttr, [Str("c"),], ("u", "fig:t")),])  #350 (line in Coconut source)
    assert matchSimpleFigure(old) == Just((nullAttr, [Str("c"),], ("u", "t")))  #351 (line in Coconut source)
    assert matchSimpleFigure(Para([])) == nothing  #352 (line in Coconut source)


# Filters:



_filter = """
import prelude
from prelude.Text.Pandoc.JSON import *

def change(form):
    return lambda x: (
        [Str(x.text), Str(form.x.name)] if isinstance(x, Str)
        else [] if isinstance(x, Space)
        else prelude.IO(lambda: Strong(x.inlines)) if isinstance(x, Emph)
        else x
    )

prelude.unIO(toJSONFilterWith(Inline, change))
"""  #371 (line in Coconut source)


def test_filter():  #374 (line in Coconut source)
    version = makeVersion([1, 23, 1])  #375 (line in Coconut source)
    page = doc(para("a " + emph("b c")))  #376 (line in Coconut source)
    done = subprocess.run(  #377 (line in Coconut source)
        [sys.executable, "-c", _filter, "html"],  #378 (line in Coconut source)
        input=encodePandoc(page, version),  #379 (line in Coconut source)
        stdout=subprocess.PIPE,  #380 (line in Coconut source)
        check=True,  #381 (line in Coconut source)
        cwd=str(Path(__file__).resolve().parent.parent.parent))  #382 (line in Coconut source)
    assert decodeVersioned(done.stdout) == Right((version, doc(Blocks([Para([  #384 (line in Coconut source)
        Str("a"), Str("html"), Strong([Str("b"), Str("html"), Str("c"), Str("html")])]),]))))  #385 (line in Coconut source)


# Markdown:



def test_commonmark():  #392 (line in Coconut source)
    assert _blocks(Cm, "# Hi *there*\n\n1) a\n2) b\n\n> `c` &amp;\n\n```py x\nd\n```\n") == [  #393 (line in Coconut source)
        Header(1, nullAttr, [Str("Hi"), Space(), Emph([Str("there"),])]),  #394 (line in Coconut source)
        OrderedList(  #395 (line in Coconut source)
            (1, Decimal(), OneParen()), [[Plain([Str("a"),]),], [Plain([Str("b"),]),]]),  #396 (line in Coconut source)
        BlockQuote([Para([Code(nullAttr, "c"), Space(), Str("&")]),]),  #398 (line in Coconut source)
        CodeBlock(("", ["py",], []), "d")]  #399 (line in Coconut source)
    assert _blocks(Cm, "") == []  #401 (line in Coconut source)
    assert _blocks(Cm, "- a\n\n- b\n") == [  #402 (line in Coconut source)
        BulletList([[Para([Str("a"),]),], [Para([Str("b"),]),]]),]  #403 (line in Coconut source)
    assert _blocks(Cm, "<b>\n\n![x](y 'z')<i>") == [  #405 (line in Coconut source)
        RawBlock(Format("html"), "<b>\n"),  #406 (line in Coconut source)
        Para(  #407 (line in Coconut source)
            [Image(nullAttr, [Str("x"),], ("y", "z")), RawInline(Format("html"), "<i>")])]  #408 (line in Coconut source)



def test_commonmark_extensions():  #413 (line in Coconut source)
    assert _blocks(Cm, 'x[^1] "~~y~~" $z$ :smile:\n\n[^1]: n\n', *(  #414 (line in Coconut source)
        footnoteSpec, smartPunctuationSpec, strikethroughSpec, mathSpec, emojiSpec  #415 (line in Coconut source)
        )) == [Para([  #416 (line in Coconut source)
        Str("x"), Note([Para([Str("n"),]),]), Space(),  #417 (line in Coconut source)
        Quoted(DoubleQuote(), [Strikeout([Str("y"),]),]), Space(),  #418 (line in Coconut source)
        Math(InlineMath(), "z"), Space(),  #419 (line in Coconut source)
        Span(("", ["emoji",], [("data-emoji", "smile"),]), [Str("😄"),])]),]  #420 (line in Coconut source)
    assert _blocks(Cm, "|a|b|\n|-:|-|\n|1|2|\n", pipeTableSpec) == toList(table(  #422 (line in Coconut source)
        emptyCaption,  #423 (line in Coconut source)
        [(AlignRight(), ColWidthDefault()), (AlignDefault(), ColWidthDefault())],  #424 (line in Coconut source)
        TableHead(nullAttr, [Row(nullAttr, [simpleCell("a"), simpleCell("b")]),]),  #425 (line in Coconut source)
        [TableBody(nullAttr, RowHeadColumns(0), [], [  #426 (line in Coconut source)
            Row(nullAttr, [simpleCell("1"), simpleCell("2")]),]),],  #427 (line in Coconut source)
        TableFoot(nullAttr, [])))  #429 (line in Coconut source)
    assert _blocks(Cm, "- [x] a\n- [ ] b\n", taskListSpec) == [BulletList([  #431 (line in Coconut source)
        [Plain([Str("☒"), Space(), Str("a")]),], [Plain([Str("☐"), Space(), Str("b")]),]]),]  #432 (line in Coconut source)
    assert _blocks(Cm, "a\n: b\n", definitionListSpec) == [  #434 (line in Coconut source)
        DefinitionList([([Str("a"),], [[Plain([Str("b"),]),],]),]),]  #435 (line in Coconut source)
    assert _blocks(Cm, "> [!TIP]\n> x\n", alertSpec) == [Div(("", ["tip",], []),  #437 (line in Coconut source)
        [Div(("", ["title",], []), [Para([Str("Tip"),]),]), Para([Str("x"),])]),]  #438 (line in Coconut source)
    assert _blocks(  #440 (line in Coconut source)
        Cm, "::: {.a #b}\n# c {k=v}\n\n{.d}\ne\n:::\n", fencedDivSpec, attributesSpec  #441 (line in Coconut source)
        ) == [Div(("b", ["a",], []),  #442 (line in Coconut source)
        [Header(1, ("", [], [("k", "v"),]), [Str("c"),]),  #443 (line in Coconut source)
        Div(("", ["d",], [("wrapper", "1"),]), [Para([Str("e"),]),])]),]  #444 (line in Coconut source)



def test_ranges():  #448 (line in Coconut source)
    assert _blocks(RangedCm, "*a*\n") == [Div(  #449 (line in Coconut source)
        ("", [], [("wrapper", "1"), ("data-pos", "1:1-2:1")]),  #450 (line in Coconut source)
        [Para([Span(  #451 (line in Coconut source)
            ("", [], [("wrapper", "1"), ("data-pos", "1:1-1:4")]), [Emph([Span(  #452 (line in Coconut source)
                ("", [], [("wrapper", "1"), ("data-pos", "1:2-1:3")]), [Str("a"),]),]),]),]),]),]  #453 (line in Coconut source)



def test_plain_text():  #459 (line in Coconut source)
    found: T.Any = commonmarkWith(  #460 (line in Coconut source)
        Cm,  #461 (line in Coconut source)
        mappend(smartPunctuationSpec, mappend(emojiSpec, defaultSyntaxSpec)),  #462 (line in Coconut source)
        "",  #463 (line in Coconut source)
        "'a' **b** `c` :smile:")  #464 (line in Coconut source)
    assert toPlainText(found.x) == "‘a’ b c :smile:"  #466 (line in Coconut source)



@pytest.mark.skipif(shutil.which("pandoc") is None, reason="there's no pandoc here")  #469 (line in Coconut source)
def test_with_pandoc():  #470 (line in Coconut source)
    """What pandoc itself reads and writes is the same."""  #471 (line in Coconut source)
    source = "# Hi *x*\n\n1. a `b`\n\n   > c\n\n[l](u 't') <!-- x -->\n\n***\n"  #472 (line in Coconut source)

    def pandoc(given: bytes, *args: str) -> bytes:  #474 (line in Coconut source)
        return subprocess.run(  #475 (line in Coconut source)
            ["pandoc", *args], input=given, stdout=subprocess.PIPE, check=True  #476 (line in Coconut source)
            ).stdout  #477 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(pandoc, None, lambda: {"bytes": lambda: bytes, "str": lambda: str})  #474 (line in Coconut source)


    found: T.Any = commonmark(Cm, "", source)  #479 (line in Coconut source)
    version, page = T.cast(  #480 (line in Coconut source)
        T.Any, decodeVersioned(pandoc(source.encode(), "-f", "commonmark", "-t", "json"))  #481 (line in Coconut source)
        ).x  #482 (line in Coconut source)
    assert doc(found.x.unCm) == page  #483 (line in Coconut source)
    native = pandoc(encodePandoc(page, version), "-f", "json", "-t", "native")  #484 (line in Coconut source)
    _coconut_type_expr_4 = lambda: not TYPE_CHECKING and _coconut.typing.Sequence[Block]  #485 (line in Coconut source)
    assert readMaybe(native.decode(), _coconut.Annotated['_coconut.typing.Sequence[Block]', _coconut_type_expr_4]) == Just(page.blocks)  #485 (line in Coconut source)
