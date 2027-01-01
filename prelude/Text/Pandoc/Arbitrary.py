#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x2b1b799c

# Compiled with Coconut version 3.4.0-post_dev140
# This file was compiled from ../../../prelude-source/Text/Pandoc/Arbitrary.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Text.Pandoc.Arbitrary: random documents, and parts of them, for QuickCheck.
Import this for arbitrary(Pandoc), arbitrary(Inline), and so on.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev140', '39', True)
    _coconut_cached__coconut__ = _coconut_sys.modules.get('__coconut__')
    _coconut_file_dir = _coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.abspath(__file__))))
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
            _coconut_module_name = ".".join((__name__ if "__path__" in globals() else __name__.rpartition(".")[0]).split(".")[:-2])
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



if TYPE_CHECKING:  #6 (line in Coconut source)
    import typing as T  #6 (line in Coconut source)
else:  #6 (line in Coconut source)
    try:  #6 (line in Coconut source)
        T = _coconut.typing  #6 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #6 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #6 (line in Coconut source)

from prelude.base.classes import pure  #8 (line in Coconut source)
from prelude.base.foldable import mapM  #9 (line in Coconut source)
from prelude.base.instances import instance  #10 (line in Coconut source)
from prelude.base.types import Just  #11 (line in Coconut source)
from prelude.base.types import nothing  #11 (line in Coconut source)
from prelude.Test.QuickCheck import arbitrary  #12 (line in Coconut source)
from prelude.Test.QuickCheck import choose  #12 (line in Coconut source)
from prelude.Test.QuickCheck import elements  #12 (line in Coconut source)
from prelude.Test.QuickCheck import frequency  #12 (line in Coconut source)
from prelude.Test.QuickCheck import Gen  #12 (line in Coconut source)
from prelude.Test.QuickCheck import listOf  #12 (line in Coconut source)
from prelude.Test.QuickCheck import listOf1  #12 (line in Coconut source)
from prelude.Test.QuickCheck import resize  #12 (line in Coconut source)
from prelude.Test.QuickCheck import suchThat  #12 (line in Coconut source)
from prelude.Test.QuickCheck import vectorOf  #12 (line in Coconut source)
from prelude.Text.Pandoc.Builder import Blocks  #24 (line in Coconut source)
from prelude.Text.Pandoc.Builder import Inlines  #24 (line in Coconut source)
from prelude.Text.Pandoc.Builder import setAuthors  #24 (line in Coconut source)
from prelude.Text.Pandoc.Builder import setDate  #24 (line in Coconut source)
from prelude.Text.Pandoc.Builder import setTitle  #24 (line in Coconut source)
_coconut_star_import_0 = _coconut_star_import(_coconut.globals(), "prelude.Text.Pandoc.Definition")  # NOQA (this is about all of it)  #31 (line in Coconut source)
from prelude.Text.Pandoc.Definition import *  # NOQA (this is about all of it)  #31 (line in Coconut source)
_coconut_star_import_0.finish()  # NOQA (this is about all of it)  #31 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #34 (line in Coconut source)
if TYPE_CHECKING:  #34 (line in Coconut source)
    _Weighted = _coconut.TypeAliasType("_Weighted", 'T.List[(_coconut.typing.Tuple[int, Gen[_coconut_typevar_A_0]])]', type_params=(_coconut_typevar_A_0,))  # type: _coconut.typing.TypeAlias  #34 (line in Coconut source)
else:  #34 (line in Coconut source)
    _Weighted = _coconut_type_alias('_Weighted', 'T.List[(_coconut.typing.Tuple[int, Gen[_coconut_typevar_A_0]])]', _coconut.globals(), None, None, (_coconut_typevar_A_0,))  #34 (line in Coconut source)



@_coconut_tco  #37 (line in Coconut source)
def _make(constructor: T.Any, *fields: Gen[T.Any]) -> Gen[T.Any]:  #37 (line in Coconut source)
    """Something whose fields are from these."""  #38 (line in Coconut source)
    return _coconut_tail_call_of(mapM(ident, fields).__fmap__)(lambda xs: constructor(*xs))  #39 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_make)  #37 (line in Coconut source)


_string: Gen[str] = resize(8, listOf(frequency([  #42 (line in Coconut source)
    (9, elements([chr(i) for i in range(32, 128)])),  #43 (line in Coconut source)
    (1, elements([chr(i) for i in range(128, 10000)]))  #44 (line in Coconut source)
    ]))).__fmap__("".join)  #45 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #42 (line in Coconut source)

_attr: Gen[Attr] = _make(  #47 (line in Coconut source)
    (_coconut_comma_op),  #48 (line in Coconut source)
    elements(["", "loc"]),  #49 (line in Coconut source)
    elements([[], ["haskell",], ["c", "numberLines"]]),  #50 (line in Coconut source)
    elements([[], [("start", "22"),], [("a", "11"), ("b_2", "a b c")]]))  #51 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #47 (line in Coconut source)

_target: Gen[Target] = _make((_coconut_comma_op), _string, _string)  #54 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #54 (line in Coconut source)


@_coconut_tco  #57 (line in Coconut source)
def _lists(x: Gen[T.Any]) -> Gen[T.List[T.Any]]:  #57 (line in Coconut source)
    return _coconut_tail_call_of(listOf1(x).__fmap__)(list)  #57 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_lists)  #57 (line in Coconut source)


@_coconut_tco  #60 (line in Coconut source)
def _some(n: int, x: Gen[T.Any]) -> Gen[T.List[T.Any]]:  #60 (line in Coconut source)
    """Up to n of something."""  #61 (line in Coconut source)
    return _coconut_tail_call_of(choose((0, n)).__bind__(lambda k: vectorOf(k, x)).__fmap__)(list)  #62 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_some)  #60 (line in Coconut source)


@_coconut_tco  #65 (line in Coconut source)
def _inline_list(n: int) -> Gen[T.List[Inline]]:  #65 (line in Coconut source)
    return _coconut_tail_call_of(suchThat)(_lists(_inline(n)), lambda xs: xs[0] not in (Space(), SoftBreak()))  #66 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_inline_list)  #65 (line in Coconut source)


@_coconut_tco  #69 (line in Coconut source)
def _inline(n: int) -> Gen[T.Any]:  #69 (line in Coconut source)
    """Text that's nested this deeply at most."""  #70 (line in Coconut source)
    flat: _Weighted[T.Any] = [  #71 (line in Coconut source)
        (60, _make(Str, _string)),  #72 (line in Coconut source)
        (40, pure(Space())),  #73 (line in Coconut source)
        (10, pure(SoftBreak())),  #74 (line in Coconut source)
        (10, pure(LineBreak())),  #75 (line in Coconut source)
        (10, _make(Code, _attr, _string)),  #76 (line in Coconut source)
        (5, elements([  #77 (line in Coconut source)
            RawInline(Format("html"), '<a id="eek">'),  #78 (line in Coconut source)
            RawInline(Format("latex"), "\\my{command}")]))]  #79 (line in Coconut source)
    if n <= 1:  #82 (line in Coconut source)
        return _coconut_tail_call_of(frequency)(flat)  #83 (line in Coconut source)
    inside = _inline_list(n - 1)  #84 (line in Coconut source)
    _coconut_type_expr_0 = lambda: not TYPE_CHECKING and _coconut.typing.Sequence[Citation]  #85 (line in Coconut source)
    nested: _Weighted[T.Any] = [  #85 (line in Coconut source)
        *((10, _make(constructor, inside)) for constructor in (  #86 (line in Coconut source)
            Emph, Underline, Strong, Strikeout, Superscript, Subscript, SmallCaps)),  #87 (line in Coconut source)
        (10, _make(Span, _attr, inside)),  #89 (line in Coconut source)
        (10, _make(Quoted, arbitrary(QuoteType), inside)),  #90 (line in Coconut source)
        (10, _make(Math, arbitrary(MathType), _string)),  #91 (line in Coconut source)
        (10, _make(Link, _attr, inside, _target)),  #92 (line in Coconut source)
        (10, _make(Image, _attr, inside, _target)),  #93 (line in Coconut source)
        (2, _make(Cite, arbitrary(_coconut.Annotated['_coconut.typing.Sequence[Citation]', _coconut_type_expr_0]), _inline_list(1))),  #94 (line in Coconut source)
        (2, _make(Note, resize(3, _lists(_block(n - 1)))))]  #95 (line in Coconut source)
    return _coconut_tail_call_of(frequency)([*flat, *nested])  #97 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_inline)  #69 (line in Coconut source)


@_coconut_tco  #100 (line in Coconut source)
def _list_attributes() -> Gen[ListAttributes]:  #100 (line in Coconut source)
    return _coconut_tail_call_of(_make)((_coconut_comma_op),  #100 (line in Coconut source)
        suchThat(arbitrary(int), (_coconut_complex_partial(_coconut.operator.gt, {1: 0}, 2, ()))),  #102 (line in Coconut source)
        arbitrary(ListNumberStyle),  #103 (line in Coconut source)
        arbitrary(ListNumberDelim))  #104 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_list_attributes)  #100 (line in Coconut source)


@_coconut_tco  #108 (line in Coconut source)
def _block(n: int) -> Gen[T.Any]:  #108 (line in Coconut source)
    """A block that's nested this deeply at most."""  #109 (line in Coconut source)
    line = _inline_list(n - 1)  #110 (line in Coconut source)
    flat: _Weighted[T.Any] = [  #111 (line in Coconut source)
        (10, _make(Plain, line)),  #112 (line in Coconut source)
        (15, _make(Para, line)),  #113 (line in Coconut source)
        (5, _make(CodeBlock, _attr, _string)),  #114 (line in Coconut source)
        (3, _make(LineBlock, _lists(line))),  #115 (line in Coconut source)
        (2, elements([  #116 (line in Coconut source)
            RawBlock(Format("html"), "<div>\n*&amp;*\n</div>"),  #117 (line in Coconut source)
            RawBlock(Format("latex"), "\\begin[opt]{env}\nhi\n{\\end{env}")])),  #118 (line in Coconut source)
        (5, _make(Header, choose((1, 6)), pure(nullAttr), line)),  #120 (line in Coconut source)
        (2, pure(HorizontalRule()))]  #121 (line in Coconut source)
    if n <= 0:  #123 (line in Coconut source)
        return _coconut_tail_call_of(frequency)(flat)  #124 (line in Coconut source)
    inside = _lists(_block(n - 1))  #125 (line in Coconut source)
    nested: _Weighted[T.Any] = [  #126 (line in Coconut source)
        (5, _make(BlockQuote, inside)),  #127 (line in Coconut source)
        (5, _make(OrderedList, _list_attributes(), _lists(inside))),  #128 (line in Coconut source)
        (5, _make(BulletList, _lists(inside))),  #129 (line in Coconut source)
        (5, _make(DefinitionList, _lists(_make((_coconut_comma_op), line, _lists(inside))))),  #130 (line in Coconut source)
        (5, _make(Div, _attr, inside)),  #131 (line in Coconut source)
        (2, _table(n - 1)),  #132 (line in Coconut source)
        (2, _make(Figure, _attr, _caption(n - 1), inside))]  #133 (line in Coconut source)
    return _coconut_tail_call_of(frequency)([*flat, *nested])  #135 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_block)  #108 (line in Coconut source)


@_coconut_tco  #138 (line in Coconut source)
def _caption(n: int) -> Gen[T.Any]:  #138 (line in Coconut source)
    return _coconut_tail_call_of(_make)(  #138 (line in Coconut source)
        Caption,  #139 (line in Coconut source)
        frequency([(1, pure(nothing)), (3, _inline_list(1).__fmap__(Just))]),  #140 (line in Coconut source)
        _some(2, _block(n)))  #141 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_caption)  #138 (line in Coconut source)


@_coconut_tco  #145 (line in Coconut source)
def _table(n: int) -> Gen[T.Any]:  #145 (line in Coconut source)
    return _coconut_tail_call_of(choose((1, 6)).__bind__)(lambda columns: _make(  #145 (line in Coconut source)
        Table,  #146 (line in Coconut source)
        _attr,  #147 (line in Coconut source)
        _caption(n),  #148 (line in Coconut source)
        vectorOf(columns, _make(  #149 (line in Coconut source)
            (_coconut_comma_op),  #150 (line in Coconut source)
            arbitrary(Alignment),  #151 (line in Coconut source)
            elements([ColWidthDefault(), ColWidth(1 / 3), ColWidth(0.25)])  #152 (line in Coconut source)
        )).__fmap__(list),  #153 (line in Coconut source)
        _table_head(n),  #154 (line in Coconut source)
        _some(2, _table_body(n)),  #155 (line in Coconut source)
        _table_foot(n)))  #156 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_table)  #145 (line in Coconut source)


@_coconut_tco  #160 (line in Coconut source)
def _cell(n: int) -> Gen[T.Any]:  #160 (line in Coconut source)
    return _coconut_tail_call_of(_make)(  #160 (line in Coconut source)
        Cell,  #161 (line in Coconut source)
        _attr,  #162 (line in Coconut source)
        arbitrary(Alignment),  #163 (line in Coconut source)
        choose((1, 2)).__fmap__(RowSpan),  #164 (line in Coconut source)
        choose((1, 2)).__fmap__(ColSpan),  #165 (line in Coconut source)
        _some(2, _block(n)))  #166 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_cell)  #160 (line in Coconut source)


@_coconut_tco  #170 (line in Coconut source)
def _row(n: int) -> Gen[T.Any]:  #170 (line in Coconut source)
    return _coconut_tail_call_of(_make)(Row, _attr, _some(5, _cell(n)))  #170 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_row)  #170 (line in Coconut source)


@_coconut_tco  #173 (line in Coconut source)
def _table_head(n: int) -> Gen[T.Any]:  #173 (line in Coconut source)
    return _coconut_tail_call_of(_make)(TableHead, _attr, _some(5, _row(n)))  #173 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_table_head)  #173 (line in Coconut source)


@_coconut_tco  #176 (line in Coconut source)
def _table_body(n: int) -> Gen[T.Any]:  #176 (line in Coconut source)
    return _coconut_tail_call_of(_make)(  #176 (line in Coconut source)
        TableBody,  #177 (line in Coconut source)
        _attr,  #178 (line in Coconut source)
        choose((0, 5)).__fmap__(RowHeadColumns),  #179 (line in Coconut source)
        _some(2, _row(n)),  #180 (line in Coconut source)
        _some(5, _row(n)))  #181 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_table_body)  #176 (line in Coconut source)


@_coconut_tco  #185 (line in Coconut source)
def _table_foot(n: int) -> Gen[T.Any]:  #185 (line in Coconut source)
    return _coconut_tail_call_of(_make)(TableFoot, _attr, _some(5, _row(n)))  #185 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_table_foot)  #185 (line in Coconut source)


@_coconut_tco  #188 (line in Coconut source)
def _citation() -> Gen[T.Any]:  #188 (line in Coconut source)
    return _coconut_tail_call_of(_make)(  #188 (line in Coconut source)
        Citation,  #189 (line in Coconut source)
        listOf(elements("abcdefghijklmnopqrstuvwxyz0123456789_")).__fmap__("".join),  #190 (line in Coconut source)
        _inline_list(1),  #191 (line in Coconut source)
        _inline_list(1),  #192 (line in Coconut source)
        arbitrary(CitationMode),  #193 (line in Coconut source)
        arbitrary(int),  #194 (line in Coconut source)
        arbitrary(int))  #195 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_citation)  #188 (line in Coconut source)


@_coconut_tco  #199 (line in Coconut source)
def _meta() -> Gen[T.Any]:  #199 (line in Coconut source)
    return _coconut_tail_call_of(_make)(  #199 (line in Coconut source)
        lambda title, authors, date:  #200 (line in Coconut source)
            (((setTitle)(title,  #204 (line in Coconut source)
            (setAuthors)(list(filter(((lambda _coconut_obj: _coconut_obj.unMany) if TYPE_CHECKING else _coconut.operator.attrgetter("unMany")), authors)),  #203 (line in Coconut source)
            (setDate)(date,  #202 (line in Coconut source)
            Pandoc(nullMeta, [])))))  #201 (line in Coconut source)
            .meta),  #205 (line in Coconut source)
        arbitrary(Inlines),  #207 (line in Coconut source)
        listOf(arbitrary(Inlines)),  #208 (line in Coconut source)
        arbitrary(Inlines))  #209 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_meta)  #199 (line in Coconut source)


def _arbitrary(tp: T.Any, gen: _coconut.typing.Callable[[], Gen[T.Any]]) -> None:  #213 (line in Coconut source)
    """Declare how a type's random values are made."""  #214 (line in Coconut source)

    @instance(tp)  #216 (line in Coconut source)
    class _Instance():  #217 (line in Coconut source)
        @staticmethod  #218 (line in Coconut source)
        @_coconut_tco  #219 (line in Coconut source)
        def __arbitrary__(*_args: T.Any) -> Gen[T.Any]:  #219 (line in Coconut source)
            return _coconut_tail_call_of(gen)()  #219 (line in Coconut source)



        if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), {"T": lambda: T, "Gen": lambda: Gen})  #219 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_arbitrary)  #213 (line in Coconut source)


_arbitrary(Inline, _coconut_implicit_lambda(lambda _=None: resize(3, _inline(2))))  #222 (line in Coconut source)
_arbitrary(Block, _coconut_implicit_lambda(lambda _=None: resize(3, _block(2))))  #223 (line in Coconut source)
_arbitrary(Inlines, _coconut_implicit_lambda(lambda _=None: listOf(arbitrary(Inline)).__fmap__(_coconut_base_compose(list, (Inlines, 0, False)))))  #224 (line in Coconut source)
_arbitrary(Blocks, _coconut_implicit_lambda(lambda _=None: listOf(arbitrary(Block)).__fmap__(_coconut_base_compose(list, (Blocks, 0, False)))))  #225 (line in Coconut source)
_arbitrary(Caption, _coconut_implicit_lambda(lambda _=None: resize(3, _caption(2))))  #226 (line in Coconut source)
_arbitrary(Cell, _coconut_implicit_lambda(lambda _=None: resize(3, _cell(2))))  #227 (line in Coconut source)
_arbitrary(Row, _coconut_implicit_lambda(lambda _=None: resize(3, _row(2))))  #228 (line in Coconut source)
_arbitrary(TableHead, _coconut_implicit_lambda(lambda _=None: resize(3, _table_head(2))))  #229 (line in Coconut source)
_arbitrary(TableBody, _coconut_implicit_lambda(lambda _=None: resize(3, _table_body(2))))  #230 (line in Coconut source)
_arbitrary(TableFoot, _coconut_implicit_lambda(lambda _=None: resize(3, _table_foot(2))))  #231 (line in Coconut source)
_arbitrary(Citation, _citation)  #232 (line in Coconut source)
_arbitrary(Meta, _meta)  #233 (line in Coconut source)
_arbitrary(Pandoc, _coconut_implicit_lambda(lambda _=None: resize(8, _make(  #234 (line in Coconut source)
    Pandoc, arbitrary(Meta), arbitrary(Blocks).__fmap__(((lambda _coconut_obj: _coconut_obj.unMany) if TYPE_CHECKING else _coconut.operator.attrgetter("unMany")))))))  #235 (line in Coconut source)


__all__ = []  #239 (line in Coconut source)
