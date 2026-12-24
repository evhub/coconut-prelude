#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x9f339108

# Compiled with Coconut version 3.4.0-post_dev37
# This file was compiled from ../../../prelude-source/Data/Text/Metrics.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.Text.Metrics (the text-metrics package): how alike two texts are.

    levenshtein("kitten", "sitting") == 3
    levenshteinNorm("kitten", "sitting") == Fraction(4, 7)
    jaroWinkler("martha", "marhta") == Fraction(173, 180)

The distances count the least number of edits that turn one text into the
other. Each differs in what an edit is:

    levenshtein                      inserting, deleting, or replacing a character
    damerauLevenshtein               also swapping two adjacent characters, which can't be edited again
    unrestrictedDamerauLevenshtein   also swapping two adjacent characters
    indel                            only inserting or deleting a character
    hamming                          only replacing a character

The others are similarities, from 0 to 1, as are the distances whose names
end in Norm. They're all exact, as Fractions.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev37', '39', True)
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



if TYPE_CHECKING:  #21 (line in Coconut source)
    import typing as T  #21 (line in Coconut source)
else:  #21 (line in Coconut source)
    try:  #21 (line in Coconut source)
        T = _coconut.typing  #21 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #21 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #21 (line in Coconut source)

from fractions import Fraction  #23 (line in Coconut source)

from prelude.base.types import Just  #25 (line in Coconut source)
from prelude.base.types import Maybe  #25 (line in Coconut source)
from prelude.base.types import nothing  #25 (line in Coconut source)


# Distances. Each goes along the first text, making a row out of the ones before it: how far what's been read of that text is
#  from each beginning of the second one.


if TYPE_CHECKING:  #32 (line in Coconut source)
    _Row = _coconut.TypeAliasType("_Row", 'T.List[int]')  # type: _coconut.typing.TypeAlias  #32 (line in Coconut source)
else:  #32 (line in Coconut source)
    _Row = _coconut_type_alias('_Row', 'T.List[int]', _coconut.globals())  #32 (line in Coconut source)



def _start(b: str) -> _Row:  #35 (line in Coconut source)
    return [*range(len(b) + 1),]  #35 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_start)  #35 (line in Coconut source)


def _last(rows: _coconut.typing.Iterable[_Row]) -> int:  #38 (line in Coconut source)
    return reduce(lambda _, row: row, rows)[-1]  #38 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_last)  #38 (line in Coconut source)


@_coconut_tco  #41 (line in Coconut source)
def _within(limit: int, a: str, b: str, rows: _coconut.typing.Iterable[_Row]) -> Maybe[int]:  #41 (line in Coconut source)
    """The distance, if it isn't over the limit, stopping at a row that's all over it, since the next can't have less."""  #42 (line in Coconut source)
    if abs(len(a) - len(b)) > limit:  #43 (line in Coconut source)
        return nothing  #44 (line in Coconut source)
    kept = (list)(takewhile(lambda row: min(row) <= limit, rows))  #45 (line in Coconut source)
    if len(kept) == len(a) + 1 and kept[-1][-1] <= limit:  #46 (line in Coconut source)
        return _coconut_tail_call_of(Just)(kept[-1][-1])  #46 (line in Coconut source)
    return nothing  #46 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_within)  #41 (line in Coconut source)


def _levenshtein_rows(a: str, b: str) -> _coconut.typing.Iterable[_Row]:  #49 (line in Coconut source)
    return scan(lambda row, x: _levenshtein_row(row, x, b), a, _start(b))  #50 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_levenshtein_rows)  #49 (line in Coconut source)


def _levenshtein_row(row: _Row, x: str, b: str) -> _Row:  #53 (line in Coconut source)
    if TYPE_CHECKING:  #54 (line in Coconut source)
        _coconut_lambda_0 = (lambda left, _coconut_lambda_arg_1: ([(corner if x == y else 1 + min(left, above, corner)) for [y, corner, above] in ((_coconut_lambda_arg_1,) if _coconut.isinstance(_coconut_lambda_arg_1, _coconut.abc.Iterable) else ())][0]))  #55 (line in Coconut source)
    else:  #54 (line in Coconut source)
        @_coconut_match_params('2 left, _coconut_match_arg_1')  #54 (line in Coconut source)
        def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #54 (line in Coconut source)
            _coconut_match_check_0 = False  #54 (line in Coconut source)
            if TYPE_CHECKING:  #54 (line in Coconut source)
                _coconut_match_set_name_left = _coconut_sentinel  #54 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_sentinel  #54 (line in Coconut source)
                _coconut_match_set_name_corner = _coconut_sentinel  #54 (line in Coconut source)
                _coconut_match_set_name_above = _coconut_sentinel  #54 (line in Coconut source)
                left = _coconut_sentinel  #54 (line in Coconut source)
                y = _coconut_sentinel  #54 (line in Coconut source)
                corner = _coconut_sentinel  #54 (line in Coconut source)
                above = _coconut_sentinel  #54 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #54 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #54 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("left" not in _coconut_match_kwargs):  #54 (line in Coconut source)
                _coconut_match_set_name_left = _coconut_match_args[0]  #54 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[1]  #54 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list) or _coconut.isinstance(_coconut_match_temp_0, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_0) == 3):  #54 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_0[0]  #54 (line in Coconut source)
                    _coconut_match_set_name_corner = _coconut_match_temp_0[1]  #54 (line in Coconut source)
                    _coconut_match_set_name_above = _coconut_match_temp_0[2]  #54 (line in Coconut source)
                    if not _coconut_match_kwargs:  #54 (line in Coconut source)
                        _coconut_match_check_0 = True  #54 (line in Coconut source)
            if _coconut_match_check_0:  #54 (line in Coconut source)
                left = _coconut_match_set_name_left  #54 (line in Coconut source)
                y = _coconut_match_set_name_y  #54 (line in Coconut source)
                corner = _coconut_match_set_name_corner  #54 (line in Coconut source)
                above = _coconut_match_set_name_above  #54 (line in Coconut source)
            if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_0, _coconut.str_like_types)):  #54 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'(def (left, (y, corner, above)) => corner if x == y else 1 + min(left, above, corner)),\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #54 (line in Coconut source)
            if _coconut_match_check_0 is False:  #54 (line in Coconut source)
                raise _coconut_FunctionMatchError('(def (left, (y, corner, above)) => corner if x == y else 1 + min(left, above, corner)),', _coconut_match_args, _coconut_match_kwargs)  #54 (line in Coconut source)
            return corner if x == y else 1 + min(left, above, corner)  #55 (line in Coconut source)

    return (list)(  #58 (line in Coconut source)
        scan(  #54 (line in Coconut source)
        (((lambda left, _coconut_lambda_arg_1: ([(corner if x == y else 1 + min(left, above, corner)) for [y, corner, above] in ((_coconut_lambda_arg_1,) if _coconut.isinstance(_coconut_lambda_arg_1, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_0)),  #55 (line in Coconut source)
        zip(b, row, row[1:]),  #56 (line in Coconut source)
        row[0] + 1))  #57 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_levenshtein_row)  #53 (line in Coconut source)


@_coconut_tco  #61 (line in Coconut source)
def levenshtein(a: str, b: str) -> int:  #61 (line in Coconut source)
    """
    levenshtein :: Text -> Text -> Int
    """  #64 (line in Coconut source)
    return _coconut_tail_call_of(_last)(_levenshtein_rows(a, b))  #65 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(levenshtein)  #61 (line in Coconut source)


@_coconut_tco  #68 (line in Coconut source)
def levenshteinNorm(a: str, b: str) -> Fraction:  #68 (line in Coconut source)
    """
    levenshteinNorm :: Text -> Text -> Ratio Int
    """  #71 (line in Coconut source)
    return _coconut_tail_call_of(_norm)(levenshtein(a, b), max(len(a), len(b)))  #72 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(levenshteinNorm)  #68 (line in Coconut source)


@_coconut_tco  #75 (line in Coconut source)
def levenshteinWithin(limit: int, a: str, b: str) -> Maybe[int]:  #75 (line in Coconut source)
    """
    levenshteinWithin :: Int -> Text -> Text -> Maybe Int
    -- nothing if it's more than the limit, which is often found out early
    """  #79 (line in Coconut source)
    return _coconut_tail_call_of(_within)(limit, a, b, _levenshtein_rows(a, b))  #80 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(levenshteinWithin)  #75 (line in Coconut source)


def _indel_rows(a: str, b: str) -> _coconut.typing.Iterable[_Row]:  #83 (line in Coconut source)
    return scan(lambda row, x: _indel_row(row, x, b), a, _start(b))  #84 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_indel_rows)  #83 (line in Coconut source)


def _indel_row(row: _Row, x: str, b: str) -> _Row:  #87 (line in Coconut source)
    if TYPE_CHECKING:  #88 (line in Coconut source)
        _coconut_lambda_1 = (lambda left, _coconut_lambda_arg_1: ([(corner if x == y else 1 + min(left, above)) for [y, corner, above] in ((_coconut_lambda_arg_1,) if _coconut.isinstance(_coconut_lambda_arg_1, _coconut.abc.Iterable) else ())][0]))  #89 (line in Coconut source)
    else:  #88 (line in Coconut source)
        @_coconut_match_params('2 left, _coconut_match_arg_1')  #88 (line in Coconut source)
        def _coconut_lambda_1(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #88 (line in Coconut source)
            _coconut_match_check_1 = False  #88 (line in Coconut source)
            if TYPE_CHECKING:  #88 (line in Coconut source)
                _coconut_match_set_name_left = _coconut_sentinel  #88 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_sentinel  #88 (line in Coconut source)
                _coconut_match_set_name_corner = _coconut_sentinel  #88 (line in Coconut source)
                _coconut_match_set_name_above = _coconut_sentinel  #88 (line in Coconut source)
                left = _coconut_sentinel  #88 (line in Coconut source)
                y = _coconut_sentinel  #88 (line in Coconut source)
                corner = _coconut_sentinel  #88 (line in Coconut source)
                above = _coconut_sentinel  #88 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #88 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #88 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("left" not in _coconut_match_kwargs):  #88 (line in Coconut source)
                _coconut_match_set_name_left = _coconut_match_args[0]  #88 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[1]  #88 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list) or _coconut.isinstance(_coconut_match_temp_1, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_1) == 3):  #88 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_1[0]  #88 (line in Coconut source)
                    _coconut_match_set_name_corner = _coconut_match_temp_1[1]  #88 (line in Coconut source)
                    _coconut_match_set_name_above = _coconut_match_temp_1[2]  #88 (line in Coconut source)
                    if not _coconut_match_kwargs:  #88 (line in Coconut source)
                        _coconut_match_check_1 = True  #88 (line in Coconut source)
            if _coconut_match_check_1:  #88 (line in Coconut source)
                left = _coconut_match_set_name_left  #88 (line in Coconut source)
                y = _coconut_match_set_name_y  #88 (line in Coconut source)
                corner = _coconut_match_set_name_corner  #88 (line in Coconut source)
                above = _coconut_match_set_name_above  #88 (line in Coconut source)
            if _coconut_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_1, _coconut.str_like_types)):  #88 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'(def (left, (y, corner, above)) => corner if x == y else 1 + min(left, above)),\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #88 (line in Coconut source)
            if _coconut_match_check_1 is False:  #88 (line in Coconut source)
                raise _coconut_FunctionMatchError('(def (left, (y, corner, above)) => corner if x == y else 1 + min(left, above)),', _coconut_match_args, _coconut_match_kwargs)  #88 (line in Coconut source)
            return corner if x == y else 1 + min(left, above)  #89 (line in Coconut source)

    return (list)(  #92 (line in Coconut source)
        scan(  #88 (line in Coconut source)
        (((lambda left, _coconut_lambda_arg_1: ([(corner if x == y else 1 + min(left, above)) for [y, corner, above] in ((_coconut_lambda_arg_1,) if _coconut.isinstance(_coconut_lambda_arg_1, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_1)),  #89 (line in Coconut source)
        zip(b, row, row[1:]),  #90 (line in Coconut source)
        row[0] + 1))  #91 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_indel_row)  #87 (line in Coconut source)


@_coconut_tco  #95 (line in Coconut source)
def indel(a: str, b: str) -> int:  #95 (line in Coconut source)
    """
    indel :: Text -> Text -> Int
    """  #98 (line in Coconut source)
    return _coconut_tail_call_of(_last)(_indel_rows(a, b))  #99 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(indel)  #95 (line in Coconut source)


@_coconut_tco  #102 (line in Coconut source)
def indelNorm(a: str, b: str) -> Fraction:  #102 (line in Coconut source)
    """
    indelNorm :: Text -> Text -> Ratio Int
    """  #105 (line in Coconut source)
    return _coconut_tail_call_of(_norm)(indel(a, b), len(a) + len(b))  #106 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(indelNorm)  #102 (line in Coconut source)


@_coconut_tco  #109 (line in Coconut source)
def indelWithin(limit: int, a: str, b: str) -> Maybe[int]:  #109 (line in Coconut source)
    """
    indelWithin :: Int -> Text -> Text -> Maybe Int
    """  #112 (line in Coconut source)
    return _coconut_tail_call_of(_within)(limit, a, b, _indel_rows(a, b))  #113 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(indelWithin)  #109 (line in Coconut source)


def _damerau_rows(a: str, b: str) -> _coconut.typing.Iterable[_Row]:  #116 (line in Coconut source)
# with the row before each, for swapping the last two characters
    if TYPE_CHECKING:  #118 (line in Coconut source)
        _coconut_lambda_2 = (lambda _coconut_lambda_arg_0, _coconut_lambda_arg_1: ([((row, _damerau_row(before, row, last, x, b))) for [before, row] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ()) for [last, x] in ((_coconut_lambda_arg_1,) if _coconut.isinstance(_coconut_lambda_arg_1, _coconut.abc.Iterable) else ())][0]))  #119 (line in Coconut source)
    else:  #118 (line in Coconut source)
        @_coconut_match_params('2 _coconut_match_arg_0, _coconut_match_arg_1')  #118 (line in Coconut source)
        def _coconut_lambda_2(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #118 (line in Coconut source)
            _coconut_match_check_2 = False  #118 (line in Coconut source)
            if TYPE_CHECKING:  #118 (line in Coconut source)
                _coconut_match_set_name_before = _coconut_sentinel  #118 (line in Coconut source)
                _coconut_match_set_name_row = _coconut_sentinel  #118 (line in Coconut source)
                _coconut_match_set_name_last = _coconut_sentinel  #118 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #118 (line in Coconut source)
                before = _coconut_sentinel  #118 (line in Coconut source)
                row = _coconut_sentinel  #118 (line in Coconut source)
                last = _coconut_sentinel  #118 (line in Coconut source)
                x = _coconut_sentinel  #118 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #118 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #118 (line in Coconut source)
            if _coconut_match_args_len == 2:  #118 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0]  #118 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[1]  #118 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_2, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_2, _coconut.list) or _coconut.isinstance(_coconut_match_temp_2, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_2) == 2) and ((_coconut.isinstance(_coconut_match_temp_3, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_3, _coconut.list) or _coconut.isinstance(_coconut_match_temp_3, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_3) == 2):  #118 (line in Coconut source)
                    _coconut_match_set_name_before = _coconut_match_temp_2[0]  #118 (line in Coconut source)
                    _coconut_match_set_name_row = _coconut_match_temp_2[1]  #118 (line in Coconut source)
                    _coconut_match_set_name_last = _coconut_match_temp_3[0]  #118 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_3[1]  #118 (line in Coconut source)
                    if not _coconut_match_kwargs:  #118 (line in Coconut source)
                        _coconut_match_check_2 = True  #118 (line in Coconut source)
            if _coconut_match_check_2:  #118 (line in Coconut source)
                before = _coconut_match_set_name_before  #118 (line in Coconut source)
                row = _coconut_match_set_name_row  #118 (line in Coconut source)
                last = _coconut_match_set_name_last  #118 (line in Coconut source)
                x = _coconut_match_set_name_x  #118 (line in Coconut source)
            if _coconut_match_check_2 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_2, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_2, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_2, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_3, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_3, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_3, _coconut.str_like_types)):  #118 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'(def ((before, row), (last, x)) => (row, _damerau_row(before, row, last, x, b))), zip([None] :: a, a), ([], _start(b))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #118 (line in Coconut source)
            if _coconut_match_check_2 is False:  #118 (line in Coconut source)
                raise _coconut_FunctionMatchError('(def ((before, row), (last, x)) => (row, _damerau_row(before, row, last, x, b))), zip([None] :: a, a), ([], _start(b))', _coconut_match_args, _coconut_match_kwargs)  #118 (line in Coconut source)
            return (row, _damerau_row(before, row, last, x, b))  #119 (line in Coconut source)

    rows = scan(  #118 (line in Coconut source)
        (((lambda _coconut_lambda_arg_0, _coconut_lambda_arg_1: ([((row, _damerau_row(before, row, last, x, b))) for [before, row] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ()) for [last, x] in ((_coconut_lambda_arg_1,) if _coconut.isinstance(_coconut_lambda_arg_1, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_2)), zip(_coconut_flatten(_coconut_reiterable(_coconut_func() for _coconut_func in (lambda: [None,], _coconut_eager_thunk(lambda: a)))), a), ([], _start(b)))  #119 (line in Coconut source)
    return map(_coconut.operator.itemgetter((1)), rows)  #121 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_damerau_rows)  #116 (line in Coconut source)


def _damerau_row(before: _Row, row: _Row, last: _coconut.typing.Optional[str], x: str, b: str) -> _Row:  #124 (line in Coconut source)
    """The row for x, after last."""  #125 (line in Coconut source)
    if TYPE_CHECKING:  #126 (line in Coconut source)
        _coconut_lambda_3 = (lambda left, _coconut_lambda_arg_1: ([(min(  #127 (line in Coconut source)
                left + 1,  #128 (line in Coconut source)
                above + 1,  #129 (line in Coconut source)
                corner + (x != y),  #130 (line in Coconut source)
                swapped + 1 if x == last_y and last == y else left + 1)) for  #131 (line in Coconut source)
            [y, last_y, corner, above, swapped] in ((_coconut_lambda_arg_1,) if _coconut.isinstance(_coconut_lambda_arg_1, _coconut.abc.Iterable) else ())][0]))  #127 (line in Coconut source)
    else:  #126 (line in Coconut source)
        @_coconut_match_params('2 left, _coconut_match_arg_1')  #126 (line in Coconut source)
        def _coconut_lambda_3(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #126 (line in Coconut source)
            _coconut_match_check_3 = False  #126 (line in Coconut source)
            if TYPE_CHECKING:  #126 (line in Coconut source)
                _coconut_match_set_name_left = _coconut_sentinel  #126 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_sentinel  #126 (line in Coconut source)
                _coconut_match_set_name_last_y = _coconut_sentinel  #126 (line in Coconut source)
                _coconut_match_set_name_corner = _coconut_sentinel  #126 (line in Coconut source)
                _coconut_match_set_name_above = _coconut_sentinel  #126 (line in Coconut source)
                _coconut_match_set_name_swapped = _coconut_sentinel  #126 (line in Coconut source)
                left = _coconut_sentinel  #126 (line in Coconut source)
                y = _coconut_sentinel  #126 (line in Coconut source)
                last_y = _coconut_sentinel  #126 (line in Coconut source)
                corner = _coconut_sentinel  #126 (line in Coconut source)
                above = _coconut_sentinel  #126 (line in Coconut source)
                swapped = _coconut_sentinel  #126 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #126 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #126 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("left" not in _coconut_match_kwargs):  #126 (line in Coconut source)
                _coconut_match_set_name_left = _coconut_match_args[0]  #126 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[1]  #126 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_4, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_4, _coconut.list) or _coconut.isinstance(_coconut_match_temp_4, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_4) == 5):  #126 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_4[0]  #126 (line in Coconut source)
                    _coconut_match_set_name_last_y = _coconut_match_temp_4[1]  #126 (line in Coconut source)
                    _coconut_match_set_name_corner = _coconut_match_temp_4[2]  #126 (line in Coconut source)
                    _coconut_match_set_name_above = _coconut_match_temp_4[3]  #126 (line in Coconut source)
                    _coconut_match_set_name_swapped = _coconut_match_temp_4[4]  #126 (line in Coconut source)
                    if not _coconut_match_kwargs:  #126 (line in Coconut source)
                        _coconut_match_check_3 = True  #126 (line in Coconut source)
            if _coconut_match_check_3:  #126 (line in Coconut source)
                left = _coconut_match_set_name_left  #126 (line in Coconut source)
                y = _coconut_match_set_name_y  #126 (line in Coconut source)
                last_y = _coconut_match_set_name_last_y  #126 (line in Coconut source)
                corner = _coconut_match_set_name_corner  #126 (line in Coconut source)
                above = _coconut_match_set_name_above  #126 (line in Coconut source)
                swapped = _coconut_match_set_name_swapped  #126 (line in Coconut source)
            if _coconut_match_check_3 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_4, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_4, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_4, _coconut.str_like_types)):  #126 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'(def (left, (y, last_y, corner, above, swapped)) => min(\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #126 (line in Coconut source)
            if _coconut_match_check_3 is False:  #126 (line in Coconut source)
                raise _coconut_FunctionMatchError('(def (left, (y, last_y, corner, above, swapped)) => min(', _coconut_match_args, _coconut_match_kwargs)  #126 (line in Coconut source)
            return min(  #127 (line in Coconut source)
                    left + 1,  #128 (line in Coconut source)
                    above + 1,  #129 (line in Coconut source)
                    corner + (x != y),  #130 (line in Coconut source)
                    swapped + 1 if x == last_y and last == y else left + 1)  #131 (line in Coconut source)

    return (list)(  #135 (line in Coconut source)
        scan(  #126 (line in Coconut source)
        (((lambda left, _coconut_lambda_arg_1: ([(min(  #127 (line in Coconut source)
            left + 1,  #128 (line in Coconut source)
            above + 1,  #129 (line in Coconut source)
            corner + (x != y),  #130 (line in Coconut source)
            swapped + 1 if x == last_y and last == y else left + 1)) for  #131 (line in Coconut source)
        [y, last_y, corner, above, swapped] in ((_coconut_lambda_arg_1,) if _coconut.isinstance(_coconut_lambda_arg_1, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_3)),  #127 (line in Coconut source)
        zip(b, _coconut_flatten(_coconut_reiterable(_coconut_func() for _coconut_func in (lambda: [None,], _coconut_eager_thunk(lambda: b)))), row, row[1:], (_coconut_flatten(_coconut_reiterable(_coconut_func() for _coconut_func in (lambda: [0,], _coconut_eager_thunk(lambda: before))))) if before else cycle([0,])),  #133 (line in Coconut source)
        row[0] + 1))  #134 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_damerau_row)  #124 (line in Coconut source)


@_coconut_tco  #138 (line in Coconut source)
def damerauLevenshtein(a: str, b: str) -> int:  #138 (line in Coconut source)
    """
    damerauLevenshtein :: Text -> Text -> Int
    """  #141 (line in Coconut source)
    return _coconut_tail_call_of(_last)(_damerau_rows(a, b))  #142 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(damerauLevenshtein)  #138 (line in Coconut source)


@_coconut_tco  #145 (line in Coconut source)
def damerauLevenshteinNorm(a: str, b: str) -> Fraction:  #145 (line in Coconut source)
    """
    damerauLevenshteinNorm :: Text -> Text -> Ratio Int
    """  #148 (line in Coconut source)
    return _coconut_tail_call_of(_norm)(damerauLevenshtein(a, b), max(len(a), len(b)))  #149 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(damerauLevenshteinNorm)  #145 (line in Coconut source)


@_coconut_tco  #152 (line in Coconut source)
def damerauLevenshteinWithin(limit: int, a: str, b: str) -> Maybe[int]:  #152 (line in Coconut source)
    """
    damerauLevenshteinWithin :: Int -> Text -> Text -> Maybe Int
    """  #155 (line in Coconut source)
    return _coconut_tail_call_of(_within)(limit, a, b, _damerau_rows(a, b))  #156 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(damerauLevenshteinWithin)  #152 (line in Coconut source)


class _Read(_coconut.typing.NamedTuple("_Read", [("rows", 'T.List[_Row]'), ("seen", 'T.Dict[str, int]')])):  #159 (line in Coconut source)
    """All of the rows so far, and which one was for the last of each character."""  #160 (line in Coconut source)


    __slots__ = ()  #159 (line in Coconut source)
    _coconut_is_data = True  #159 (line in Coconut source)
    __match_args__ = ('rows', 'seen')  #159 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #159 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #159 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #159 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #159 (line in Coconut source)
    def __eq__(self, other):  #159 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #159 (line in Coconut source)
    def __hash__(self):  #159 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #159 (line in Coconut source)
    if not TYPE_CHECKING:  #159 (line in Coconut source)
        rows: T.List[_Row]  #159 (line in Coconut source)
        seen: T.Dict[str, int]  #159 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #159 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #159 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #159 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #159 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #159 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (rows, seen,) = _coconut.data_field_getters(2)  #159 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #159 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('rows', 'seen'))  #159 (line in Coconut source)

def _unrestricted_rows(a: str, b: str) -> _coconut.typing.Iterable[_Row]:  #163 (line in Coconut source)
    return (map)(((lambda _coconut_obj: _coconut_obj.rows[-1]) if TYPE_CHECKING else _coconut_attritemgetter('rows', (False, (-1)))), scan(lambda so_far, x: _unrestricted_row(so_far, x, b), a, _Read([_start(b),], {})))  #164 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_unrestricted_rows)  #163 (line in Coconut source)


def _unrestricted_row(so_far: _Read, x: str, b: str) -> _Read:  #167 (line in Coconut source)
    i = len(so_far.rows)  #168 (line in Coconut source)
    row = so_far.rows[-1]  #169 (line in Coconut source)
# where x was last in b, before each place
    if TYPE_CHECKING:  #171 (line in Coconut source)
        _coconut_lambda_4 = (lambda l, _coconut_lambda_arg_1: ([(j if x == y else l) for [j, y] in ((_coconut_lambda_arg_1,) if _coconut.isinstance(_coconut_lambda_arg_1, _coconut.abc.Iterable) else ())][0]))  #171 (line in Coconut source)
    else:  #171 (line in Coconut source)
        @_coconut_match_params('2 l, _coconut_match_arg_1')  #171 (line in Coconut source)
        def _coconut_lambda_4(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #171 (line in Coconut source)
            _coconut_match_check_4 = False  #171 (line in Coconut source)
            if TYPE_CHECKING:  #171 (line in Coconut source)
                _coconut_match_set_name_l = _coconut_sentinel  #171 (line in Coconut source)
                _coconut_match_set_name_j = _coconut_sentinel  #171 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_sentinel  #171 (line in Coconut source)
                l = _coconut_sentinel  #171 (line in Coconut source)
                j = _coconut_sentinel  #171 (line in Coconut source)
                y = _coconut_sentinel  #171 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #171 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #171 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("l" not in _coconut_match_kwargs):  #171 (line in Coconut source)
                _coconut_match_set_name_l = _coconut_match_args[0]  #171 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[1]  #171 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_5, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_5, _coconut.list) or _coconut.isinstance(_coconut_match_temp_5, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_5) == 2):  #171 (line in Coconut source)
                    _coconut_match_set_name_j = _coconut_match_temp_5[0]  #171 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_5[1]  #171 (line in Coconut source)
                    if not _coconut_match_kwargs:  #171 (line in Coconut source)
                        _coconut_match_check_4 = True  #171 (line in Coconut source)
            if _coconut_match_check_4:  #171 (line in Coconut source)
                l = _coconut_match_set_name_l  #171 (line in Coconut source)
                j = _coconut_match_set_name_j  #171 (line in Coconut source)
                y = _coconut_match_set_name_y  #171 (line in Coconut source)
            if _coconut_match_check_4 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_5, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_5, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_5, _coconut.str_like_types)):  #171 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'last_places = scan((def (l, (j, y)) => j if x == y else l), enumerate(b, 1), 0)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #171 (line in Coconut source)
            if _coconut_match_check_4 is False:  #171 (line in Coconut source)
                raise _coconut_FunctionMatchError('last_places = scan((def (l, (j, y)) => j if x == y else l), enumerate(b, 1), 0)', _coconut_match_args, _coconut_match_kwargs)  #171 (line in Coconut source)
            return j if x == y else l  #171 (line in Coconut source)

    last_places = scan((((lambda l, _coconut_lambda_arg_1: ([(j if x == y else l) for [j, y] in ((_coconut_lambda_arg_1,) if _coconut.isinstance(_coconut_lambda_arg_1, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_4)), enumerate(b, 1), 0)  #171 (line in Coconut source)

    def swapped(j: int, k: int, l: int) -> _coconut.typing.Iterable[int]:  #173 (line in Coconut source)
        """The distance if the kth of a and the lth of b swap with these ones, and everything between them is edited."""  #174 (line in Coconut source)
        return [so_far.rows[k - 1][l - 1] + (i - k - 1) + 1 + (j - l - 1),] if k and l else []  #175 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(swapped, None, lambda: {"int": lambda: int, "_coconut": lambda: _coconut})  #173 (line in Coconut source)


    if TYPE_CHECKING:  #177 (line in Coconut source)
        _coconut_lambda_5 = (lambda left, _coconut_lambda_arg_1: ([(min(  #178 (line in Coconut source)
                left + 1, above + 1, corner + (x != y), *swapped(j, so_far.seen.get(y, 0), l))) for  #179 (line in Coconut source)
            [j, y, corner, above, l] in ((_coconut_lambda_arg_1,) if _coconut.isinstance(_coconut_lambda_arg_1, _coconut.abc.Iterable) else ())][0]))  #178 (line in Coconut source)
    else:  #177 (line in Coconut source)
        @_coconut_match_params('2 left, _coconut_match_arg_1')  #177 (line in Coconut source)
        def _coconut_lambda_5(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #177 (line in Coconut source)
            _coconut_match_check_5 = False  #177 (line in Coconut source)
            if TYPE_CHECKING:  #177 (line in Coconut source)
                _coconut_match_set_name_left = _coconut_sentinel  #177 (line in Coconut source)
                _coconut_match_set_name_j = _coconut_sentinel  #177 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_sentinel  #177 (line in Coconut source)
                _coconut_match_set_name_corner = _coconut_sentinel  #177 (line in Coconut source)
                _coconut_match_set_name_above = _coconut_sentinel  #177 (line in Coconut source)
                _coconut_match_set_name_l = _coconut_sentinel  #177 (line in Coconut source)
                left = _coconut_sentinel  #177 (line in Coconut source)
                j = _coconut_sentinel  #177 (line in Coconut source)
                y = _coconut_sentinel  #177 (line in Coconut source)
                corner = _coconut_sentinel  #177 (line in Coconut source)
                above = _coconut_sentinel  #177 (line in Coconut source)
                l = _coconut_sentinel  #177 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #177 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #177 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("left" not in _coconut_match_kwargs):  #177 (line in Coconut source)
                _coconut_match_set_name_left = _coconut_match_args[0]  #177 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[1]  #177 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_6, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_6, _coconut.list) or _coconut.isinstance(_coconut_match_temp_6, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_6) == 5):  #177 (line in Coconut source)
                    _coconut_match_set_name_j = _coconut_match_temp_6[0]  #177 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_6[1]  #177 (line in Coconut source)
                    _coconut_match_set_name_corner = _coconut_match_temp_6[2]  #177 (line in Coconut source)
                    _coconut_match_set_name_above = _coconut_match_temp_6[3]  #177 (line in Coconut source)
                    _coconut_match_set_name_l = _coconut_match_temp_6[4]  #177 (line in Coconut source)
                    if not _coconut_match_kwargs:  #177 (line in Coconut source)
                        _coconut_match_check_5 = True  #177 (line in Coconut source)
            if _coconut_match_check_5:  #177 (line in Coconut source)
                left = _coconut_match_set_name_left  #177 (line in Coconut source)
                j = _coconut_match_set_name_j  #177 (line in Coconut source)
                y = _coconut_match_set_name_y  #177 (line in Coconut source)
                corner = _coconut_match_set_name_corner  #177 (line in Coconut source)
                above = _coconut_match_set_name_above  #177 (line in Coconut source)
                l = _coconut_match_set_name_l  #177 (line in Coconut source)
            if _coconut_match_check_5 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_6, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_6, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_6, _coconut.str_like_types)):  #177 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'(def (left, (j, y, corner, above, l)) => min(\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #177 (line in Coconut source)
            if _coconut_match_check_5 is False:  #177 (line in Coconut source)
                raise _coconut_FunctionMatchError('(def (left, (j, y, corner, above, l)) => min(', _coconut_match_args, _coconut_match_kwargs)  #177 (line in Coconut source)
            return min(  #178 (line in Coconut source)
                    left + 1, above + 1, corner + (x != y), *swapped(j, so_far.seen.get(y, 0), l))  #179 (line in Coconut source)

    new = scan(  #177 (line in Coconut source)
        (((lambda left, _coconut_lambda_arg_1: ([(min(  #178 (line in Coconut source)
            left + 1, above + 1, corner + (x != y), *swapped(j, so_far.seen.get(y, 0), l))) for  #179 (line in Coconut source)
        [j, y, corner, above, l] in ((_coconut_lambda_arg_1,) if _coconut.isinstance(_coconut_lambda_arg_1, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_5)),  #178 (line in Coconut source)
        zip(count(1), b, row, row[1:], last_places),  #181 (line in Coconut source)
        i)  #182 (line in Coconut source)
    return _Read([*so_far.rows, list(new)], {**so_far.seen, x: i})  #184 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_unrestricted_row)  #167 (line in Coconut source)


@_coconut_tco  #187 (line in Coconut source)
def unrestrictedDamerauLevenshtein(a: str, b: str) -> int:  #187 (line in Coconut source)
    """
    unrestrictedDamerauLevenshtein :: Text -> Text -> Int
    """  #190 (line in Coconut source)
    return _coconut_tail_call_of(_last)(_unrestricted_rows(a, b))  #191 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unrestrictedDamerauLevenshtein)  #187 (line in Coconut source)


@_coconut_tco  #194 (line in Coconut source)
def unrestrictedDamerauLevenshteinNorm(a: str, b: str) -> Fraction:  #194 (line in Coconut source)
    """
    unrestrictedDamerauLevenshteinNorm :: Text -> Text -> Ratio Int
    """  #197 (line in Coconut source)
    return _coconut_tail_call_of(_norm)(unrestrictedDamerauLevenshtein(a, b), max(len(a), len(b)))  #198 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unrestrictedDamerauLevenshteinNorm)  #194 (line in Coconut source)


@_coconut_tco  #201 (line in Coconut source)
def unrestrictedDamerauLevenshteinWithin(limit: int, a: str, b: str) -> Maybe[int]:  #201 (line in Coconut source)
    """
    unrestrictedDamerauLevenshteinWithin :: Int -> Text -> Text -> Maybe Int
    """  #204 (line in Coconut source)
    return _coconut_tail_call_of(_within)(limit, a, b, _unrestricted_rows(a, b))  #205 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unrestrictedDamerauLevenshteinWithin)  #201 (line in Coconut source)


@_coconut_tco  #208 (line in Coconut source)
def hamming(a: str, b: str) -> Maybe[int]:  #208 (line in Coconut source)
    """
    hamming :: Text -> Text -> Maybe Int
    -- nothing, unless they're as long as each other
    """  #212 (line in Coconut source)
    if len(a) == len(b):  #213 (line in Coconut source)
        return _coconut_tail_call_of(Just)(sum((x != y for x, y in zip(a, b))))  #213 (line in Coconut source)
    return nothing  #213 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hamming)  #208 (line in Coconut source)


def _norm(distance: int, longest: int) -> Fraction:  #216 (line in Coconut source)
    return 1 - _ratio(distance, longest, 0)  #216 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_norm)  #216 (line in Coconut source)


@_coconut_tco  #219 (line in Coconut source)
def _ratio(n: int, d: int, default: int=1) -> Fraction:  #219 (line in Coconut source)
    if d:  #219 (line in Coconut source)
        return _coconut_tail_call_of(Fraction)(n, d)  #219 (line in Coconut source)
    return _coconut_tail_call_of(Fraction)(default)  #219 (line in Coconut source)


# Similarities of the multisets of the characters in both, or of their q-grams: every q characters in a row, once there are
#  q - 1 markers before the first and after the last, so that each character is in q of them.


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_ratio)  #219 (line in Coconut source)


def _grams(q: int, a: str) -> multiset[T.Any]:  #226 (line in Coconut source)
    return multiset(windowsof(max(1, q), _coconut_flatten(_coconut_reiterable(_coconut_func() for _coconut_func in (lambda: [None,] * (q - 1), _coconut_eager_thunk(lambda: a), lambda: [None,] * (q - 1))))) if a else ())  #227 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_grams)  #226 (line in Coconut source)


@_coconut_tco  #230 (line in Coconut source)
def _overlap(xs: multiset[T.Any], ys: multiset[T.Any]) -> Fraction:  #230 (line in Coconut source)
    return _coconut_tail_call_of(_ratio)((xs & ys).total(), min(xs.total(), ys.total()))  #231 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_overlap)  #230 (line in Coconut source)


@_coconut_tco  #234 (line in Coconut source)
def _jaccard(xs: multiset[T.Any], ys: multiset[T.Any]) -> Fraction:  #234 (line in Coconut source)
    return _coconut_tail_call_of(_ratio)((xs & ys).total(), (xs | ys).total())  #235 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_jaccard)  #234 (line in Coconut source)


@_coconut_tco  #238 (line in Coconut source)
def _dice(xs: multiset[T.Any], ys: multiset[T.Any]) -> Fraction:  #238 (line in Coconut source)
    return _coconut_tail_call_of(_ratio)(2 * (xs & ys).total(), xs.total() + ys.total())  #239 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_dice)  #238 (line in Coconut source)


@_coconut_tco  #242 (line in Coconut source)
def overlap(a: str, b: str) -> Fraction:  #242 (line in Coconut source)
    """
    overlap :: Text -> Text -> Ratio Int
    -- how many characters are in both, out of how many the shorter one has
    """  #246 (line in Coconut source)
    return _coconut_tail_call_of(_overlap)(multiset(a), multiset(b))  #247 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(overlap)  #242 (line in Coconut source)


@_coconut_tco  #250 (line in Coconut source)
def jaccard(a: str, b: str) -> Fraction:  #250 (line in Coconut source)
    """
    jaccard :: Text -> Text -> Ratio Int
    -- how many characters are in both, out of how many are in either
    """  #254 (line in Coconut source)
    return _coconut_tail_call_of(_jaccard)(multiset(a), multiset(b))  #255 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(jaccard)  #250 (line in Coconut source)


@_coconut_tco  #258 (line in Coconut source)
def sorensenDice(a: str, b: str) -> Fraction:  #258 (line in Coconut source)
    """
    sorensenDice :: Text -> Text -> Ratio Int
    -- twice how many characters are in both, out of the sum of their lengths
    """  #262 (line in Coconut source)
    return _coconut_tail_call_of(_dice)(multiset(a), multiset(b))  #263 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sorensenDice)  #258 (line in Coconut source)


@_coconut_tco  #266 (line in Coconut source)
def overlapGrams(q: int, a: str, b: str) -> Fraction:  #266 (line in Coconut source)
    """
    overlapGrams :: Int -> Text -> Text -> Ratio Int
    -- overlap, of every q characters in a row, which their order matters to
    """  #270 (line in Coconut source)
    return _coconut_tail_call_of(_overlap)(_grams(q, a), _grams(q, b))  #271 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(overlapGrams)  #266 (line in Coconut source)


@_coconut_tco  #274 (line in Coconut source)
def jaccardGrams(q: int, a: str, b: str) -> Fraction:  #274 (line in Coconut source)
    """
    jaccardGrams :: Int -> Text -> Text -> Ratio Int
    """  #277 (line in Coconut source)
    return _coconut_tail_call_of(_jaccard)(_grams(q, a), _grams(q, b))  #278 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(jaccardGrams)  #274 (line in Coconut source)


@_coconut_tco  #281 (line in Coconut source)
def sorensenDiceGrams(q: int, a: str, b: str) -> Fraction:  #281 (line in Coconut source)
    """
    sorensenDiceGrams :: Int -> Text -> Text -> Ratio Int
    """  #284 (line in Coconut source)
    return _coconut_tail_call_of(_dice)(_grams(q, a), _grams(q, b))  #285 (line in Coconut source)


# Similarities for short texts, such as names:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sorensenDiceGrams)  #281 (line in Coconut source)


@_coconut_tco  #291 (line in Coconut source)
def jaro(a: str, b: str) -> Fraction:  #291 (line in Coconut source)
    """
    jaro :: Text -> Text -> Ratio Int
    -- by how many characters are in both, in about the same place, and in
    --  the same order. jaro(a, b) can differ from jaro(b, a).
    """  #296 (line in Coconut source)
    if not a or not b:  #297 (line in Coconut source)
        return _coconut_tail_call_of(Fraction)(a == b)  #298 (line in Coconut source)
    reach = max(0, max(len(a), len(b)) // 2 - 1)  #299 (line in Coconut source)

    @_coconut_match_params('2 places, _coconut_match_arg_1')  #301 (line in Coconut source)
    def match_one(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  # pyright: ignore[reportRedeclaration]  #301 (line in Coconut source)
        """With the first place in b that's near enough for x, the ith of a, if one is left."""  #302 (line in Coconut source)
        _coconut_match_check_6 = False  #301 (line in Coconut source)
        if TYPE_CHECKING:  #301 (line in Coconut source)
            _coconut_match_set_name_places = _coconut_sentinel  #301 (line in Coconut source)
            _coconut_match_set_name_i = _coconut_sentinel  #301 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #301 (line in Coconut source)
            places = _coconut_sentinel  #301 (line in Coconut source)
            i = _coconut_sentinel  #301 (line in Coconut source)
            x = _coconut_sentinel  #301 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #301 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #301 (line in Coconut source)
        if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("places" not in _coconut_match_kwargs):  #301 (line in Coconut source)
            _coconut_match_set_name_places = _coconut_match_args[0]  #301 (line in Coconut source)
            _coconut_match_temp_7 = _coconut_match_args[1]  #301 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_match_temp_7, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_7, _coconut.list) or _coconut.isinstance(_coconut_match_temp_7, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_7) == 2):  #301 (line in Coconut source)
                _coconut_match_set_name_i = _coconut_match_temp_7[0]  #301 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_7[1]  #301 (line in Coconut source)
                if not _coconut_match_kwargs:  #301 (line in Coconut source)
                    _coconut_match_check_6 = True  #301 (line in Coconut source)
        if _coconut_match_check_6:  #301 (line in Coconut source)
            places = _coconut_match_set_name_places  #301 (line in Coconut source)
            i = _coconut_match_set_name_i  #301 (line in Coconut source)
            x = _coconut_match_set_name_x  #301 (line in Coconut source)
        if _coconut_match_check_6 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_7, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_7, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_7, _coconut.str_like_types)):  #301 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def match_one(places, (i, x)) =\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #301 (line in Coconut source)
        if _coconut_match_check_6 is False:  #301 (line in Coconut source)
            raise _coconut_FunctionMatchError('def match_one(places, (i, x)) =', _coconut_match_args, _coconut_match_kwargs)  #301 (line in Coconut source)


        return [  #303 (line in Coconut source)
            *places,  #304 (line in Coconut source)
            next(  #305 (line in Coconut source)
                (j for j in range(max(0, i - reach), min(len(b), i + reach + 1)) if b[j] == x and j not in places),  #306 (line in Coconut source)
                None)]  #307 (line in Coconut source)

    if TYPE_CHECKING:  #301 (line in Coconut source)
        @_coconut_match_signature(match_one)  # type: ignore  #301 (line in Coconut source)
        def match_one(places: _coconut.typing.Any, _coconut_match_arg_1: _coconut.typing.Any, /): ...  #301 (line in Coconut source)


    places = reduce(match_one, enumerate(a), [])  #311 (line in Coconut source)
    matched = [x for x, j in zip(a, places) if j is not None]  #312 (line in Coconut source)
    m = len(matched)  #313 (line in Coconut source)
    out_of_order = sum((x != b[j] for x, j in zip(matched, sorted((j for j in places if j is not None)))))  #314 (line in Coconut source)
    if m == 0:  #315 (line in Coconut source)
        return _coconut_tail_call_of(Fraction)(0)  #315 (line in Coconut source)
    return (_ratio(m, len(a)) + _ratio(m, len(b)) + _ratio(m - out_of_order // 2, m)) / 3  #315 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(jaro)  #291 (line in Coconut source)


def jaroWinkler(a: str, b: str) -> Fraction:  #318 (line in Coconut source)
    """
    jaroWinkler :: Text -> Text -> Ratio Int
    -- jaro, but higher the more of their first four characters are the same
    """  #322 (line in Coconut source)
    similarity = jaro(a, b)  #323 (line in Coconut source)
    if TYPE_CHECKING:  #324 (line in Coconut source)
        _coconut_lambda_6 = (lambda _coconut_lambda_arg_0: ([(x == y) for [x, y] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #324 (line in Coconut source)
    else:  #324 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #324 (line in Coconut source)
        def _coconut_lambda_6(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #324 (line in Coconut source)
            _coconut_match_check_7 = False  #324 (line in Coconut source)
            if TYPE_CHECKING:  #324 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #324 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_sentinel  #324 (line in Coconut source)
                x = _coconut_sentinel  #324 (line in Coconut source)
                y = _coconut_sentinel  #324 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #324 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #324 (line in Coconut source)
            if _coconut_match_args_len == 1:  #324 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[0]  #324 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_8, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_8, _coconut.list) or _coconut.isinstance(_coconut_match_temp_8, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_8) == 2):  #324 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_8[0]  #324 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_8[1]  #324 (line in Coconut source)
                    if not _coconut_match_kwargs:  #324 (line in Coconut source)
                        _coconut_match_check_7 = True  #324 (line in Coconut source)
            if _coconut_match_check_7:  #324 (line in Coconut source)
                x = _coconut_match_set_name_x  #324 (line in Coconut source)
                y = _coconut_match_set_name_y  #324 (line in Coconut source)
            if _coconut_match_check_7 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_8, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_8, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_8, _coconut.str_like_types)):  #324 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'in_common = takewhile((def ((x, y)) => x == y), zip(a[:4], b[:4])) |> list |> len\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #324 (line in Coconut source)
            if _coconut_match_check_7 is False:  #324 (line in Coconut source)
                raise _coconut_FunctionMatchError('in_common = takewhile((def ((x, y)) => x == y), zip(a[:4], b[:4])) |> list |> len', _coconut_match_args, _coconut_match_kwargs)  #324 (line in Coconut source)
            return x == y  #324 (line in Coconut source)

    in_common = (len)((list)(takewhile((((lambda _coconut_lambda_arg_0: ([(x == y) for [x, y] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_6)), zip(a[:4], b[:4]))))  #324 (line in Coconut source)
    return similarity + Fraction(1, 10) * in_common * (1 - similarity)  #325 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(jaroWinkler)  #318 (line in Coconut source)


__all__ = [  #328 (line in Coconut source)
    "levenshtein",  #329 (line in Coconut source)
    "levenshteinNorm",  #330 (line in Coconut source)
    "damerauLevenshtein",  #331 (line in Coconut source)
    "damerauLevenshteinNorm",  #332 (line in Coconut source)
    "unrestrictedDamerauLevenshtein",  #333 (line in Coconut source)
    "unrestrictedDamerauLevenshteinNorm",  #334 (line in Coconut source)
    "indel",  #335 (line in Coconut source)
    "indelNorm",  #336 (line in Coconut source)
    "levenshteinWithin",  #337 (line in Coconut source)
    "damerauLevenshteinWithin",  #338 (line in Coconut source)
    "unrestrictedDamerauLevenshteinWithin",  #339 (line in Coconut source)
    "indelWithin",  #340 (line in Coconut source)
    "overlap",  #341 (line in Coconut source)
    "jaccard",  #342 (line in Coconut source)
    "sorensenDice",  #343 (line in Coconut source)
    "overlapGrams",  #344 (line in Coconut source)
    "jaccardGrams",  #345 (line in Coconut source)
    "sorensenDiceGrams",  #346 (line in Coconut source)
    "hamming",  #347 (line in Coconut source)
    "jaro",  #348 (line in Coconut source)
    "jaroWinkler"]  #349 (line in Coconut source)
