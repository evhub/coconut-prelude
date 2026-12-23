#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x7a79bd62

# Compiled with Coconut version 3.4.0-post_dev34
# This file was compiled from ../../../prelude-source/Text/Regex/Base.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Text.Regex.Base (the regex-base package): what the regular expression
modules, Text.Regex.TDFA, Text.Regex.Posix, and Text.Regex.PCRE, have in
common.

In Haskell, the type of a =~ b decides what it gives. Here it's a MatchResult,
which can be used as any of them:

    if "key = 12" =~ "[0-9]+": ...               # Bool
    ("key = 12" =~ "[0-9]+").mrMatch == "12"
    before, m, after, groups = "key = 12" =~ "([a-z]+) *="
    getAllTextMatches("1, 2, 34" =~ "[0-9]+") == ["1", "2", "34"]
    match(makeRegex("[0-9]+"), "1, 2, 34", int) == 3

A string is a str, or bytes, whose offsets are in bytes.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
import os as _coconut_os
_coconut_header_info = ('3.4.0-post_dev34', '39', True)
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
        _coconut_module_name = _coconut_os.path.splitext(_coconut_os.path.basename(_coconut_file_dir))[0]
        if _coconut_module_name and _coconut_module_name[0].isalpha() and all(c.isalpha() or c.isdigit() for c in _coconut_module_name) and _coconut_os.path.exists(_coconut_os.path.join(_coconut_file_dir, "__init__.py")):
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
from __coconut__ import *  # pyright: ignore[reportAssignmentType]
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_SupportsLt, _coconut_SupportsLe, _coconut_SupportsGt, _coconut_SupportsGe, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_matched_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias
if _coconut_pop_path:
    _coconut_sys.path.pop(0)
    _coconut_loaded_header = _coconut_sys.modules.get('__coconut__')
    if _coconut_loaded_header is not None:
        _coconut_headers = _coconut_sys.__dict__.setdefault("_coconut_headers", {})
        _coconut_headers.setdefault(getattr(_coconut_loaded_header, "_coconut_header_info", None), _coconut_loaded_header)
        _coconut_headers.setdefault(_coconut_os.path.dirname(getattr(_coconut_loaded_header, "__file__", None) or ""), _coconut_loaded_header)
if _coconut_other_header is not None:
    _coconut_sys.modules['__coconut__'] = _coconut_other_header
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



if TYPE_CHECKING:  #18 (line in Coconut source)
    import typing as T  #18 (line in Coconut source)
else:  #18 (line in Coconut source)
    try:  #18 (line in Coconut source)
        T = _coconut.typing  #18 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #18 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #18 (line in Coconut source)

from prelude.base.classes import fail  #20 (line in Coconut source)
from prelude.base.classes import pure  #20 (line in Coconut source)
from prelude.base.types import Maybe  #21 (line in Coconut source)
from prelude.base.types import Just  #21 (line in Coconut source)
from prelude.base.types import error  #21 (line in Coconut source)
from prelude.base.types import nothing  #21 (line in Coconut source)
from prelude.Data.Array import Array  #22 (line in Coconut source)
from prelude.Data.Array import elems  #22 (line in Coconut source)
from prelude.Data.Array import listArray  #22 (line in Coconut source)
from prelude.typevars import TypeForm  #23 (line in Coconut source)

#: type MatchOffset = Int
if TYPE_CHECKING:  #26 (line in Coconut source)
    MatchOffset = _coconut.TypeAliasType("MatchOffset", 'int')  # type: _coconut.typing.TypeAlias  #26 (line in Coconut source)
else:  #26 (line in Coconut source)
    MatchOffset = _coconut_type_alias('MatchOffset', 'int', _coconut.globals())  #26 (line in Coconut source)

#: type MatchLength = Int
if TYPE_CHECKING:  #28 (line in Coconut source)
    MatchLength = _coconut.TypeAliasType("MatchLength", 'int')  # type: _coconut.typing.TypeAlias  #28 (line in Coconut source)
else:  #28 (line in Coconut source)
    MatchLength = _coconut_type_alias('MatchLength', 'int', _coconut.globals())  #28 (line in Coconut source)

#: type MatchArray = Array Int (MatchOffset, MatchLength)
#: -- where the whole match is, at 0, and each group; (-1, 0) for a group that
#: --  isn't part of the match
if TYPE_CHECKING:  #32 (line in Coconut source)
    MatchArray = _coconut.TypeAliasType("MatchArray", 'Array[(_coconut.typing.Tuple[int, int])]')  # type: _coconut.typing.TypeAlias  #32 (line in Coconut source)
else:  #32 (line in Coconut source)
    MatchArray = _coconut_type_alias('MatchArray', 'Array[(_coconut.typing.Tuple[int, int])]', _coconut.globals())  #32 (line in Coconut source)

#: type MatchText source = Array Int (source, (MatchOffset, MatchLength))
if TYPE_CHECKING:  #34 (line in Coconut source)
    MatchText = _coconut.TypeAliasType("MatchText", 'Array[(_coconut.typing.Tuple[T.Any, (_coconut.typing.Tuple[int, int])])]')  # type: _coconut.typing.TypeAlias  #34 (line in Coconut source)
else:  #34 (line in Coconut source)
    MatchText = _coconut_type_alias('MatchText', 'Array[(_coconut.typing.Tuple[T.Any, (_coconut.typing.Tuple[int, int])])]', _coconut.globals())  #34 (line in Coconut source)



class RegexLike(T.Protocol):  #37 (line in Coconut source)
    """
    class Extract source => RegexLike regex source
    -- a compiled regular expression: its __spans__(source) method gives where
    --  each match starts and ends, followed by where each group in it does
    --  (or None)
    """  #43 (line in Coconut source)
    def __spans__(self, source: T.Any, /) -> _coconut.typing.Iterable[T.Any]:  #44 (line in Coconut source)
        ...  #44 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #44 (line in Coconut source)

_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #47 (line in Coconut source)

@_coconut_tco  #47 (line in Coconut source)
def _array(xs: _coconut.typing.Sequence[_coconut_typevar_A_0]) -> Array[_coconut_typevar_A_0]:  #47 (line in Coconut source)
    return _coconut_tail_call_of(listArray)((0, len(xs) - 1), xs)  #47 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_array)  #47 (line in Coconut source)


@_coconut_tco  #50 (line in Coconut source)
def _match_array(spans: T.Any) -> Array[(_coconut.typing.Tuple[int, int])]:  #50 (line in Coconut source)
    return _coconut_tail_call_of(_array)([(-1, 0) if span is None else (span[0], span[1] - span[0]) for span in spans])  #51 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_match_array)  #50 (line in Coconut source)


def matchAll(regex: RegexLike, source: T.Any) -> T.List[Array[(_coconut.typing.Tuple[int, int])]]:  #54 (line in Coconut source)
    """
    matchAll :: RegexLike regex source => regex -> source -> [MatchArray]
    -- every match, from left to right; none of them overlap
    """  #58 (line in Coconut source)
    return [_match_array(spans) for spans in regex.__spans__(source)]  #59 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(matchAll)  #54 (line in Coconut source)


@_coconut_tco  #62 (line in Coconut source)
def matchOnce(regex: RegexLike, source: T.Any) -> Maybe[Array[(_coconut.typing.Tuple[int, int])]]:  #62 (line in Coconut source)
    """
    matchOnce :: RegexLike regex source => regex -> source -> Maybe MatchArray
    -- the first match
    """  #66 (line in Coconut source)
    _coconut_case_match_to_0 = next(iter(regex.__spans__(source)), None)  #67 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #68 (line in Coconut source)
    if TYPE_CHECKING:  #68 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #68 (line in Coconut source)
    if _coconut_case_match_to_0 is None:  #68 (line in Coconut source)
        _coconut_case_match_check_0 = True  #68 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #68 (line in Coconut source)
        return nothing  #68 (line in Coconut source)
    if TYPE_CHECKING:  #69 (line in Coconut source)
        spans = _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #69 (line in Coconut source)
        try: assert _coconut_case_match_to_0 is not None  #69 (line in Coconut source)
        finally: pass  #69 (line in Coconut source)
    spans = _coconut_case_match_to_0  #69 (line in Coconut source)
    return _coconut_tail_call_of(Just)(_match_array(spans))  #69 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(matchOnce)  #62 (line in Coconut source)


def matchCount(regex: RegexLike, source: T.Any) -> int:  #72 (line in Coconut source)
    """
    matchCount :: RegexLike regex source => regex -> source -> Int
    """  #75 (line in Coconut source)
    return sum((1 for _ in regex.__spans__(source)))  #76 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(matchCount)  #72 (line in Coconut source)


def matchTest(regex: RegexLike, source: T.Any) -> bool:  #79 (line in Coconut source)
    """
    matchTest :: RegexLike regex source => regex -> source -> Bool
    """  #82 (line in Coconut source)
    return next(iter(regex.__spans__(source)), None) is not None  #83 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(matchTest)  #79 (line in Coconut source)


@_coconut_tco  #86 (line in Coconut source)
def _texts(source: T.Any, places: Array[(_coconut.typing.Tuple[int, int])]) -> T.Any:  #86 (line in Coconut source)
    return _coconut_tail_call_of(_array)([(extract(place, source), place) for place in elems(places)])  #87 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_texts)  #86 (line in Coconut source)


def matchAllText(regex: RegexLike, source: T.Any) -> T.List[Array[T.Any]]:  #90 (line in Coconut source)
    """
    matchAllText :: RegexLike regex source => regex -> source -> [MatchText source]
    -- matchAll, with the text of each match and group
    """  #94 (line in Coconut source)
    return [_texts(source, places) for places in matchAll(regex, source)]  #95 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(matchAllText)  #90 (line in Coconut source)


@_coconut_tco  #98 (line in Coconut source)
def matchOnceText(regex: RegexLike, source: T.Any) -> Maybe[(_coconut.typing.Tuple[T.Any, T.Any, T.Any])]:  #98 (line in Coconut source)
    """
    matchOnceText :: RegexLike regex source
                  => regex -> source -> Maybe (source, MatchText source, source)
    -- the first match, with what's before and after it
    """  #103 (line in Coconut source)
    _coconut_case_match_to_1 = next(iter(regex.__spans__(source)), None)  #104 (line in Coconut source)
    _coconut_case_match_check_1 = False  # type: _coconut.bool  #105 (line in Coconut source)
    if TYPE_CHECKING:  #105 (line in Coconut source)
        _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #105 (line in Coconut source)
    if _coconut_case_match_to_1 is None:  #105 (line in Coconut source)
        _coconut_case_match_check_1 = True  #105 (line in Coconut source)
    if _coconut_case_match_check_1 is True:  #105 (line in Coconut source)
        return nothing  #105 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #106 (line in Coconut source)
        if TYPE_CHECKING:  #106 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #106 (line in Coconut source)
            _coconut_match_set_name_spans = _coconut_sentinel  #106 (line in Coconut source)
            _coconut_match_set_name_start = _coconut_sentinel  #106 (line in Coconut source)
            _coconut_match_set_name_end = _coconut_sentinel  #106 (line in Coconut source)
            spans = _coconut_sentinel  #106 (line in Coconut source)
            start = _coconut_sentinel  #106 (line in Coconut source)
            end = _coconut_sentinel  #106 (line in Coconut source)
        if (not TYPE_CHECKING and (_coconut.isinstance(_coconut_case_match_to_1, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.list)) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.abc.Iterable)):  #106 (line in Coconut source)
            _coconut_match_set_name_spans = _coconut_case_match_to_1  #106 (line in Coconut source)
            _coconut_match_temp_0 = _coconut.list(_coconut_case_match_to_1)  #106 (line in Coconut source)
            if _coconut.len(_coconut_match_temp_0) >= 1:  #106 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_temp_0[0]  #106 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list) or _coconut.isinstance(_coconut_match_temp_1, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_1) == 2):  #106 (line in Coconut source)
                    _coconut_match_set_name_start = _coconut_match_temp_1[0]  #106 (line in Coconut source)
                    _coconut_match_set_name_end = _coconut_match_temp_1[1]  #106 (line in Coconut source)
                    _coconut_case_match_check_1 = True  #106 (line in Coconut source)
        if _coconut_case_match_check_1:  #106 (line in Coconut source)
            spans = _coconut_match_set_name_spans  #106 (line in Coconut source)
            start = _coconut_match_set_name_start  #106 (line in Coconut source)
            end = _coconut_match_set_name_end  #106 (line in Coconut source)
        if _coconut_case_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_1, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.list)) and (not _coconut.isinstance(_coconut_case_match_to_1, _coconut.abc.Sequence) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.str_like_types)) or not (_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_1, _coconut.str_like_types)):  #106 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case [(start, end), *_] as spans =\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #106 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #106 (line in Coconut source)
            return _coconut_tail_call_of(Just)((before(start, source), _texts(source, _match_array(spans)), after(end, source)))  #107 (line in Coconut source)


# Extract:


    raise _coconut_MatchError('match next(iter(regex.__spans__(source)), None):', _coconut_case_match_to_1)  #104 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(matchOnceText)  #98 (line in Coconut source)


_coconut_typevar_S_0 = _coconut.typing.TypeVar("_coconut_typevar_S_0", 'str', 'bytes', infer_variance=True)  #113 (line in Coconut source)

def before(n: int, source: _coconut_typevar_S_0) -> _coconut_typevar_S_0:  #113 (line in Coconut source)
    """
    before :: Extract source => Int -> source -> source
    """  #116 (line in Coconut source)
    return source[:max(n, 0)]  #117 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(before)  #113 (line in Coconut source)


_coconut_typevar_S_1 = _coconut.typing.TypeVar("_coconut_typevar_S_1", 'str', 'bytes', infer_variance=True)  #120 (line in Coconut source)

def after(n: int, source: _coconut_typevar_S_1) -> _coconut_typevar_S_1:  #120 (line in Coconut source)
    """
    after :: Extract source => Int -> source -> source
    """  #123 (line in Coconut source)
    return source[max(n, 0):]  #124 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(after)  #120 (line in Coconut source)


_coconut_typevar_S_2 = _coconut.typing.TypeVar("_coconut_typevar_S_2", 'str', 'bytes', infer_variance=True)  #127 (line in Coconut source)

@_coconut_tco  #127 (line in Coconut source)
def extract(place: (_coconut.typing.Tuple[int, int]), source: _coconut_typevar_S_2) -> _coconut_typevar_S_2:  #127 (line in Coconut source)
    """
    extract :: Extract source => (Int, Int) -> source -> source
    """  #130 (line in Coconut source)
    return _coconut_tail_call_of(before)(place[1], after(place[0], source))  #131 (line in Coconut source)


# The results of a match:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(extract)  #127 (line in Coconut source)


class MatchResult():  #137 (line in Coconut source)
    """
    data MatchResult a = MR
        {mrBefore :: a, mrMatch :: a, mrAfter :: a, mrSubList :: [a], mrSubs :: Array Int a}
    -- the first match of a regular expression: true if there is one, and
    --  otherwise mrBefore is all of the source. As a sequence it's Haskell's
    --  (before, match, after, groups)
    """  #144 (line in Coconut source)

    def __init__(self, regex: RegexLike, source: T.Any) -> None:  #146 (line in Coconut source)
        self.regex = regex  # NOQA (setting the fields of a new object)  #147 (line in Coconut source)
        self.source = source  # NOQA (setting the fields of a new object)  #148 (line in Coconut source)
        self._found = matchOnceText(regex, source)  # NOQA (setting the fields of a new object)  #149 (line in Coconut source)


    def _part(self, i: int, default: T.Any) -> T.Any:  #151 (line in Coconut source)
        _coconut_case_match_to_2 = self._found  #152 (line in Coconut source)
        _coconut_case_match_check_2 = False  # type: _coconut.bool  #153 (line in Coconut source)
        if TYPE_CHECKING:  #153 (line in Coconut source)
            _coconut_match_set_name_parts = _coconut_sentinel  #153 (line in Coconut source)
            parts = _coconut_sentinel  #153 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_2, Just):  #153 (line in Coconut source)
            _coconut_match_temp_2 = _coconut_match_fields(_coconut_case_match_to_2, Just, 'Just', 1)  # type: _coconut_matched_fields  #153 (line in Coconut source)
            if _coconut_match_temp_2 is not None:  #153 (line in Coconut source)
                _coconut_match_set_name_parts = _coconut_match_temp_2[0]  #153 (line in Coconut source)
                _coconut_case_match_check_2 = True  #153 (line in Coconut source)
        if _coconut_case_match_check_2:  #153 (line in Coconut source)
            parts = _coconut_match_set_name_parts  #153 (line in Coconut source)
        if _coconut_case_match_check_2 is True:  #153 (line in Coconut source)
            return parts[i]  #153 (line in Coconut source)
        return default  #154 (line in Coconut source)


    @property  #156 (line in Coconut source)
    @_coconut_tco  #157 (line in Coconut source)
    def mrBefore(self) -> T.Any:  #157 (line in Coconut source)
        return _coconut_tail_call_of(self._part)(0, self.source)  #157 (line in Coconut source)


    @property  #159 (line in Coconut source)
    def mrMatch(self) -> T.Any:  #160 (line in Coconut source)
        return self._texts()[0] if self else self.source[:0]  #160 (line in Coconut source)


    @property  #162 (line in Coconut source)
    @_coconut_tco  #163 (line in Coconut source)
    def mrAfter(self) -> T.Any:  #163 (line in Coconut source)
        return _coconut_tail_call_of(self._part)(2, self.source[:0])  #163 (line in Coconut source)


    @property  #165 (line in Coconut source)
    def mrSubList(self) -> T.List[T.Any]:  #166 (line in Coconut source)
        return self._texts()[1:]  #166 (line in Coconut source)


    @property  #168 (line in Coconut source)
    @_coconut_tco  #169 (line in Coconut source)
    def mrSubs(self) -> Array[T.Any]:  #169 (line in Coconut source)
        return _coconut_tail_call_of(_array)(self._texts())  #169 (line in Coconut source)


    def _texts(self) -> T.List[T.Any]:  #171 (line in Coconut source)
        return [text for text, _ in elems(self._part(1, _array([])))]  #171 (line in Coconut source)


    def __bool__(self) -> bool:  #173 (line in Coconut source)
        return self._found != nothing  #173 (line in Coconut source)


    def __iter__(self) -> T.Iterator[T.Any]:  #175 (line in Coconut source)
        return iter((self.mrBefore, self.mrMatch, self.mrAfter, self.mrSubList))  #175 (line in Coconut source)


    def __eq__(self, other: T.Any) -> bool:  #177 (line in Coconut source)
        return (isinstance)(other, MatchResult) and tuple(self) == tuple(other)  #177 (line in Coconut source)


    def __hash__(self) -> int:  #179 (line in Coconut source)
        return hash((self.mrBefore, self.mrMatch, self.mrAfter))  #179 (line in Coconut source)


    def __repr__(self) -> str:  #181 (line in Coconut source)
        return f"MR {{mrBefore = {self.mrBefore!r}, mrMatch = {self.mrMatch!r}, mrAfter = {self.mrAfter!r}, mrSubList = {self.mrSubList!r}}}"  #182 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #182 (line in Coconut source)

_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #185 (line in Coconut source)

@_coconut_tco  #185 (line in Coconut source)
def match(regex: RegexLike, source: T.Any, tp: TypeForm[_coconut_typevar_A_1]=MatchResult) -> _coconut_typevar_A_1:  #185 (line in Coconut source)
    """
    match :: RegexContext regex source target => regex -> source -> target
    -- target is tp: a MatchResult, or bool; int, for the number of matches;
    --  str or bytes, for the text of the first ("" if there's none); or list,
    --  for the texts of every match, each followed by those of its groups
    """  #191 (line in Coconut source)
    return _coconut_tail_call_of(_as)(tp, regex, source)  #192 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(match)  #185 (line in Coconut source)


@_coconut_tco  #195 (line in Coconut source)
def matchM(regex: RegexLike, source: T.Any, tp: T.Any=MatchResult) -> T.Any:  #195 (line in Coconut source)
    """
    matchM :: (RegexContext regex source target, MonadFail m) => regex -> source -> m target
    -- match, but it fails if there's no match
    """  #199 (line in Coconut source)
    if matchTest(regex, source):  #200 (line in Coconut source)
        return _coconut_tail_call_of(pure)(match(regex, source, tp))  #200 (line in Coconut source)
    return _coconut_tail_call_of(fail)("regex failed to match")  #200 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(matchM)  #195 (line in Coconut source)


if TYPE_CHECKING:  #203 (line in Coconut source)
    @_coconut_tco  #203 (line in Coconut source)
    def _as(tp: T.Any, regex: RegexLike, source: T.Any) -> T.Any:  #203 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #203 (line in Coconut source)
else:  #203 (line in Coconut source)
    @_coconut_tco  #203 (line in Coconut source)
    @_coconut_match_params('0 tp, regex, source', {"tp": 'T.Any', "regex": 'RegexLike', "source": 'T.Any', "return": 'T.Any'})  #204 (line in Coconut source)
    def _as(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #203 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #203 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #203 (line in Coconut source)

        if TYPE_CHECKING:  #203 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #203 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #203 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #203 (line in Coconut source)
        if not _coconut_match_check_0:  #205 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #205 (line in Coconut source)
            if TYPE_CHECKING:  #205 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_sentinel  #205 (line in Coconut source)
                _coconut_match_set_name_regex = _coconut_sentinel  #205 (line in Coconut source)
                _coconut_match_set_name_source = _coconut_sentinel  #205 (line in Coconut source)
                tp = _coconut_sentinel  #205 (line in Coconut source)
                regex = _coconut_sentinel  #205 (line in Coconut source)
                source = _coconut_sentinel  #205 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("tp" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("regex" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("source" in _coconut_match_kwargs)):  #205 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("tp")  #205 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("regex")  #205 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("source")  #205 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_temp_3  #205 (line in Coconut source)
                _coconut_match_set_name_regex = _coconut_match_temp_4  #205 (line in Coconut source)
                _coconut_match_set_name_source = _coconut_match_temp_5  #205 (line in Coconut source)
                if not _coconut_match_kwargs:  #205 (line in Coconut source)
                    _coconut_match_check_0 = True  #205 (line in Coconut source)
            if _coconut_match_check_0:  #205 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #205 (line in Coconut source)
                regex = _coconut_match_set_name_regex  #205 (line in Coconut source)
                source = _coconut_match_set_name_source  #205 (line in Coconut source)
                if tp is MatchResult:  #205 (line in Coconut source)

                    return MatchResult(regex, source)  #205 (line in Coconut source)
                else:  #205 (line in Coconut source)
                    _coconut_match_check_0 = False  #205 (line in Coconut source)

        if not _coconut_match_check_0:  #206 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #206 (line in Coconut source)
            if TYPE_CHECKING:  #206 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #206 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_sentinel  #206 (line in Coconut source)
                _coconut_match_set_name_regex = _coconut_sentinel  #206 (line in Coconut source)
                _coconut_match_set_name_source = _coconut_sentinel  #206 (line in Coconut source)
                tp = _coconut_sentinel  #206 (line in Coconut source)
                regex = _coconut_sentinel  #206 (line in Coconut source)
                source = _coconut_sentinel  #206 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("tp" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("regex" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("source" in _coconut_match_kwargs)):  #206 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("tp")  #206 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("regex")  #206 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("source")  #206 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_temp_6  #206 (line in Coconut source)
                _coconut_match_set_name_regex = _coconut_match_temp_7  #206 (line in Coconut source)
                _coconut_match_set_name_source = _coconut_match_temp_8  #206 (line in Coconut source)
                if not _coconut_match_kwargs:  #206 (line in Coconut source)
                    _coconut_match_check_0 = True  #206 (line in Coconut source)
            if _coconut_match_check_0:  #206 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #206 (line in Coconut source)
                regex = _coconut_match_set_name_regex  #206 (line in Coconut source)
                source = _coconut_match_set_name_source  #206 (line in Coconut source)
                if tp is bool:  #206 (line in Coconut source)

                    return _coconut_tail_call_of(matchTest)(regex, source)  #206 (line in Coconut source)
                else:  #206 (line in Coconut source)
                    _coconut_match_check_0 = False  #206 (line in Coconut source)

        if not _coconut_match_check_0:  #207 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #207 (line in Coconut source)
            if TYPE_CHECKING:  #207 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #207 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_sentinel  #207 (line in Coconut source)
                _coconut_match_set_name_regex = _coconut_sentinel  #207 (line in Coconut source)
                _coconut_match_set_name_source = _coconut_sentinel  #207 (line in Coconut source)
                tp = _coconut_sentinel  #207 (line in Coconut source)
                regex = _coconut_sentinel  #207 (line in Coconut source)
                source = _coconut_sentinel  #207 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("tp" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("regex" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("source" in _coconut_match_kwargs)):  #207 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("tp")  #207 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("regex")  #207 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("source")  #207 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_temp_9  #207 (line in Coconut source)
                _coconut_match_set_name_regex = _coconut_match_temp_10  #207 (line in Coconut source)
                _coconut_match_set_name_source = _coconut_match_temp_11  #207 (line in Coconut source)
                if not _coconut_match_kwargs:  #207 (line in Coconut source)
                    _coconut_match_check_0 = True  #207 (line in Coconut source)
            if _coconut_match_check_0:  #207 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #207 (line in Coconut source)
                regex = _coconut_match_set_name_regex  #207 (line in Coconut source)
                source = _coconut_match_set_name_source  #207 (line in Coconut source)
                if tp is int:  #207 (line in Coconut source)

                    return _coconut_tail_call_of(matchCount)(regex, source)  #207 (line in Coconut source)
                else:  #207 (line in Coconut source)
                    _coconut_match_check_0 = False  #207 (line in Coconut source)

        if not _coconut_match_check_0:  #208 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #208 (line in Coconut source)
            if TYPE_CHECKING:  #208 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #208 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_sentinel  #208 (line in Coconut source)
                _coconut_match_set_name_regex = _coconut_sentinel  #208 (line in Coconut source)
                _coconut_match_set_name_source = _coconut_sentinel  #208 (line in Coconut source)
                tp = _coconut_sentinel  #208 (line in Coconut source)
                regex = _coconut_sentinel  #208 (line in Coconut source)
                source = _coconut_sentinel  #208 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("tp" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("regex" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("source" in _coconut_match_kwargs)):  #208 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("tp")  #208 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("regex")  #208 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("source")  #208 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_temp_12  #208 (line in Coconut source)
                _coconut_match_set_name_regex = _coconut_match_temp_13  #208 (line in Coconut source)
                _coconut_match_set_name_source = _coconut_match_temp_14  #208 (line in Coconut source)
                if not _coconut_match_kwargs:  #208 (line in Coconut source)
                    _coconut_match_check_0 = True  #208 (line in Coconut source)
            if _coconut_match_check_0:  #208 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #208 (line in Coconut source)
                regex = _coconut_match_set_name_regex  #208 (line in Coconut source)
                source = _coconut_match_set_name_source  #208 (line in Coconut source)
                if tp in (str, bytes):  #208 (line in Coconut source)

                    return MatchResult(regex, source).mrMatch  #208 (line in Coconut source)
                else:  #208 (line in Coconut source)
                    _coconut_match_check_0 = False  #208 (line in Coconut source)

        if not _coconut_match_check_0:  #209 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #209 (line in Coconut source)
            if TYPE_CHECKING:  #209 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #209 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_sentinel  #209 (line in Coconut source)
                _coconut_match_set_name_regex = _coconut_sentinel  #209 (line in Coconut source)
                _coconut_match_set_name_source = _coconut_sentinel  #209 (line in Coconut source)
                tp = _coconut_sentinel  #209 (line in Coconut source)
                regex = _coconut_sentinel  #209 (line in Coconut source)
                source = _coconut_sentinel  #209 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("tp" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("regex" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("source" in _coconut_match_kwargs)):  #209 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("tp")  #209 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("regex")  #209 (line in Coconut source)
                _coconut_match_temp_17 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("source")  #209 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_temp_15  #209 (line in Coconut source)
                _coconut_match_set_name_regex = _coconut_match_temp_16  #209 (line in Coconut source)
                _coconut_match_set_name_source = _coconut_match_temp_17  #209 (line in Coconut source)
                if not _coconut_match_kwargs:  #209 (line in Coconut source)
                    _coconut_match_check_0 = True  #209 (line in Coconut source)
            if _coconut_match_check_0:  #209 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #209 (line in Coconut source)
                regex = _coconut_match_set_name_regex  #209 (line in Coconut source)
                source = _coconut_match_set_name_source  #209 (line in Coconut source)
                if (T.get_origin(tp) or tp) is list:  #209 (line in Coconut source)

                    return [[text for text, _ in elems(texts)] for texts in matchAllText(regex, source)]  #210 (line in Coconut source)
                else:  #209 (line in Coconut source)
                    _coconut_match_check_0 = False  #209 (line in Coconut source)

        if not _coconut_match_check_0:  #211 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #211 (line in Coconut source)
            if TYPE_CHECKING:  #211 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #211 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_sentinel  #211 (line in Coconut source)
                tp = _coconut_sentinel  #211 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("tp" not in _coconut_match_kwargs):  #211 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_args[0]  #211 (line in Coconut source)
                if not _coconut_match_kwargs:  #211 (line in Coconut source)
                    _coconut_match_check_0 = True  #211 (line in Coconut source)
            if _coconut_match_check_0:  #211 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #211 (line in Coconut source)

                return _coconut_tail_call_of(error)(f"Text.Regex: a match can't be given as {tp!r}")  #211 (line in Coconut source)



        if _coconut_match_check_0 is False:  #203 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _as:', _coconut_match_args, _coconut_match_kwargs)  #203 (line in Coconut source)




def getAllTextMatches(result: MatchResult) -> T.List[T.Any]:  #214 (line in Coconut source)
    """
    getAllTextMatches :: AllTextMatches [] String -> [String]
    -- the text of every match
    """  #218 (line in Coconut source)
    return [extract(place, result.source) for place in getAllMatches(result)]  #219 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getAllTextMatches)  #214 (line in Coconut source)


def getAllMatches(result: MatchResult) -> T.List[(_coconut.typing.Tuple[int, int])]:  #222 (line in Coconut source)
    """
    getAllMatches :: AllMatches [] (MatchOffset, MatchLength) -> [(MatchOffset, MatchLength)]
    -- where every match is
    """  #226 (line in Coconut source)
    return [elems(places)[0] for places in matchAll(result.regex, result.source)]  #227 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getAllMatches)  #222 (line in Coconut source)


@_coconut_tco  #230 (line in Coconut source)
def getAllTextSubmatches(result: MatchResult) -> T.List[T.Any]:  #230 (line in Coconut source)
    """
    getAllTextSubmatches :: AllTextSubmatches [] String -> [String]
    -- the text of the first match and of each of its groups, if there is one
    """  #234 (line in Coconut source)
    return _coconut_tail_call_of(elems)(result.mrSubs)  #235 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getAllTextSubmatches)  #230 (line in Coconut source)


@_coconut_tco  #238 (line in Coconut source)
def getAllSubmatches(result: MatchResult) -> T.List[(_coconut.typing.Tuple[int, int])]:  #238 (line in Coconut source)
    """
    getAllSubmatches :: AllSubmatches [] (MatchOffset, MatchLength) -> [(MatchOffset, MatchLength)]
    -- where the first match and each of its groups are, if there is one
    """  #242 (line in Coconut source)
    _coconut_case_match_to_3 = matchOnce(result.regex, result.source)  #243 (line in Coconut source)
    _coconut_case_match_check_3 = False  # type: _coconut.bool  #244 (line in Coconut source)
    if TYPE_CHECKING:  #244 (line in Coconut source)
        _coconut_match_set_name_places = _coconut_sentinel  #244 (line in Coconut source)
        places = _coconut_sentinel  #244 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_3, Just):  #244 (line in Coconut source)
        _coconut_match_temp_18 = _coconut_match_fields(_coconut_case_match_to_3, Just, 'Just', 1)  # type: _coconut_matched_fields  #244 (line in Coconut source)
        if _coconut_match_temp_18 is not None:  #244 (line in Coconut source)
            _coconut_match_set_name_places = _coconut_match_temp_18[0]  #244 (line in Coconut source)
            _coconut_case_match_check_3 = True  #244 (line in Coconut source)
    if _coconut_case_match_check_3:  #244 (line in Coconut source)
        places = _coconut_match_set_name_places  #244 (line in Coconut source)
    if _coconut_case_match_check_3 is True:  #244 (line in Coconut source)
        return _coconut_tail_call_of(elems)(places)  #244 (line in Coconut source)
    return []  #245 (line in Coconut source)


# For the modules that make regular expressions:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getAllSubmatches)  #238 (line in Coconut source)


def _operators(make: _coconut.typing.Callable[[T.Any], RegexLike]) -> (_coconut.typing.Tuple[_coconut.typing.Callable[[T.Any, T.Any], MatchResult], _coconut.typing.Callable[[T.Any, T.Any], T.Any]]):  #251 (line in Coconut source)
    """(=~) and (=~~), given what makes a regular expression from a string."""  #252 (line in Coconut source)
    made = memoize(256)(make)  #253 (line in Coconut source)
    regex_of = lambda regex: made(regex) if (isinstance)(regex, (str, bytes)) else regex  #254 (line in Coconut source)
    return lambda source, regex: MatchResult(regex_of(regex), source), lambda source, regex: matchM(regex_of(regex), source)  #255 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_operators)  #251 (line in Coconut source)


__all__ = [  #258 (line in Coconut source)
    "MatchOffset",  #259 (line in Coconut source)
    "MatchLength",  #260 (line in Coconut source)
    "MatchArray",  #261 (line in Coconut source)
    "MatchText",  #262 (line in Coconut source)
    "RegexLike",  #263 (line in Coconut source)
    "matchAll",  #264 (line in Coconut source)
    "matchOnce",  #265 (line in Coconut source)
    "matchCount",  #266 (line in Coconut source)
    "matchTest",  #267 (line in Coconut source)
    "matchAllText",  #268 (line in Coconut source)
    "matchOnceText",  #269 (line in Coconut source)
    "before",  #270 (line in Coconut source)
    "after",  #271 (line in Coconut source)
    "extract",  #272 (line in Coconut source)
    "MatchResult",  #273 (line in Coconut source)
    "match",  #274 (line in Coconut source)
    "matchM",  #275 (line in Coconut source)
    "getAllTextMatches",  #276 (line in Coconut source)
    "getAllMatches",  #277 (line in Coconut source)
    "getAllTextSubmatches",  #278 (line in Coconut source)
    "getAllSubmatches"]  #279 (line in Coconut source)
