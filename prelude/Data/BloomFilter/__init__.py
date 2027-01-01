#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x5eb8f3c9

# Compiled with Coconut version 3.4.0-post_dev142
# This file was compiled from ../../../prelude-source/Data/BloomFilter/__init__.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.BloomFilter (the bloomfilter package): sets that take very few bits for
each element, but that sometimes say that something is in them when it isn't.
Import it qualified:

    import prelude.Data.BloomFilter as Bloom
    from prelude.Data.BloomFilter.Easy import easyList
    from prelude.Data.BloomFilter.Hash import cheapHashes

    words = easyList(0.01, ["ant", "bee", "cat"])       # wrong one time in 100
    "bee" in words                                      # True
    "dog" in words                                      # almost certainly False

    Bloom.fromList(cheapHashes$(3), 1024, range(100))   # three hashes, 1024 bits

A filter can't list its elements, or forget one. What's added to one makes a new
one; Data.BloomFilter.Mutable has filters that change, in IO or ST.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev142', '39', True)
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



if TYPE_CHECKING:  #20 (line in Coconut source)
    import typing as T  #20 (line in Coconut source)
else:  #20 (line in Coconut source)
    try:  #20 (line in Coconut source)
        T = _coconut.typing  #20 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #20 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #20 (line in Coconut source)

import prelude.Data.BloomFilter.Hash  # NOQA (it has to be imported before the type with its name is)  #22 (line in Coconut source)
import prelude.Data.BloomFilter.Mutable as _M  #23 (line in Coconut source)

from prelude.base.io import IO  #25 (line in Coconut source)
from prelude.base.io import unIO  #25 (line in Coconut source)
from prelude.base.types import Just  #26 (line in Coconut source)
from prelude.base.types import Maybe  #26 (line in Coconut source)
from prelude.base.types import Nothing  #26 (line in Coconut source)
from prelude.base.types import Unit  #26 (line in Coconut source)
from prelude.Data.BloomFilter.Mutable import Hash  #27 (line in Coconut source)
from prelude.Data.BloomFilter.Mutable import MBloom  #27 (line in Coconut source)

_unfold: T.Any = unfold  #29 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #29 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #33 (line in Coconut source)
if TYPE_CHECKING:  #33 (line in Coconut source)
    class _coconut_data_fields_Bloom(_coconut.data_own.contains, _coconut.typing.Tuple['T.Any', 'T.Any'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #33 (line in Coconut source)
        __match_args__ = ('hashes', 'bitArray')  #33 (line in Coconut source)
        def __new__(cls, hashes: 'T.Any', bitArray: 'T.Any') -> 'Bloom[_coconut.typing.Any]':  #33 (line in Coconut source)
            raise _coconut.NotImplementedError()  #33 (line in Coconut source)
        @_coconut.property  #33 (line in Coconut source)
        def hashes(self) -> 'T.Any':  #33 (line in Coconut source)
            raise _coconut.NotImplementedError()  #33 (line in Coconut source)
        @_coconut.property  #33 (line in Coconut source)
        def bitArray(self) -> 'T.Any':  #33 (line in Coconut source)
            raise _coconut.NotImplementedError()  #33 (line in Coconut source)
else:  #33 (line in Coconut source)
    class _coconut_data_fields_Bloom(_coconut.NamedTuple("Bloom", [("hashes", 'T.Any'), ("bitArray", 'T.Any')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #33 (line in Coconut source)
        __slots__ = ()  #33 (line in Coconut source)
@derive_data_methods  #32 (line in Coconut source)
class Bloom(_coconut_data_fields_Bloom[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_A_0]):  #33 (line in Coconut source)
    """
    data Bloom a
    -- made by fromList, empty, and so on; its fields are the function that gives
    --  something's hashes, and the bits, in bytes
    """  #38 (line in Coconut source)

    __slots__ = ()  #33 (line in Coconut source)
    _coconut_is_data = True  #33 (line in Coconut source)
    __match_args__ = ('hashes', 'bitArray')  #33 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #33 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #33 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #33 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #33 (line in Coconut source)
    def __eq__(self, other):  #33 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #33 (line in Coconut source)
    def __hash__(self):  #33 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #33 (line in Coconut source)
    if not TYPE_CHECKING:  #33 (line in Coconut source)
        hashes: T.Any  #33 (line in Coconut source)
        bitArray: T.Any  #33 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #33 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #33 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #33 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #33 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #33 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (hashes, bitArray,) = _coconut.data_field_getters(2)  #33 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #33 (line in Coconut source)

    @_coconut_tco  #40 (line in Coconut source)
    def __contains__(self, x: T.Any) -> bool:  #40 (line in Coconut source)
        return _coconut_tail_call_of(elem)(x, self)  #40 (line in Coconut source)


    def __repr__(self) -> str:  #42 (line in Coconut source)
        return f"Bloom {{ {length(self)} bits }} "  #42 (line in Coconut source)


    def __show__(self) -> str:  #44 (line in Coconut source)
        return repr(self)  #44 (line in Coconut source)


    def __rnf__(self) -> Unit:  #46 (line in Coconut source)
        return ()  #46 (line in Coconut source)


    # Mutable filters:



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('hashes', 'bitArray'))  #46 (line in Coconut source)

_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #52 (line in Coconut source)

@_coconut_tco  #55 (line in Coconut source)
def freeze(mb: MBloom[_coconut_typevar_A_1]) -> IO[Bloom[_coconut_typevar_A_1]]:  #52 (line in Coconut source)
    """
    freeze :: MBloom s a -> ST s (Bloom a)
    """  #55 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: Bloom(mb.hashes, bytes(mb.bits)))  #56 (line in Coconut source)


#: unsafeFreeze :: MBloom s a -> ST s (Bloom a)
#: -- (this copies too, so it's just as safe)
if not TYPE_CHECKING: _coconut_lazy_annotate_def(freeze)  #52 (line in Coconut source)


unsafeFreeze = freeze  #61 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #64 (line in Coconut source)

@_coconut_tco  #67 (line in Coconut source)
def thaw(bloom: Bloom[_coconut_typevar_A_2]) -> IO[MBloom[_coconut_typevar_A_2]]:  #64 (line in Coconut source)
    """
    thaw :: Bloom a -> ST s (MBloom s a)
    """  #67 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: MBloom(bloom.hashes, bytearray(bloom.bitArray)))  #68 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(thaw)  #64 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #71 (line in Coconut source)

@_coconut_tco  #75 (line in Coconut source)
def create(hashes: _coconut.typing.Callable[[_coconut_typevar_A_3], _coconut.typing.Sequence[Hash]], bits: int, body: _coconut.typing.Callable[[MBloom[_coconut_typevar_A_3]], IO[T.Any]]) -> Bloom[_coconut_typevar_A_3]:  #71 (line in Coconut source)
    """
    create :: (a -> [Hash]) -> Int -> (forall s. MBloom s a -> ST s ()) -> Bloom a
    -- a filter that body puts things into
    """  #75 (line in Coconut source)
    return _coconut_tail_call_of((_filled))(body, _M.new(hashes, bits))  #76 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(create)  #71 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #79 (line in Coconut source)

@_coconut_tco  #80 (line in Coconut source)
def _filled(body: _coconut.typing.Callable[[MBloom[_coconut_typevar_A_4]], IO[T.Any]], start: IO[MBloom[_coconut_typevar_A_4]]) -> Bloom[_coconut_typevar_A_4]:  #79 (line in Coconut source)
    mb = unIO(start)  #80 (line in Coconut source)
    unIO(body(mb))  #81 (line in Coconut source)
    return _coconut_tail_call_of(unIO)(freeze(mb))  #82 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_filled)  #79 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #85 (line in Coconut source)

@_coconut_tco  #88 (line in Coconut source)
def modify(body: _coconut.typing.Callable[[MBloom[_coconut_typevar_A_5]], IO[T.Any]], bloom: Bloom[_coconut_typevar_A_5]) -> Bloom[_coconut_typevar_A_5]:  #85 (line in Coconut source)
    """
    modify :: (forall s. MBloom s a -> ST s z) -> Bloom a -> Bloom a
    """  #88 (line in Coconut source)
    return _coconut_tail_call_of((_filled))(body, thaw(bloom))  #89 (line in Coconut source)


# Making filters:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(modify)  #85 (line in Coconut source)


@_coconut_tco  #95 (line in Coconut source)
def empty(hashes: _coconut.typing.Callable[[T.Any], _coconut.typing.Sequence[Hash]], bits: int) -> Bloom[T.Any]:  #95 (line in Coconut source)
    """
    empty :: (a -> [Hash]) -> Int -> Bloom a
    -- the number of bits is rounded up to a power of two
    """  #99 (line in Coconut source)
    return _coconut_tail_call_of(fromList)(hashes, bits, [])  #100 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(empty)  #95 (line in Coconut source)


_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #103 (line in Coconut source)

@_coconut_tco  #106 (line in Coconut source)
def singleton(hashes: _coconut.typing.Callable[[_coconut_typevar_A_6], _coconut.typing.Sequence[Hash]], bits: int, x: _coconut_typevar_A_6) -> Bloom[_coconut_typevar_A_6]:  #103 (line in Coconut source)
    """
    singleton :: (a -> [Hash]) -> Int -> a -> Bloom a
    """  #106 (line in Coconut source)
    return _coconut_tail_call_of(fromList)(hashes, bits, [x,])  #107 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(singleton)  #103 (line in Coconut source)


_coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #110 (line in Coconut source)

@_coconut_tco  #113 (line in Coconut source)
def fromList(hashes: _coconut.typing.Callable[[_coconut_typevar_A_7], _coconut.typing.Sequence[Hash]], bits: int, xs: _coconut.typing.Iterable[_coconut_typevar_A_7]) -> Bloom[_coconut_typevar_A_7]:  #110 (line in Coconut source)
    """
    fromList :: (a -> [Hash]) -> Int -> [a] -> Bloom a
    """  #113 (line in Coconut source)
    return _coconut_tail_call_of(create)(hashes, bits, _coconut_complex_partial(_M._insert_all, {1: xs}, 2, ()))  #114 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromList)  #110 (line in Coconut source)


_coconut_typevar_A_8 = _coconut.typing.TypeVar("_coconut_typevar_A_8", infer_variance=True)  #117 (line in Coconut source)
_coconut_typevar_S_0 = _coconut.typing.TypeVar("_coconut_typevar_S_0", infer_variance=True)  #117 (line in Coconut source)

@_coconut_tco  #126 (line in Coconut source)
def unfold(  #117 (line in Coconut source)
    hashes: _coconut.typing.Callable[[_coconut_typevar_A_8], _coconut.typing.Sequence[Hash]],  #118 (line in Coconut source)
    bits: int,  #119 (line in Coconut source)
    step: _coconut.typing.Callable[[_coconut_typevar_S_0], Maybe[(_coconut.typing.Tuple[_coconut_typevar_A_8, _coconut_typevar_S_0])]],  #120 (line in Coconut source)
    start:  #121 (line in Coconut source)
    _coconut_typevar_S_0) -> Bloom[_coconut_typevar_A_8]:  #122 (line in Coconut source)
    """
    unfold :: (a -> [Hash]) -> Int -> (b -> Maybe (a, b)) -> b -> Bloom a
    -- of what step makes from each state, until it gives Nothing
    """  #126 (line in Coconut source)

    def next_element(s: _coconut_typevar_S_0) -> _coconut.typing.Optional[(_coconut.typing.Tuple[_coconut_typevar_A_8, _coconut_typevar_S_0])]:  #128 (line in Coconut source)
        _coconut_case_match_to_0 = step(s)  #128 (line in Coconut source)
        _coconut_case_match_check_0 = False  # type: _coconut.bool  #129 (line in Coconut source)
        if TYPE_CHECKING:  #129 (line in Coconut source)
            _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #129 (line in Coconut source)
            _coconut_match_set_name_found = _coconut.unmatched  #129 (line in Coconut source)
            found = _coconut.unmatched  #129 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #129 (line in Coconut source)
            _coconut_match_temp_0 = _coconut_match_fields(_coconut_case_match_to_0, Just, 'Just', 1)  # type: _coconut_matched_fields  #129 (line in Coconut source)
            if _coconut_match_temp_0 is not None:  #129 (line in Coconut source)
                _coconut_match_set_name_found = _coconut_match_temp_0[0]  #129 (line in Coconut source)
                _coconut_case_match_check_0 = True  #129 (line in Coconut source)
        if _coconut_case_match_check_0:  #129 (line in Coconut source)
            found = _coconut_match_set_name_found  #129 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #129 (line in Coconut source)
            return found  #129 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #130 (line in Coconut source)
            if TYPE_CHECKING:  #130 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #130 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #130 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_fields(_coconut_case_match_to_0, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #130 (line in Coconut source)
                if _coconut_match_temp_1 is not None:  #130 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #130 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #130 (line in Coconut source)
                return None  #130 (line in Coconut source)

        if _coconut_case_match_check_0 is False:  #128 (line in Coconut source)
            if TYPE_CHECKING:  #128 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #128 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Just, 1)[0] or Just) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #128 (line in Coconut source)
                    _coconut.match_already_handled()  #128 (line in Coconut source)
                else:  #128 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_case_match_to_0)  #128 (line in Coconut source)
                    _coconut.match_unhandled(_coconut_case_match_to_0)  #128 (line in Coconut source)

        raise _coconut_MatchError('def next_element(s: S) -> (A; S)? = match step(s):', _coconut_case_match_to_0)  #128 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(next_element, None, lambda: {"_coconut_typevar_S_0": lambda: _coconut_typevar_S_0, "_coconut": lambda: _coconut, "_coconut_typevar_A_8": lambda: _coconut_typevar_A_8})  #128 (line in Coconut source)


    return _coconut_tail_call_of(fromList)(hashes, bits, _unfold(next_element, start))  #132 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unfold)  #117 (line in Coconut source)


_coconut_typevar_A_9 = _coconut.typing.TypeVar("_coconut_typevar_A_9", infer_variance=True)  #135 (line in Coconut source)

@_coconut_tco  #139 (line in Coconut source)
def insert(x: _coconut_typevar_A_9, bloom: Bloom[_coconut_typevar_A_9]) -> Bloom[_coconut_typevar_A_9]:  #135 (line in Coconut source)
    """
    insert :: a -> Bloom a -> Bloom a
    -- (which copies all of the bits, so insertList is better for more than one)
    """  #139 (line in Coconut source)
    return _coconut_tail_call_of(insertList)([x,], bloom)  #140 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(insert)  #135 (line in Coconut source)


_coconut_typevar_A_10 = _coconut.typing.TypeVar("_coconut_typevar_A_10", infer_variance=True)  #143 (line in Coconut source)

@_coconut_tco  #146 (line in Coconut source)
def insertList(xs: _coconut.typing.Iterable[_coconut_typevar_A_10], bloom: Bloom[_coconut_typevar_A_10]) -> Bloom[_coconut_typevar_A_10]:  #143 (line in Coconut source)
    """
    insertList :: [a] -> Bloom a -> Bloom a
    """  #146 (line in Coconut source)
    return _coconut_tail_call_of(modify)(_coconut_complex_partial(_M._insert_all, {1: xs}, 2, ()), bloom)  #147 (line in Coconut source)


# Looking into them:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(insertList)  #143 (line in Coconut source)


_coconut_typevar_A_11 = _coconut.typing.TypeVar("_coconut_typevar_A_11", infer_variance=True)  #153 (line in Coconut source)

@_coconut_tco  #157 (line in Coconut source)
def elem(x: _coconut_typevar_A_11, bloom: Bloom[_coconut_typevar_A_11]) -> bool:  #153 (line in Coconut source)
    """
    elem :: a -> Bloom a -> Bool
    -- false only if x isn't there. (So is `x in bloom`.)
    """  #157 (line in Coconut source)
    return _coconut_tail_call_of(_M._has)(bloom.hashes, bloom.bitArray, x)  #158 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(elem)  #153 (line in Coconut source)


_coconut_typevar_A_12 = _coconut.typing.TypeVar("_coconut_typevar_A_12", infer_variance=True)  #161 (line in Coconut source)

def notElem(x: _coconut_typevar_A_12, bloom: Bloom[_coconut_typevar_A_12]) -> bool:  #161 (line in Coconut source)
    """
    notElem :: a -> Bloom a -> Bool
    """  #164 (line in Coconut source)
    return not elem(x, bloom)  #165 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(notElem)  #161 (line in Coconut source)


def length(bloom: Bloom[T.Any]) -> int:  #168 (line in Coconut source)
    """
    length :: Bloom a -> Int
    -- how many bits it has
    """  #172 (line in Coconut source)
    return len(bloom.bitArray) * 8  #173 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(length)  #168 (line in Coconut source)


__all__ = [  #176 (line in Coconut source)
    "Hash",  #177 (line in Coconut source)
    "MBloom",  #178 (line in Coconut source)
    "unsafeFreeze",  #179 (line in Coconut source)
    "Bloom",  #180 (line in Coconut source)
    "freeze",  #181 (line in Coconut source)
    "thaw",  #182 (line in Coconut source)
    "create",  #183 (line in Coconut source)
    "modify",  #184 (line in Coconut source)
    "empty",  #185 (line in Coconut source)
    "singleton",  #186 (line in Coconut source)
    "fromList",  #187 (line in Coconut source)
    "unfold",  #188 (line in Coconut source)
    "insert",  #189 (line in Coconut source)
    "insertList",  #190 (line in Coconut source)
    "elem",  #191 (line in Coconut source)
    "notElem",  #192 (line in Coconut source)
    "length"]  #193 (line in Coconut source)
