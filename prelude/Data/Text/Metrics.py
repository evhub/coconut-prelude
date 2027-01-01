#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x92a1db47

# Compiled with Coconut version 3.4.0-post_dev141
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
    _coconut_header_info = ('3.4.0-post_dev141', '39', True)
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



if TYPE_CHECKING:  #21 (line in Coconut source)
    import typing as T  #21 (line in Coconut source)
else:  #21 (line in Coconut source)
    try:  #21 (line in Coconut source)
        T = _coconut.typing  #21 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #21 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #21 (line in Coconut source)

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
    if len(kept) == len(a) + 1 and kept[-1][-1] <= limit:  #48 (line in Coconut source)
        return _coconut_tail_call_of(Just)(kept[-1][-1])  #47 (line in Coconut source)
    return nothing  #49 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_within)  #41 (line in Coconut source)


def _levenshtein_rows(a: str, b: str) -> _coconut.typing.Iterable[_Row]:  #53 (line in Coconut source)
    return scan(lambda row, x: _levenshtein_row(row, x, b), a, _start(b))  #54 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_levenshtein_rows)  #53 (line in Coconut source)


def _levenshtein_row(row: _Row, x: str, b: str) -> _Row:  #57 (line in Coconut source)
    if TYPE_CHECKING:  #58 (line in Coconut source)
        _coconut_lambda_0 = (lambda left, _coconut_lambda_arg_1: ([(corner if x == y else 1 + min(  #60 (line in Coconut source)
                    left, above, corner)) for  #61 (line in Coconut source)
                [y, corner, above] in ((_coconut_lambda_arg_1,) if _coconut.isinstance(_coconut_lambda_arg_1, _coconut.abc.Iterable) else ())][0]))  #60 (line in Coconut source)
    else:  #58 (line in Coconut source)
        @_coconut_match_params('2 left, _coconut_match_arg_1')  #58 (line in Coconut source)
        def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #58 (line in Coconut source)
            if TYPE_CHECKING:  #58 (line in Coconut source)
                _coconut_match_set_name_left = _coconut.unmatched  #58 (line in Coconut source)
                _coconut_match_set_name_y = _coconut.unmatched  #58 (line in Coconut source)
                _coconut_match_set_name_corner = _coconut.unmatched  #58 (line in Coconut source)
                _coconut_match_set_name_above = _coconut.unmatched  #58 (line in Coconut source)
                left = _coconut.unmatched  #60 (line in Coconut source)
                y = _coconut.unmatched  #60 (line in Coconut source)
                corner = _coconut.unmatched  #60 (line in Coconut source)
                above = _coconut.unmatched  #60 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #58 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #58 (line in Coconut source)
            if not (_coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("left" not in _coconut_match_kwargs)):  #58 (line in Coconut source)
                raise _coconut_FunctionMatchError('def (left, (y, corner, above))', _coconut_match_args, _coconut_match_kwargs)  #58 (line in Coconut source)
            _coconut_match_set_name_left = _coconut_match_args[0]  #58 (line in Coconut source)
            _coconut_match_temp_0 = _coconut_match_args[1]  #58 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list) or _coconut.isinstance(_coconut_match_temp_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_0) == 3)):  #58 (line in Coconut source)
                raise _coconut_FunctionMatchError('def (left, (y, corner, above))', _coconut_match_args, _coconut_match_kwargs)  #58 (line in Coconut source)
            _coconut_match_set_name_y = _coconut_match_temp_0[0]  #58 (line in Coconut source)
            _coconut_match_set_name_corner = _coconut_match_temp_0[1]  #58 (line in Coconut source)
            _coconut_match_set_name_above = _coconut_match_temp_0[2]  #58 (line in Coconut source)
            if _coconut_match_kwargs:  #58 (line in Coconut source)
                raise _coconut_FunctionMatchError('def (left, (y, corner, above))', _coconut_match_args, _coconut_match_kwargs)  #58 (line in Coconut source)
            left = _coconut_match_set_name_left  #58 (line in Coconut source)
            y = _coconut_match_set_name_y  #58 (line in Coconut source)
            corner = _coconut_match_set_name_corner  #58 (line in Coconut source)
            above = _coconut_match_set_name_above  #58 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_0, _coconut.str_like_types)):  #58 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def (left, (y, corner, above))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #58 (line in Coconut source)
            return corner if x == y else 1 + min(  #60 (line in Coconut source)
                        left, above, corner)  #61 (line in Coconut source)

    return (list)(  #66 (line in Coconut source)
        scan((  #58 (line in Coconut source)
            ((lambda left, _coconut_lambda_arg_1: ([(corner if x == y else 1 + min(  #60 (line in Coconut source)
                left, above, corner)) for  #61 (line in Coconut source)
            [y, corner, above] in ((_coconut_lambda_arg_1,) if _coconut.isinstance(_coconut_lambda_arg_1, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_0)),  #60 (line in Coconut source)
        zip(b, row, row[1:]),  #64 (line in Coconut source)
        row[0] + 1))  #65 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_levenshtein_row)  #57 (line in Coconut source)


@_coconut_tco  #69 (line in Coconut source)
def levenshtein(a: str, b: str) -> int:  #69 (line in Coconut source)
    """
    levenshtein :: Text -> Text -> Int
    """  #72 (line in Coconut source)
    return _coconut_tail_call_of(_last)(_levenshtein_rows(a, b))  #73 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(levenshtein)  #69 (line in Coconut source)


@_coconut_tco  #76 (line in Coconut source)
def levenshteinNorm(a: str, b: str) -> Fraction:  #76 (line in Coconut source)
    """
    levenshteinNorm :: Text -> Text -> Ratio Int
    """  #79 (line in Coconut source)
    return _coconut_tail_call_of(_norm)(levenshtein(a, b), max(len(a), len(b)))  #80 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(levenshteinNorm)  #76 (line in Coconut source)


@_coconut_tco  #83 (line in Coconut source)
def levenshteinWithin(limit: int, a: str, b: str) -> Maybe[int]:  #83 (line in Coconut source)
    """
    levenshteinWithin :: Int -> Text -> Text -> Maybe Int
    -- nothing if it's more than the limit, which is often found out early
    """  #87 (line in Coconut source)
    return _coconut_tail_call_of(_within)(limit, a, b, _levenshtein_rows(a, b))  #88 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(levenshteinWithin)  #83 (line in Coconut source)


def _indel_rows(a: str, b: str) -> _coconut.typing.Iterable[_Row]:  #91 (line in Coconut source)
    return scan(lambda row, x: _indel_row(row, x, b), a, _start(b))  #92 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_indel_rows)  #91 (line in Coconut source)


def _indel_row(row: _Row, x: str, b: str) -> _Row:  #95 (line in Coconut source)
    if TYPE_CHECKING:  #96 (line in Coconut source)
        _coconut_lambda_1 = (lambda left, _coconut_lambda_arg_1: ([(corner if x == y else 1 + min(left, above)) for [y, corner, above] in ((_coconut_lambda_arg_1,) if _coconut.isinstance(_coconut_lambda_arg_1, _coconut.abc.Iterable) else ())][0]))  #97 (line in Coconut source)
    else:  #96 (line in Coconut source)
        @_coconut_match_params('2 left, _coconut_match_arg_1')  #96 (line in Coconut source)
        def _coconut_lambda_1(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #96 (line in Coconut source)
            if TYPE_CHECKING:  #96 (line in Coconut source)
                _coconut_match_set_name_left = _coconut.unmatched  #96 (line in Coconut source)
                _coconut_match_set_name_y = _coconut.unmatched  #96 (line in Coconut source)
                _coconut_match_set_name_corner = _coconut.unmatched  #96 (line in Coconut source)
                _coconut_match_set_name_above = _coconut.unmatched  #96 (line in Coconut source)
                left = _coconut.unmatched  #97 (line in Coconut source)
                y = _coconut.unmatched  #97 (line in Coconut source)
                corner = _coconut.unmatched  #97 (line in Coconut source)
                above = _coconut.unmatched  #97 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #96 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #96 (line in Coconut source)
            if not (_coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("left" not in _coconut_match_kwargs)):  #96 (line in Coconut source)
                raise _coconut_FunctionMatchError('def (left, (y, corner, above))', _coconut_match_args, _coconut_match_kwargs)  #96 (line in Coconut source)
            _coconut_match_set_name_left = _coconut_match_args[0]  #96 (line in Coconut source)
            _coconut_match_temp_1 = _coconut_match_args[1]  #96 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list) or _coconut.isinstance(_coconut_match_temp_1, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_1, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_1) == 3)):  #96 (line in Coconut source)
                raise _coconut_FunctionMatchError('def (left, (y, corner, above))', _coconut_match_args, _coconut_match_kwargs)  #96 (line in Coconut source)
            _coconut_match_set_name_y = _coconut_match_temp_1[0]  #96 (line in Coconut source)
            _coconut_match_set_name_corner = _coconut_match_temp_1[1]  #96 (line in Coconut source)
            _coconut_match_set_name_above = _coconut_match_temp_1[2]  #96 (line in Coconut source)
            if _coconut_match_kwargs:  #96 (line in Coconut source)
                raise _coconut_FunctionMatchError('def (left, (y, corner, above))', _coconut_match_args, _coconut_match_kwargs)  #96 (line in Coconut source)
            left = _coconut_match_set_name_left  #96 (line in Coconut source)
            y = _coconut_match_set_name_y  #96 (line in Coconut source)
            corner = _coconut_match_set_name_corner  #96 (line in Coconut source)
            above = _coconut_match_set_name_above  #96 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_1, _coconut.str_like_types)):  #96 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def (left, (y, corner, above))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #96 (line in Coconut source)
            return corner if x == y else 1 + min(left, above)  #97 (line in Coconut source)

    return (list)(  #100 (line in Coconut source)
        scan(  #96 (line in Coconut source)
        (((lambda left, _coconut_lambda_arg_1: ([(corner if x == y else 1 + min(left, above)) for [y, corner, above] in ((_coconut_lambda_arg_1,) if _coconut.isinstance(_coconut_lambda_arg_1, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_1)),  #97 (line in Coconut source)
        zip(b, row, row[1:]),  #98 (line in Coconut source)
        row[0] + 1))  #99 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_indel_row)  #95 (line in Coconut source)


@_coconut_tco  #103 (line in Coconut source)
def indel(a: str, b: str) -> int:  #103 (line in Coconut source)
    """
    indel :: Text -> Text -> Int
    """  #106 (line in Coconut source)
    return _coconut_tail_call_of(_last)(_indel_rows(a, b))  #107 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(indel)  #103 (line in Coconut source)


@_coconut_tco  #110 (line in Coconut source)
def indelNorm(a: str, b: str) -> Fraction:  #110 (line in Coconut source)
    """
    indelNorm :: Text -> Text -> Ratio Int
    """  #113 (line in Coconut source)
    return _coconut_tail_call_of(_norm)(indel(a, b), len(a) + len(b))  #114 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(indelNorm)  #110 (line in Coconut source)


@_coconut_tco  #117 (line in Coconut source)
def indelWithin(limit: int, a: str, b: str) -> Maybe[int]:  #117 (line in Coconut source)
    """
    indelWithin :: Int -> Text -> Text -> Maybe Int
    """  #120 (line in Coconut source)
    return _coconut_tail_call_of(_within)(limit, a, b, _indel_rows(a, b))  #121 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(indelWithin)  #117 (line in Coconut source)


def _damerau_rows(a: str, b: str) -> _coconut.typing.Iterable[_Row]:  #124 (line in Coconut source)
    # with the row before each, for swapping the last two characters
    if TYPE_CHECKING:  #126 (line in Coconut source)
        _coconut_lambda_2 = (lambda _coconut_lambda_arg_0, _coconut_lambda_arg_1: ([((row, _damerau_row(before, row, last, x, b))) for [before, row] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ()) for [last, x] in ((_coconut_lambda_arg_1,) if _coconut.isinstance(_coconut_lambda_arg_1, _coconut.abc.Iterable) else ())][0]))  #127 (line in Coconut source)
    else:  #126 (line in Coconut source)
        @_coconut_match_params('2 _coconut_match_arg_0, _coconut_match_arg_1')  #126 (line in Coconut source)
        def _coconut_lambda_2(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #126 (line in Coconut source)
            if TYPE_CHECKING:  #126 (line in Coconut source)
                _coconut_match_set_name_before = _coconut.unmatched  #126 (line in Coconut source)
                _coconut_match_set_name_row = _coconut.unmatched  #126 (line in Coconut source)
                _coconut_match_set_name_last = _coconut.unmatched  #126 (line in Coconut source)
                _coconut_match_set_name_x = _coconut.unmatched  #126 (line in Coconut source)
                before = _coconut.unmatched  #127 (line in Coconut source)
                row = _coconut.unmatched  #127 (line in Coconut source)
                last = _coconut.unmatched  #127 (line in Coconut source)
                x = _coconut.unmatched  #127 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #126 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #126 (line in Coconut source)
            if not (_coconut_match_args_len == 2):  #126 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((before, row), (last, x))', _coconut_match_args, _coconut_match_kwargs)  #126 (line in Coconut source)
            _coconut_match_temp_2 = _coconut_match_args[0]  #126 (line in Coconut source)
            _coconut_match_temp_3 = _coconut_match_args[1]  #126 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_2, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_2, _coconut.list) or _coconut.isinstance(_coconut_match_temp_2, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_2, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_2) == 2)):  #126 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((before, row), (last, x))', _coconut_match_args, _coconut_match_kwargs)  #126 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_3, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_3, _coconut.list) or _coconut.isinstance(_coconut_match_temp_3, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_3, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_3) == 2)):  #126 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((before, row), (last, x))', _coconut_match_args, _coconut_match_kwargs)  #126 (line in Coconut source)
            _coconut_match_set_name_before = _coconut_match_temp_2[0]  #126 (line in Coconut source)
            _coconut_match_set_name_row = _coconut_match_temp_2[1]  #126 (line in Coconut source)
            _coconut_match_set_name_last = _coconut_match_temp_3[0]  #126 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_match_temp_3[1]  #126 (line in Coconut source)
            if _coconut_match_kwargs:  #126 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((before, row), (last, x))', _coconut_match_args, _coconut_match_kwargs)  #126 (line in Coconut source)
            before = _coconut_match_set_name_before  #126 (line in Coconut source)
            row = _coconut_match_set_name_row  #126 (line in Coconut source)
            last = _coconut_match_set_name_last  #126 (line in Coconut source)
            x = _coconut_match_set_name_x  #126 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_2, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_2, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_2, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_3, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_3, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_3, _coconut.str_like_types)):  #126 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((before, row), (last, x))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #126 (line in Coconut source)
            return (row, _damerau_row(before, row, last, x, b))  #127 (line in Coconut source)

    rows = scan(  #126 (line in Coconut source)
        (((lambda _coconut_lambda_arg_0, _coconut_lambda_arg_1: ([((row, _damerau_row(before, row, last, x, b))) for [before, row] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ()) for [last, x] in ((_coconut_lambda_arg_1,) if _coconut.isinstance(_coconut_lambda_arg_1, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_2)),  #127 (line in Coconut source)
        zip(_coconut_chain(_coconut_lazy_list(_coconut_func() for _coconut_func in (lambda: [None,], _coconut_eager_thunk(lambda: a)))), a),  #128 (line in Coconut source)
        ([], _start(b)))  #129 (line in Coconut source)
    return map(_coconut.operator.itemgetter((1)), rows)  #131 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_damerau_rows)  #124 (line in Coconut source)


def _damerau_row(before: _Row, row: _Row, last: _coconut.typing.Optional[str], x: str, b: str) -> _Row:  #134 (line in Coconut source)
    """The row for x, after last."""  #135 (line in Coconut source)
    if TYPE_CHECKING:  #136 (line in Coconut source)
        _coconut_lambda_3 = (lambda left, _coconut_lambda_arg_1: ([(min(  #137 (line in Coconut source)
                left + 1,  #138 (line in Coconut source)
                above + 1,  #139 (line in Coconut source)
                corner + (x != y),  #140 (line in Coconut source)
                swapped + 1 if x == last_y and last == y else left + 1)) for  #141 (line in Coconut source)
            [y, last_y, corner, above, swapped] in ((_coconut_lambda_arg_1,) if _coconut.isinstance(_coconut_lambda_arg_1, _coconut.abc.Iterable) else ())][0]))  #137 (line in Coconut source)
    else:  #136 (line in Coconut source)
        @_coconut_match_params('2 left, _coconut_match_arg_1')  #136 (line in Coconut source)
        def _coconut_lambda_3(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #136 (line in Coconut source)
            if TYPE_CHECKING:  #136 (line in Coconut source)
                _coconut_match_set_name_left = _coconut.unmatched  #136 (line in Coconut source)
                _coconut_match_set_name_y = _coconut.unmatched  #136 (line in Coconut source)
                _coconut_match_set_name_last_y = _coconut.unmatched  #136 (line in Coconut source)
                _coconut_match_set_name_corner = _coconut.unmatched  #136 (line in Coconut source)
                _coconut_match_set_name_above = _coconut.unmatched  #136 (line in Coconut source)
                _coconut_match_set_name_swapped = _coconut.unmatched  #136 (line in Coconut source)
                left = _coconut.unmatched  #136 (line in Coconut source)
                y = _coconut.unmatched  #136 (line in Coconut source)
                last_y = _coconut.unmatched  #136 (line in Coconut source)
                corner = _coconut.unmatched  #136 (line in Coconut source)
                above = _coconut.unmatched  #136 (line in Coconut source)
                swapped = _coconut.unmatched  #136 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #136 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #136 (line in Coconut source)
            if not (_coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("left" not in _coconut_match_kwargs)):  #136 (line in Coconut source)
                raise _coconut_FunctionMatchError('def (left, (y, last_y, corner, above, swapped))', _coconut_match_args, _coconut_match_kwargs)  #136 (line in Coconut source)
            _coconut_match_set_name_left = _coconut_match_args[0]  #136 (line in Coconut source)
            _coconut_match_temp_4 = _coconut_match_args[1]  #136 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_4, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_4, _coconut.list) or _coconut.isinstance(_coconut_match_temp_4, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_4, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_4) == 5)):  #136 (line in Coconut source)
                raise _coconut_FunctionMatchError('def (left, (y, last_y, corner, above, swapped))', _coconut_match_args, _coconut_match_kwargs)  #136 (line in Coconut source)
            _coconut_match_set_name_y = _coconut_match_temp_4[0]  #136 (line in Coconut source)
            _coconut_match_set_name_last_y = _coconut_match_temp_4[1]  #136 (line in Coconut source)
            _coconut_match_set_name_corner = _coconut_match_temp_4[2]  #136 (line in Coconut source)
            _coconut_match_set_name_above = _coconut_match_temp_4[3]  #136 (line in Coconut source)
            _coconut_match_set_name_swapped = _coconut_match_temp_4[4]  #136 (line in Coconut source)
            if _coconut_match_kwargs:  #136 (line in Coconut source)
                raise _coconut_FunctionMatchError('def (left, (y, last_y, corner, above, swapped))', _coconut_match_args, _coconut_match_kwargs)  #136 (line in Coconut source)
            left = _coconut_match_set_name_left  #136 (line in Coconut source)
            y = _coconut_match_set_name_y  #136 (line in Coconut source)
            last_y = _coconut_match_set_name_last_y  #136 (line in Coconut source)
            corner = _coconut_match_set_name_corner  #136 (line in Coconut source)
            above = _coconut_match_set_name_above  #136 (line in Coconut source)
            swapped = _coconut_match_set_name_swapped  #136 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_4, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_4, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_4, _coconut.str_like_types)):  #136 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def (left, (y, last_y, corner, above, swapped))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #136 (line in Coconut source)
            return min(  #137 (line in Coconut source)
                    left + 1,  #138 (line in Coconut source)
                    above + 1,  #139 (line in Coconut source)
                    corner + (x != y),  #140 (line in Coconut source)
                    swapped + 1 if x == last_y and last == y else left + 1)  #141 (line in Coconut source)

    return (list)(  #145 (line in Coconut source)
        scan(  #136 (line in Coconut source)
        (((lambda left, _coconut_lambda_arg_1: ([(min(  #137 (line in Coconut source)
            left + 1,  #138 (line in Coconut source)
            above + 1,  #139 (line in Coconut source)
            corner + (x != y),  #140 (line in Coconut source)
            swapped + 1 if x == last_y and last == y else left + 1)) for  #141 (line in Coconut source)
        [y, last_y, corner, above, swapped] in ((_coconut_lambda_arg_1,) if _coconut.isinstance(_coconut_lambda_arg_1, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_3)),  #137 (line in Coconut source)
        zip(b, _coconut_chain(_coconut_lazy_list(_coconut_func() for _coconut_func in (lambda: [None,], _coconut_eager_thunk(lambda: b)))), row, row[1:], (_coconut_chain(_coconut_lazy_list(_coconut_func() for _coconut_func in (lambda: [0,], _coconut_eager_thunk(lambda: before))))) if before else cycle([0,])),  #143 (line in Coconut source)
        row[0] + 1))  #144 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_damerau_row)  #134 (line in Coconut source)


@_coconut_tco  #148 (line in Coconut source)
def damerauLevenshtein(a: str, b: str) -> int:  #148 (line in Coconut source)
    """
    damerauLevenshtein :: Text -> Text -> Int
    """  #151 (line in Coconut source)
    return _coconut_tail_call_of(_last)(_damerau_rows(a, b))  #152 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(damerauLevenshtein)  #148 (line in Coconut source)


@_coconut_tco  #155 (line in Coconut source)
def damerauLevenshteinNorm(a: str, b: str) -> Fraction:  #155 (line in Coconut source)
    """
    damerauLevenshteinNorm :: Text -> Text -> Ratio Int
    """  #158 (line in Coconut source)
    return _coconut_tail_call_of(_norm)(damerauLevenshtein(a, b), max(len(a), len(b)))  #159 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(damerauLevenshteinNorm)  #155 (line in Coconut source)


@_coconut_tco  #162 (line in Coconut source)
def damerauLevenshteinWithin(limit: int, a: str, b: str) -> Maybe[int]:  #162 (line in Coconut source)
    """
    damerauLevenshteinWithin :: Int -> Text -> Text -> Maybe Int
    """  #165 (line in Coconut source)
    return _coconut_tail_call_of(_within)(limit, a, b, _damerau_rows(a, b))  #166 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(damerauLevenshteinWithin)  #162 (line in Coconut source)


class _Read(_coconut.NamedTuple("_Read", [("rows", 'T.List[_Row]'), ("seen", 'T.Dict[str, int]')])):  #169 (line in Coconut source)
    """All of the rows so far, and which one was for the last of each character."""  #170 (line in Coconut source)


    __slots__ = ()  #169 (line in Coconut source)
    _coconut_is_data = True  #169 (line in Coconut source)
    __match_args__ = ('rows', 'seen')  #169 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #169 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #169 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #169 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #169 (line in Coconut source)
    def __eq__(self, other):  #169 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #169 (line in Coconut source)
    def __hash__(self):  #169 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #169 (line in Coconut source)
    if not TYPE_CHECKING:  #169 (line in Coconut source)
        rows: T.List[_Row]  #169 (line in Coconut source)
        seen: T.Dict[str, int]  #169 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #169 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #169 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #169 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #169 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #169 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (rows, seen,) = _coconut.data_field_getters(2)  #169 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #169 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('rows', 'seen'))  #169 (line in Coconut source)

def _unrestricted_rows(a: str, b: str) -> _coconut.typing.Iterable[_Row]:  #173 (line in Coconut source)
    return ((map)(((lambda _coconut_obj: _coconut_obj.rows[-1]) if TYPE_CHECKING else _coconut_attritemgetter('rows', (False, (-1)))),  #175 (line in Coconut source)
        scan(lambda so_far, x: _unrestricted_row(so_far, x, b), a, _Read([_start(b),], {}))))  #174 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_unrestricted_rows)  #173 (line in Coconut source)


def _unrestricted_row(so_far: _Read, x: str, b: str) -> _Read:  #179 (line in Coconut source)
    i = len(so_far.rows)  #180 (line in Coconut source)
    row = so_far.rows[-1]  #181 (line in Coconut source)
    # where x was last in b, before each place
    if TYPE_CHECKING:  #183 (line in Coconut source)
        _coconut_lambda_4 = (lambda l, _coconut_lambda_arg_1: ([(j if x == y else l) for [j, y] in ((_coconut_lambda_arg_1,) if _coconut.isinstance(_coconut_lambda_arg_1, _coconut.abc.Iterable) else ())][0]))  #183 (line in Coconut source)
    else:  #183 (line in Coconut source)
        @_coconut_match_params('2 l, _coconut_match_arg_1')  #183 (line in Coconut source)
        def _coconut_lambda_4(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #183 (line in Coconut source)
            if TYPE_CHECKING:  #183 (line in Coconut source)
                _coconut_match_set_name_l = _coconut.unmatched  #183 (line in Coconut source)
                _coconut_match_set_name_j = _coconut.unmatched  #183 (line in Coconut source)
                _coconut_match_set_name_y = _coconut.unmatched  #183 (line in Coconut source)
                l = _coconut.unmatched  #183 (line in Coconut source)
                j = _coconut.unmatched  #183 (line in Coconut source)
                y = _coconut.unmatched  #183 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #183 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #183 (line in Coconut source)
            if not (_coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("l" not in _coconut_match_kwargs)):  #183 (line in Coconut source)
                raise _coconut_FunctionMatchError('def (l, (j, y))', _coconut_match_args, _coconut_match_kwargs)  #183 (line in Coconut source)
            _coconut_match_set_name_l = _coconut_match_args[0]  #183 (line in Coconut source)
            _coconut_match_temp_5 = _coconut_match_args[1]  #183 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_5, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_5, _coconut.list) or _coconut.isinstance(_coconut_match_temp_5, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_5, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_5) == 2)):  #183 (line in Coconut source)
                raise _coconut_FunctionMatchError('def (l, (j, y))', _coconut_match_args, _coconut_match_kwargs)  #183 (line in Coconut source)
            _coconut_match_set_name_j = _coconut_match_temp_5[0]  #183 (line in Coconut source)
            _coconut_match_set_name_y = _coconut_match_temp_5[1]  #183 (line in Coconut source)
            if _coconut_match_kwargs:  #183 (line in Coconut source)
                raise _coconut_FunctionMatchError('def (l, (j, y))', _coconut_match_args, _coconut_match_kwargs)  #183 (line in Coconut source)
            l = _coconut_match_set_name_l  #183 (line in Coconut source)
            j = _coconut_match_set_name_j  #183 (line in Coconut source)
            y = _coconut_match_set_name_y  #183 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_5, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_5, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_5, _coconut.str_like_types)):  #183 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def (l, (j, y))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #183 (line in Coconut source)
            return j if x == y else l  #183 (line in Coconut source)

    last_places = scan((((lambda l, _coconut_lambda_arg_1: ([(j if x == y else l) for [j, y] in ((_coconut_lambda_arg_1,) if _coconut.isinstance(_coconut_lambda_arg_1, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_4)), enumerate(b, 1), 0)  #183 (line in Coconut source)

    def swapped(j: int, k: int, l: int) -> _coconut.typing.Iterable[int]:  #185 (line in Coconut source)
        """The distance if the kth of a and the lth of b swap with these ones, and everything between them is edited."""  #186 (line in Coconut source)
        return [so_far.rows[k - 1][l - 1] + (i - k - 1) + 1 + (j - l - 1),] if k and l else []  #187 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(swapped, None, lambda: {"int": lambda: int, "_coconut": lambda: _coconut})  #185 (line in Coconut source)


    if TYPE_CHECKING:  #189 (line in Coconut source)
        _coconut_lambda_5 = (lambda left, _coconut_lambda_arg_1: ([(min(  #190 (line in Coconut source)
                left + 1, above + 1, corner + (x != y), *swapped(j, so_far.seen.get(y, 0), l))) for  #191 (line in Coconut source)
            [j, y, corner, above, l] in ((_coconut_lambda_arg_1,) if _coconut.isinstance(_coconut_lambda_arg_1, _coconut.abc.Iterable) else ())][0]))  #190 (line in Coconut source)
    else:  #189 (line in Coconut source)
        @_coconut_match_params('2 left, _coconut_match_arg_1')  #189 (line in Coconut source)
        def _coconut_lambda_5(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #189 (line in Coconut source)
            if TYPE_CHECKING:  #189 (line in Coconut source)
                _coconut_match_set_name_left = _coconut.unmatched  #189 (line in Coconut source)
                _coconut_match_set_name_j = _coconut.unmatched  #189 (line in Coconut source)
                _coconut_match_set_name_y = _coconut.unmatched  #189 (line in Coconut source)
                _coconut_match_set_name_corner = _coconut.unmatched  #189 (line in Coconut source)
                _coconut_match_set_name_above = _coconut.unmatched  #189 (line in Coconut source)
                _coconut_match_set_name_l = _coconut.unmatched  #189 (line in Coconut source)
                left = _coconut.unmatched  #189 (line in Coconut source)
                j = _coconut.unmatched  #189 (line in Coconut source)
                y = _coconut.unmatched  #189 (line in Coconut source)
                corner = _coconut.unmatched  #189 (line in Coconut source)
                above = _coconut.unmatched  #189 (line in Coconut source)
                l = _coconut.unmatched  #189 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #189 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #189 (line in Coconut source)
            if not (_coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("left" not in _coconut_match_kwargs)):  #189 (line in Coconut source)
                raise _coconut_FunctionMatchError('def (left, (j, y, corner, above, l))', _coconut_match_args, _coconut_match_kwargs)  #189 (line in Coconut source)
            _coconut_match_set_name_left = _coconut_match_args[0]  #189 (line in Coconut source)
            _coconut_match_temp_6 = _coconut_match_args[1]  #189 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_6, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_6, _coconut.list) or _coconut.isinstance(_coconut_match_temp_6, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_6, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_6) == 5)):  #189 (line in Coconut source)
                raise _coconut_FunctionMatchError('def (left, (j, y, corner, above, l))', _coconut_match_args, _coconut_match_kwargs)  #189 (line in Coconut source)
            _coconut_match_set_name_j = _coconut_match_temp_6[0]  #189 (line in Coconut source)
            _coconut_match_set_name_y = _coconut_match_temp_6[1]  #189 (line in Coconut source)
            _coconut_match_set_name_corner = _coconut_match_temp_6[2]  #189 (line in Coconut source)
            _coconut_match_set_name_above = _coconut_match_temp_6[3]  #189 (line in Coconut source)
            _coconut_match_set_name_l = _coconut_match_temp_6[4]  #189 (line in Coconut source)
            if _coconut_match_kwargs:  #189 (line in Coconut source)
                raise _coconut_FunctionMatchError('def (left, (j, y, corner, above, l))', _coconut_match_args, _coconut_match_kwargs)  #189 (line in Coconut source)
            left = _coconut_match_set_name_left  #189 (line in Coconut source)
            j = _coconut_match_set_name_j  #189 (line in Coconut source)
            y = _coconut_match_set_name_y  #189 (line in Coconut source)
            corner = _coconut_match_set_name_corner  #189 (line in Coconut source)
            above = _coconut_match_set_name_above  #189 (line in Coconut source)
            l = _coconut_match_set_name_l  #189 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_6, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_6, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_6, _coconut.str_like_types)):  #189 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def (left, (j, y, corner, above, l))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #189 (line in Coconut source)
            return min(  #190 (line in Coconut source)
                    left + 1, above + 1, corner + (x != y), *swapped(j, so_far.seen.get(y, 0), l))  #191 (line in Coconut source)

    new = scan(  #189 (line in Coconut source)
        (((lambda left, _coconut_lambda_arg_1: ([(min(  #190 (line in Coconut source)
            left + 1, above + 1, corner + (x != y), *swapped(j, so_far.seen.get(y, 0), l))) for  #191 (line in Coconut source)
        [j, y, corner, above, l] in ((_coconut_lambda_arg_1,) if _coconut.isinstance(_coconut_lambda_arg_1, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_5)),  #190 (line in Coconut source)
        zip(count(1), b, row, row[1:], last_places),  #193 (line in Coconut source)
        i)  #194 (line in Coconut source)
    return _Read([*so_far.rows, list(new)], {**so_far.seen, x: i})  #196 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_unrestricted_row)  #179 (line in Coconut source)


@_coconut_tco  #199 (line in Coconut source)
def unrestrictedDamerauLevenshtein(a: str, b: str) -> int:  #199 (line in Coconut source)
    """
    unrestrictedDamerauLevenshtein :: Text -> Text -> Int
    """  #202 (line in Coconut source)
    return _coconut_tail_call_of(_last)(_unrestricted_rows(a, b))  #203 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unrestrictedDamerauLevenshtein)  #199 (line in Coconut source)


@_coconut_tco  #206 (line in Coconut source)
def unrestrictedDamerauLevenshteinNorm(a: str, b: str) -> Fraction:  #206 (line in Coconut source)
    """
    unrestrictedDamerauLevenshteinNorm :: Text -> Text -> Ratio Int
    """  #209 (line in Coconut source)
    return _coconut_tail_call_of(_norm)(unrestrictedDamerauLevenshtein(a, b), max(len(a), len(b)))  #210 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unrestrictedDamerauLevenshteinNorm)  #206 (line in Coconut source)


@_coconut_tco  #213 (line in Coconut source)
def unrestrictedDamerauLevenshteinWithin(limit: int, a: str, b: str) -> Maybe[int]:  #213 (line in Coconut source)
    """
    unrestrictedDamerauLevenshteinWithin :: Int -> Text -> Text -> Maybe Int
    """  #216 (line in Coconut source)
    return _coconut_tail_call_of(_within)(limit, a, b, _unrestricted_rows(a, b))  #217 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unrestrictedDamerauLevenshteinWithin)  #213 (line in Coconut source)


@_coconut_tco  #220 (line in Coconut source)
def hamming(a: str, b: str) -> Maybe[int]:  #220 (line in Coconut source)
    """
    hamming :: Text -> Text -> Maybe Int
    -- nothing, unless they're as long as each other
    """  #224 (line in Coconut source)
    if len(a) == len(b):  #225 (line in Coconut source)
        return _coconut_tail_call_of(Just)(sum((x != y for x, y in zip(a, b))))  #225 (line in Coconut source)
    return nothing  #225 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hamming)  #220 (line in Coconut source)


def _norm(distance: int, longest: int) -> Fraction:  #228 (line in Coconut source)
    return 1 - _ratio(distance, longest, 0)  #228 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_norm)  #228 (line in Coconut source)


@_coconut_tco  #231 (line in Coconut source)
def _ratio(n: int, d: int, default: int=1) -> Fraction:  #231 (line in Coconut source)
    if d:  #232 (line in Coconut source)
        return _coconut_tail_call_of(Fraction)(n, d)  #232 (line in Coconut source)
    return _coconut_tail_call_of(Fraction)(default)  #232 (line in Coconut source)


# Similarities of the multisets of the characters in both, or of their q-grams: every q characters in a row, once there are
#  q - 1 markers before the first and after the last, so that each character is in q of them.


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_ratio)  #231 (line in Coconut source)


def _grams(q: int, a: str) -> multiset[T.Any]:  #240 (line in Coconut source)
    return multiset(  #241 (line in Coconut source)
        windowsof(max(1, q), _coconut_chain(_coconut_lazy_list(_coconut_func() for _coconut_func in (lambda: [None,] * (q - 1), _coconut_eager_thunk(lambda: a), lambda: [None,] * (q - 1))))) if a else ())  #242 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_grams)  #240 (line in Coconut source)


@_coconut_tco  #246 (line in Coconut source)
def _overlap(xs: multiset[T.Any], ys: multiset[T.Any]) -> Fraction:  #246 (line in Coconut source)
    return _coconut_tail_call_of(_ratio)((xs & ys).total(), min(xs.total(), ys.total()))  #247 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_overlap)  #246 (line in Coconut source)


@_coconut_tco  #250 (line in Coconut source)
def _jaccard(xs: multiset[T.Any], ys: multiset[T.Any]) -> Fraction:  #250 (line in Coconut source)
    return _coconut_tail_call_of(_ratio)((xs & ys).total(), (xs | ys).total())  #251 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_jaccard)  #250 (line in Coconut source)


@_coconut_tco  #254 (line in Coconut source)
def _dice(xs: multiset[T.Any], ys: multiset[T.Any]) -> Fraction:  #254 (line in Coconut source)
    return _coconut_tail_call_of(_ratio)(2 * (xs & ys).total(), xs.total() + ys.total())  #255 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_dice)  #254 (line in Coconut source)


@_coconut_tco  #258 (line in Coconut source)
def overlap(a: str, b: str) -> Fraction:  #258 (line in Coconut source)
    """
    overlap :: Text -> Text -> Ratio Int
    -- how many characters are in both, out of how many the shorter one has
    """  #262 (line in Coconut source)
    return _coconut_tail_call_of(_overlap)(multiset(a), multiset(b))  #263 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(overlap)  #258 (line in Coconut source)


@_coconut_tco  #266 (line in Coconut source)
def jaccard(a: str, b: str) -> Fraction:  #266 (line in Coconut source)
    """
    jaccard :: Text -> Text -> Ratio Int
    -- how many characters are in both, out of how many are in either
    """  #270 (line in Coconut source)
    return _coconut_tail_call_of(_jaccard)(multiset(a), multiset(b))  #271 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(jaccard)  #266 (line in Coconut source)


@_coconut_tco  #274 (line in Coconut source)
def sorensenDice(a: str, b: str) -> Fraction:  #274 (line in Coconut source)
    """
    sorensenDice :: Text -> Text -> Ratio Int
    -- twice how many characters are in both, out of the sum of their lengths
    """  #278 (line in Coconut source)
    return _coconut_tail_call_of(_dice)(multiset(a), multiset(b))  #279 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sorensenDice)  #274 (line in Coconut source)


@_coconut_tco  #282 (line in Coconut source)
def overlapGrams(q: int, a: str, b: str) -> Fraction:  #282 (line in Coconut source)
    """
    overlapGrams :: Int -> Text -> Text -> Ratio Int
    -- overlap, of every q characters in a row, which their order matters to
    """  #286 (line in Coconut source)
    return _coconut_tail_call_of(_overlap)(_grams(q, a), _grams(q, b))  #287 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(overlapGrams)  #282 (line in Coconut source)


@_coconut_tco  #290 (line in Coconut source)
def jaccardGrams(q: int, a: str, b: str) -> Fraction:  #290 (line in Coconut source)
    """
    jaccardGrams :: Int -> Text -> Text -> Ratio Int
    """  #293 (line in Coconut source)
    return _coconut_tail_call_of(_jaccard)(_grams(q, a), _grams(q, b))  #294 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(jaccardGrams)  #290 (line in Coconut source)


@_coconut_tco  #297 (line in Coconut source)
def sorensenDiceGrams(q: int, a: str, b: str) -> Fraction:  #297 (line in Coconut source)
    """
    sorensenDiceGrams :: Int -> Text -> Text -> Ratio Int
    """  #300 (line in Coconut source)
    return _coconut_tail_call_of(_dice)(_grams(q, a), _grams(q, b))  #301 (line in Coconut source)


# Similarities for short texts, such as names:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sorensenDiceGrams)  #297 (line in Coconut source)


@_coconut_tco  #307 (line in Coconut source)
def jaro(a: str, b: str) -> Fraction:  #307 (line in Coconut source)
    """
    jaro :: Text -> Text -> Ratio Int
    -- by how many characters are in both, in about the same place, and in
    --  the same order. jaro(a, b) can differ from jaro(b, a).
    """  #312 (line in Coconut source)
    if not a or not b:  #313 (line in Coconut source)
        return _coconut_tail_call_of(Fraction)(a == b)  #314 (line in Coconut source)
    reach = max(0, max(len(a), len(b)) // 2 - 1)  #315 (line in Coconut source)

    @_coconut_match_params('2 places, _coconut_match_arg_1')  #317 (line in Coconut source)
    def match_one(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  # pyright: ignore[reportRedeclaration]  #317 (line in Coconut source)
        """With the first place in b that's near enough for x, the ith of a, if one is left."""  #318 (line in Coconut source)
        if TYPE_CHECKING:  #317 (line in Coconut source)
            _coconut_match_set_name_places = _coconut.unmatched  #317 (line in Coconut source)
            _coconut_match_set_name_i = _coconut.unmatched  #317 (line in Coconut source)
            _coconut_match_set_name_x = _coconut.unmatched  #317 (line in Coconut source)
            places = _coconut.unmatched  #317 (line in Coconut source)
            i = _coconut.unmatched  #317 (line in Coconut source)
            x = _coconut.unmatched  #317 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #317 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #317 (line in Coconut source)
        if not (_coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("places" not in _coconut_match_kwargs)):  #317 (line in Coconut source)
            raise _coconut_FunctionMatchError('def match_one(places, (i, x))', _coconut_match_args, _coconut_match_kwargs)  #317 (line in Coconut source)
        _coconut_match_set_name_places = _coconut_match_args[0]  #317 (line in Coconut source)
        _coconut_match_temp_7 = _coconut_match_args[1]  #317 (line in Coconut source)
        if not (((_coconut.isinstance(_coconut_match_temp_7, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_7, _coconut.list) or _coconut.isinstance(_coconut_match_temp_7, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_7, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_7) == 2)):  #317 (line in Coconut source)
            raise _coconut_FunctionMatchError('def match_one(places, (i, x))', _coconut_match_args, _coconut_match_kwargs)  #317 (line in Coconut source)
        _coconut_match_set_name_i = _coconut_match_temp_7[0]  #317 (line in Coconut source)
        _coconut_match_set_name_x = _coconut_match_temp_7[1]  #317 (line in Coconut source)
        if _coconut_match_kwargs:  #317 (line in Coconut source)
            raise _coconut_FunctionMatchError('def match_one(places, (i, x))', _coconut_match_args, _coconut_match_kwargs)  #317 (line in Coconut source)
        places = _coconut_match_set_name_places  #317 (line in Coconut source)
        i = _coconut_match_set_name_i  #317 (line in Coconut source)
        x = _coconut_match_set_name_x  #317 (line in Coconut source)
        if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_7, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_7, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_7, _coconut.str_like_types)):  #317 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def match_one(places, (i, x))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #317 (line in Coconut source)


        return [  #319 (line in Coconut source)
            *places,  #320 (line in Coconut source)
            next((  #321 (line in Coconut source)
                    j  #323 (line in Coconut source)
                    for j in range(max(0, i - reach), min(len(b), i + reach + 1))  #324 (line in Coconut source)
                    if b[j] == x and j not in places),  #325 (line in Coconut source)
                None)]  #327 (line in Coconut source)

    if TYPE_CHECKING:  #317 (line in Coconut source)
        @_coconut_match_signature(match_one)  # type: ignore  #317 (line in Coconut source)
        def match_one(places: _coconut.typing.Any, _coconut_match_arg_1: _coconut.typing.Any, /): ...  #317 (line in Coconut source)


    places = reduce(match_one, enumerate(a), [])  #331 (line in Coconut source)
    matched = [x for x, j in zip(a, places) if j is not None]  #332 (line in Coconut source)
    m = len(matched)  #333 (line in Coconut source)
    out_of_order = sum(  #334 (line in Coconut source)
        (x != b[j] for x, j in zip(matched, sorted((j for j in places if j is not None)))))  #335 (line in Coconut source)
    if m == 0:  #339 (line in Coconut source)
        return _coconut_tail_call_of(Fraction)(0)  #338 (line in Coconut source)
    return (_ratio(m, len(a)) + _ratio(m, len(b)) + _ratio(m - out_of_order // 2, m)) / 3  #340 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(jaro)  #307 (line in Coconut source)


def jaroWinkler(a: str, b: str) -> Fraction:  #345 (line in Coconut source)
    """
    jaroWinkler :: Text -> Text -> Ratio Int
    -- jaro, but higher the more of their first four characters are the same
    """  #349 (line in Coconut source)
    similarity = jaro(a, b)  #350 (line in Coconut source)
    if TYPE_CHECKING:  #351 (line in Coconut source)
        _coconut_lambda_6 = (lambda _coconut_lambda_arg_0: ([(x == y) for [x, y] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #352 (line in Coconut source)
    else:  #351 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #351 (line in Coconut source)
        def _coconut_lambda_6(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #351 (line in Coconut source)
            if TYPE_CHECKING:  #351 (line in Coconut source)
                _coconut_match_set_name_x = _coconut.unmatched  #351 (line in Coconut source)
                _coconut_match_set_name_y = _coconut.unmatched  #351 (line in Coconut source)
                x = _coconut.unmatched  #352 (line in Coconut source)
                y = _coconut.unmatched  #352 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #352 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #351 (line in Coconut source)
            if not (_coconut_match_args_len == 1):  #351 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((x, y))', _coconut_match_args, _coconut_match_kwargs)  #351 (line in Coconut source)
            _coconut_match_temp_8 = _coconut_match_args[0]  #351 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_8, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_8, _coconut.list) or _coconut.isinstance(_coconut_match_temp_8, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_8, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_8) == 2)):  #351 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((x, y))', _coconut_match_args, _coconut_match_kwargs)  #351 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_match_temp_8[0]  #351 (line in Coconut source)
            _coconut_match_set_name_y = _coconut_match_temp_8[1]  #351 (line in Coconut source)
            if _coconut_match_kwargs:  #351 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((x, y))', _coconut_match_args, _coconut_match_kwargs)  #351 (line in Coconut source)
            x = _coconut_match_set_name_x  #351 (line in Coconut source)
            y = _coconut_match_set_name_y  #351 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_8, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_8, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_8, _coconut.str_like_types)):  #351 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((x, y))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #351 (line in Coconut source)
            return x == y  #352 (line in Coconut source)

    in_common = (  #351 (line in Coconut source)
        (len)(  #354 (line in Coconut source)
        (list)(  #353 (line in Coconut source)
        takewhile((((lambda _coconut_lambda_arg_0: ([(x == y) for [x, y] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_6)), zip(a[:4], b[:4])))))  #352 (line in Coconut source)
    return similarity + Fraction(1, 10) * in_common * (1 - similarity)  #356 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(jaroWinkler)  #345 (line in Coconut source)


__all__ = [  #359 (line in Coconut source)
    "levenshtein",  #360 (line in Coconut source)
    "levenshteinNorm",  #361 (line in Coconut source)
    "damerauLevenshtein",  #362 (line in Coconut source)
    "damerauLevenshteinNorm",  #363 (line in Coconut source)
    "unrestrictedDamerauLevenshtein",  #364 (line in Coconut source)
    "unrestrictedDamerauLevenshteinNorm",  #365 (line in Coconut source)
    "indel",  #366 (line in Coconut source)
    "indelNorm",  #367 (line in Coconut source)
    "levenshteinWithin",  #368 (line in Coconut source)
    "damerauLevenshteinWithin",  #369 (line in Coconut source)
    "unrestrictedDamerauLevenshteinWithin",  #370 (line in Coconut source)
    "indelWithin",  #371 (line in Coconut source)
    "overlap",  #372 (line in Coconut source)
    "jaccard",  #373 (line in Coconut source)
    "sorensenDice",  #374 (line in Coconut source)
    "overlapGrams",  #375 (line in Coconut source)
    "jaccardGrams",  #376 (line in Coconut source)
    "sorensenDiceGrams",  #377 (line in Coconut source)
    "hamming",  #378 (line in Coconut source)
    "jaro",  #379 (line in Coconut source)
    "jaroWinkler"]  #380 (line in Coconut source)
