#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x25aeaf19

# Compiled with Coconut version 3.4.0-post_dev141
# This file was compiled from ../../../prelude-source/Text/Alex/CharSet.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Text.Alex.CharSet: sets of characters, as the ranges of their code points.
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



if TYPE_CHECKING:  #5 (line in Coconut source)
    import typing as T  #5 (line in Coconut source)
else:  #5 (line in Coconut source)
    try:  #5 (line in Coconut source)
        T = _coconut.typing  #5 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #5 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #5 (line in Coconut source)


_LAST = 0x10FFFF  #8 (line in Coconut source)


if TYPE_CHECKING:  #11 (line in Coconut source)
    class _coconut_data_fields_CharSet(_coconut.data_own.contains, _coconut.NamedTuple("CharSet", [("ranges", 'T.Tuple[(_coconut.typing.Tuple[int, int]), ...]')])):  #11 (line in Coconut source)
        pass  #11 (line in Coconut source)
else:  #11 (line in Coconut source)
    _coconut_data_fields_CharSet = _coconut.NamedTuple("CharSet", [("ranges", 'T.Tuple[(_coconut.typing.Tuple[int, int]), ...]')])  #11 (line in Coconut source)
class CharSet(_coconut_data_fields_CharSet):  #11 (line in Coconut source)
    """
    type CharSet = RSet Char
    -- the first and last code points of each run, in order
    """  #15 (line in Coconut source)

    __slots__ = ()  #11 (line in Coconut source)
    _coconut_is_data = True  #11 (line in Coconut source)
    __match_args__ = ('ranges',)  #11 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #11 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #11 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #11 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #11 (line in Coconut source)
    def __eq__(self, other):  #11 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #11 (line in Coconut source)
    def __hash__(self):  #11 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #11 (line in Coconut source)
    if not TYPE_CHECKING:  #11 (line in Coconut source)
        ranges: T.Tuple[(_coconut.typing.Tuple[int, int]), ...]  #11 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #11 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #11 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #11 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #11 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #11 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (ranges,) = _coconut.data_field_getters(1)  #11 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #11 (line in Coconut source)

    def __contains__(self, c: str) -> bool:  #17 (line in Coconut source)
        return any(  #17 (line in Coconut source)
            (a <= ord(c) <= b for a, b in self.ranges))  #18 (line in Coconut source)


    @_coconut_tco  #21 (line in Coconut source)
    def __or__(self, other: CharSet) -> CharSet:  #21 (line in Coconut source)
        return _coconut_tail_call_of(charSetUnion)(self, other)  #21 (line in Coconut source)


    @_coconut_tco  #23 (line in Coconut source)
    def __sub__(self, other: CharSet) -> CharSet:  #23 (line in Coconut source)
        return _coconut_tail_call_of(charSetMinus)(self, other)  #23 (line in Coconut source)


    #: emptyCharSet :: CharSet

    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('ranges',))  #23 (line in Coconut source)

emptyCharSet = CharSet(())  #27 (line in Coconut source)


@_coconut_tco  #30 (line in Coconut source)
def charSetSingleton(c: str) -> CharSet:  #30 (line in Coconut source)
    """
    charSetSingleton :: Char -> CharSet
    """  #33 (line in Coconut source)
    return _coconut_tail_call_of(charSetRange)(c, c)  #34 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(charSetSingleton)  #30 (line in Coconut source)


def charSetRange(a: str, b: str) -> CharSet:  #37 (line in Coconut source)
    """
    charSetRange :: Char -> Char -> CharSet
    """  #40 (line in Coconut source)
    return CharSet(((ord(a), ord(b)),)) if a <= b else emptyCharSet  #41 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(charSetRange)  #37 (line in Coconut source)


@_coconut_tco  #44 (line in Coconut source)
def charSet(cs: _coconut.typing.Iterable[str]) -> CharSet:  #44 (line in Coconut source)
    """
    charSet :: [Char] -> CharSet
    """  #47 (line in Coconut source)
    return _coconut_tail_call_of(setUnions)(map(charSetSingleton, cs))  #48 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(charSet)  #44 (line in Coconut source)


def setUnions(sets: _coconut.typing.Iterable[CharSet]) -> CharSet:  #51 (line in Coconut source)
    """
    setUnions :: [CharSet] -> CharSet
    """  #54 (line in Coconut source)
    return CharSet(tuple(reduce(_joined, sorted((r for s in sets for r in s.ranges)), ())))  #55 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setUnions)  #51 (line in Coconut source)


def _joined(  #58 (line in Coconut source)
    before: T.Tuple[(_coconut.typing.Tuple[int, int]), ...],  #59 (line in Coconut source)
    new: (_coconut.typing.Tuple[int, int])  #60 (line in Coconut source)
    ) -> T.Tuple[(_coconut.typing.Tuple[int, int]), ...]:  #61 (line in Coconut source)
    return ((*before[:-1], (before[-1][0], max(before[-1][1], new[1])))  #62 (line in Coconut source)
        if before and new[0] <= before[-1][1] + 1 else (*before, new))  #63 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_joined)  #58 (line in Coconut source)


@_coconut_tco  #67 (line in Coconut source)
def charSetUnion(a: CharSet, b: CharSet) -> CharSet:  #67 (line in Coconut source)
    """
    charSetUnion :: CharSet -> CharSet -> CharSet
    """  #70 (line in Coconut source)
    return _coconut_tail_call_of(setUnions)([a, b])  #71 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(charSetUnion)  #67 (line in Coconut source)


def charSetComplement(s: CharSet) -> CharSet:  #74 (line in Coconut source)
    """
    charSetComplement :: CharSet -> CharSet
    """  #77 (line in Coconut source)
    return CharSet(tuple(  #78 (line in Coconut source)
        ((a + 1, b - 1)  #79 (line in Coconut source)
        for a, b in zip(  #80 (line in Coconut source)
            [-1, *(b for _, b in s.ranges)], [*(a for a, _ in s.ranges), _LAST + 1])  #81 (line in Coconut source)
        if a + 1 <= b - 1)))  #83 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(charSetComplement)  #74 (line in Coconut source)


@_coconut_tco  #87 (line in Coconut source)
def charSetMinus(a: CharSet, b: CharSet) -> CharSet:  #87 (line in Coconut source)
    """
    charSetMinus :: CharSet -> CharSet -> CharSet
    """  #90 (line in Coconut source)
    return _coconut_tail_call_of(charSetComplement)(charSetUnion(charSetComplement(a), b))  #91 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(charSetMinus)  #87 (line in Coconut source)


__all__ = [  #94 (line in Coconut source)
    "CharSet",  #95 (line in Coconut source)
    "emptyCharSet",  #96 (line in Coconut source)
    "charSet",  #97 (line in Coconut source)
    "charSetSingleton",  #98 (line in Coconut source)
    "charSetRange",  #99 (line in Coconut source)
    "charSetUnion",  #100 (line in Coconut source)
    "charSetMinus",  #101 (line in Coconut source)
    "charSetComplement",  #102 (line in Coconut source)
    "setUnions"]  #103 (line in Coconut source)
