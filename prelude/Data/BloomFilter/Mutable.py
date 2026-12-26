#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x9f4a2d12

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../../prelude-source/Data/BloomFilter/Mutable.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.BloomFilter.Mutable (from the bloomfilter package): Bloom filters that
change, in IO or ST (see Data.BloomFilter).

    @do
    async def seen_twice(words):
        seen = await new(cheapHashes$(4), 4096)
        ...
        if await elem(word, seen): ...
        await insert(seen, word)
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev75', '39', True)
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
from __coconut__ import *  # pyright: ignore[reportAssignmentType]
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _coconut_except_star, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_SupportsLt, _coconut_SupportsLe, _coconut_SupportsGt, _coconut_SupportsGe, _coconut_StdlibProtocol, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_iterable_types, _coconut_match_take, _coconut_match_rest, _coconut_match_iterators, _coconut_pattern_iterators, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_matched_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_fields_eq, _coconut_fields_hash, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias, _coconut_star_import, _coconut_header_vars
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



if TYPE_CHECKING:  #13 (line in Coconut source)
    import typing as T  #13 (line in Coconut source)
else:  #13 (line in Coconut source)
    try:  #13 (line in Coconut source)
        T = _coconut.typing  #13 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #13 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #13 (line in Coconut source)

from prelude.base.io import IO  #15 (line in Coconut source)
from prelude.base.types import Unit  #16 (line in Coconut source)

#: a 32-bit hash
if TYPE_CHECKING:  #19 (line in Coconut source)
    Hash = _coconut.TypeAliasType("Hash", 'int')  # type: _coconut.typing.TypeAlias  #19 (line in Coconut source)
else:  #19 (line in Coconut source)
    Hash = _coconut_type_alias('Hash', 'int', _coconut.globals())  #19 (line in Coconut source)



_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #22 (line in Coconut source)
class MBloom(_coconut.typing.Generic[_coconut_typevar_A_0]):  #22 (line in Coconut source)
    """
    data MBloom s a
    -- made by new, or by Data.BloomFilter's thaw
    """  #26 (line in Coconut source)
    __slots__ = ("hashes", "bits")  #27 (line in Coconut source)

    def __init__(self, hashes: _coconut.typing.Callable[[_coconut_typevar_A_0], _coconut.typing.Sequence[Hash]], bits: bytearray) -> None:  #29 (line in Coconut source)
        self.hashes = hashes  # NOQA (setting the fields of a new object)  #30 (line in Coconut source)
        self.bits = bits  # NOQA (setting the fields of a new object)  #31 (line in Coconut source)


    def __repr__(self) -> str:  #33 (line in Coconut source)
        return f"MBloom {{ {length(self)} bits }} "  #33 (line in Coconut source)


    def __show__(self) -> str:  #35 (line in Coconut source)
        return repr(self)  #35 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #35 (line in Coconut source)

def _power_of_two(n: int) -> int:  #38 (line in Coconut source)
    """The least power of two that's no less than n."""  #39 (line in Coconut source)
    return 1 << (n - 1).bit_length()  #40 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_power_of_two)  #38 (line in Coconut source)


def _places(hashes: _coconut.typing.Callable[[T.Any], _coconut.typing.Sequence[Hash]], bits: _coconut.typing.Union[bytes, bytearray], x: T.Any) -> _coconut.typing.Iterable[int]:  #43 (line in Coconut source)
    """The bits that belong to x."""  #44 (line in Coconut source)
    mask = len(bits) * 8 - 1  #45 (line in Coconut source)
    return (h & mask for h in hashes(x))  #46 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_places)  #43 (line in Coconut source)


def _has(hashes: _coconut.typing.Callable[[T.Any], _coconut.typing.Sequence[Hash]], bits: _coconut.typing.Union[bytes, bytearray], x: T.Any) -> bool:  #49 (line in Coconut source)
    return all((bits[i >> 3] >> (i & 7) & 1 for i in _places(hashes, bits, x)))  #50 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_has)  #49 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #53 (line in Coconut source)

@_coconut_tco  #54 (line in Coconut source)
def _insert_all(mb: MBloom[_coconut_typevar_A_1], xs: _coconut.typing.Iterable[_coconut_typevar_A_1]) -> IO[Unit]:  #53 (line in Coconut source)
    def set_bit(i: int) -> None:  #54 (line in Coconut source)
        mb.bits[i >> 3] |= 1 << (i & 7)  # NOQA (a mutable filter)  #55 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(set_bit, None, lambda: {"int": lambda: int})  #54 (line in Coconut source)


    return _coconut_tail_call_of(IO)(  #57 (line in Coconut source)
        lambda: (const(()))((consume)(  #60 (line in Coconut source)
        (map)(  #58 (line in Coconut source)
            set_bit,  #59 (line in Coconut source)
        (flatten)((map)(lambda x: _places(mb.hashes, mb.bits, x), xs))))))  #58 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_insert_all)  #53 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #64 (line in Coconut source)

@_coconut_tco  #69 (line in Coconut source)
def new(hashes: _coconut.typing.Callable[[_coconut_typevar_A_2], _coconut.typing.Sequence[Hash]], bits: int) -> IO[MBloom[_coconut_typevar_A_2]]:  #64 (line in Coconut source)
    """
    new :: (a -> [Hash]) -> Int -> ST s (MBloom s a)
    -- an empty filter. The number of bits is rounded up to a power of two (and
    --  there are at least 64)
    """  #69 (line in Coconut source)
    size = max(64, _power_of_two(max(1, min(bits, 2**32))))  #70 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: MBloom(hashes, bytearray(size // 8)))  #71 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(new)  #64 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #74 (line in Coconut source)

@_coconut_tco  #77 (line in Coconut source)
def insert(mb: MBloom[_coconut_typevar_A_3], x: _coconut_typevar_A_3) -> IO[Unit]:  #74 (line in Coconut source)
    """
    insert :: MBloom s a -> a -> ST s ()
    """  #77 (line in Coconut source)
    return _coconut_tail_call_of(_insert_all)(mb, [x,])  #78 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(insert)  #74 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #81 (line in Coconut source)

@_coconut_tco  #84 (line in Coconut source)
def elem(x: _coconut_typevar_A_4, mb: MBloom[_coconut_typevar_A_4]) -> IO[bool]:  #81 (line in Coconut source)
    """
    elem :: a -> MBloom s a -> ST s Bool
    """  #84 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _has(mb.hashes, mb.bits, x))  #85 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(elem)  #81 (line in Coconut source)


def length(mb: MBloom[T.Any]) -> int:  #88 (line in Coconut source)
    """
    length :: MBloom s a -> Int
    -- how many bits it has
    """  #92 (line in Coconut source)
    return len(mb.bits) * 8  #93 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(length)  #88 (line in Coconut source)


def bitArray(mb: MBloom[T.Any]) -> bytearray:  #96 (line in Coconut source)
    """
    bitArray :: MBloom s a -> STUArray s Int Hash
    """  #99 (line in Coconut source)
    return mb.bits  #100 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(bitArray)  #96 (line in Coconut source)


__all__ = [  #103 (line in Coconut source)
    "Hash",  #104 (line in Coconut source)
    "MBloom",  #105 (line in Coconut source)
    "new",  #106 (line in Coconut source)
    "insert",  #107 (line in Coconut source)
    "elem",  #108 (line in Coconut source)
    "length",  #109 (line in Coconut source)
    "bitArray"]  #110 (line in Coconut source)
