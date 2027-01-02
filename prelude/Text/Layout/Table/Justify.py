#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xf95a0a8a

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../../prelude-source/Text/Layout/Table/Justify.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Text.Layout.Table.Justify (the table-layout package): text whose lines are all
as wide as each other, by adding spaces between their words.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev144', '39', True)
    _coconut_cached__coconut__ = _coconut_sys.modules.get('__coconut__')
    _coconut_file_dir = _coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.abspath(__file__)))))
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
            _coconut_module_name = ".".join((__name__ if "__path__" in globals() else __name__.rpartition(".")[0]).split(".")[:-3])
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


@_coconut_tco  #9 (line in Coconut source)
def justifyText(width: int, text: str) -> T.List[str]:  #9 (line in Coconut source)
    """
    justifyText :: Int -> String -> [String]
    """  #12 (line in Coconut source)
    return _coconut_tail_call_of(justify)(width, text.split())  #13 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(justifyText)  #9 (line in Coconut source)


def justify(width: int, words: _coconut.typing.Sequence[str]) -> T.List[str]:  #16 (line in Coconut source)
    """
    justify :: Int -> [String] -> [String]
    -- the lines of a paragraph, the last of which isn't filled up
    """  #20 (line in Coconut source)
    _coconut_where_lines_0 = fitWords(width, words)  #25 (line in Coconut source)


    return [  #21 (line in Coconut source)
        *map(_coconut_partial(concatPadLine, width), _coconut_where_lines_0[:-1]),  #22 (line in Coconut source)
        *map((lambda line: " ".join(line.lineWords)), _coconut_where_lines_0[-1:])]  #23 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(justify)  #16 (line in Coconut source)


class Line(_coconut.NamedTuple("Line", [("lineLength", 'int'), ("lineWordCount", 'int'), ("lineWords", 'T.List[str]')])):  #28 (line in Coconut source)
    """
    data Line = Line {lineLength :: Int, lineWordCount :: Int, lineWords :: [String]}
    -- lineLength is with a space between the words
    """  #32 (line in Coconut source)


    __slots__ = ()  #28 (line in Coconut source)
    _coconut_is_data = True  #28 (line in Coconut source)
    __match_args__ = ('lineLength', 'lineWordCount', 'lineWords')  #28 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #28 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #28 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #28 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #28 (line in Coconut source)
    def __eq__(self, other):  #28 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #28 (line in Coconut source)
    def __hash__(self):  #28 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #28 (line in Coconut source)
    if not TYPE_CHECKING:  #28 (line in Coconut source)
        lineLength: int  #28 (line in Coconut source)
        lineWordCount: int  #28 (line in Coconut source)
        lineWords: T.List[str]  #28 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #28 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #28 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #28 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #28 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #28 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (lineLength, lineWordCount, lineWords,) = _coconut.data_field_getters(3)  #28 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #28 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('lineLength', 'lineWordCount', 'lineWords'))  #28 (line in Coconut source)

def concatPadLine(width: int, line: Line) -> str:  #35 (line in Coconut source)
    """
    concatPadLine :: Int -> Line -> String
    """  #38 (line in Coconut source)
    _coconut_where_gaps_0 = line.lineWordCount - 1  #45 (line in Coconut source)
    _coconut_where_missing_0 = width - line.lineLength  #46 (line in Coconut source)


    return " ".join(line.lineWords) if _coconut_where_gaps_0 < 1 or _coconut_where_missing_0 <= 0 else " ".join(  #39 (line in Coconut source)
        [word + space  #40 (line in Coconut source)
        for word, space in zip(  #41 (line in Coconut source)
            line.lineWords, [*mixedDimorphicSummandsBy((_coconut_left_section(_coconut.operator.mul, " ")), _coconut_where_missing_0, _coconut_where_gaps_0), ""])])  #42 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(concatPadLine)  #35 (line in Coconut source)


def fitWords(width: int, words: _coconut.typing.Sequence[str]) -> T.List[Line]:  #49 (line in Coconut source)
    """
    fitWords :: Int -> [String] -> [Line]
    -- as many words as fit into each line, which is one if it's too long
    """  #53 (line in Coconut source)
    _coconut_where_start_0: T.List[T.List[str]] = []  #59 (line in Coconut source)

    def _coconut_where_add_0(lines: T.List[T.List[str]], word: str) -> T.List[T.List[str]]:  #61 (line in Coconut source)
        return [*lines[:-1], [*lines[-1], word]] if (  #62 (line in Coconut source)
            lines and len(" ".join([*lines[-1], word])) <= width  #63 (line in Coconut source)
            ) else [*lines, [word,]]  #64 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_where_add_0, None, lambda: {"T": lambda: T, "str": lambda: str})  #61 (line in Coconut source)


    return (  #54 (line in Coconut source)
        [Line(len(" ".join(line)), len(line), line) for line in  #56 (line in Coconut source)
        reduce(_coconut_where_add_0, words, _coconut_where_start_0)])  #55 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(fitWords)  #49 (line in Coconut source)


@_coconut_tco  #67 (line in Coconut source)
def dimorphicSummands(n: int, parts: int) -> T.List[int]:  #67 (line in Coconut source)
    """
    dimorphicSummands :: Int -> Int -> [Int]
    -- n as a sum of so many numbers that differ by at most 1, the larger first
    """  #71 (line in Coconut source)
    return _coconut_tail_call_of(dimorphicSummandsBy)(ident, n, parts)  #72 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(dimorphicSummands)  #67 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #75 (line in Coconut source)

def dimorphicSummandsBy(func: _coconut.typing.Callable[[int], _coconut_typevar_A_0], n: int, parts: int) -> T.List[_coconut_typevar_A_0]:  #75 (line in Coconut source)
    """
    dimorphicSummandsBy :: (Int -> a) -> Int -> Int -> [a]
    """  #78 (line in Coconut source)
    _coconut_where_q_0, _coconut_where_r_0 = divmod(n, parts) if parts else (0, 0)  #80 (line in Coconut source)


    return [func(_coconut_where_q_0 + 1),] * _coconut_where_r_0 + [func(_coconut_where_q_0),] * (parts - _coconut_where_r_0) if parts else []  #79 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(dimorphicSummandsBy)  #75 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #83 (line in Coconut source)

def mixedDimorphicSummandsBy(func: _coconut.typing.Callable[[int], _coconut_typevar_A_1], n: int, parts: int) -> T.List[_coconut_typevar_A_1]:  #83 (line in Coconut source)
    """
    mixedDimorphicSummandsBy :: (Int -> a) -> Int -> Int -> [a]
    -- the larger and the smaller take turns, while there are some of both
    """  #87 (line in Coconut source)
    _coconut_where_q_1, _coconut_where_r_1 = divmod(n, parts)  #93 (line in Coconut source)
    _coconut_where_both_0 = min(_coconut_where_r_1, parts - _coconut_where_r_1)  #94 (line in Coconut source)


    return (  #88 (line in Coconut source)
        [func(_coconut_where_q_1 + 1), func(_coconut_where_q_1)] *  #89 (line in Coconut source)
        _coconut_where_both_0 + [func(_coconut_where_q_1 + 1),] * (_coconut_where_r_1 - _coconut_where_both_0)  #90 (line in Coconut source)
        + [func(_coconut_where_q_1),] * (parts - _coconut_where_r_1 - _coconut_where_both_0))  #91 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(mixedDimorphicSummandsBy)  #83 (line in Coconut source)


__all__ = [  #97 (line in Coconut source)
    "justify",  #98 (line in Coconut source)
    "justifyText",  #99 (line in Coconut source)
    "Line",  #100 (line in Coconut source)
    "fitWords",  #101 (line in Coconut source)
    "concatPadLine",  #102 (line in Coconut source)
    "dimorphicSummands",  #103 (line in Coconut source)
    "dimorphicSummandsBy",  #104 (line in Coconut source)
    "mixedDimorphicSummandsBy"]  #105 (line in Coconut source)
