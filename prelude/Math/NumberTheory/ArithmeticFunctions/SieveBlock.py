#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x7301de72

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../../../prelude-source/Math/NumberTheory/ArithmeticFunctions/SieveBlock.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Math.NumberTheory.ArithmeticFunctions.SieveBlock (from arithmoi): an arithmetic function's values
for many numbers in a row, by a sieve, so without factoring each of them.

    runFunctionOverBlock(carmichaelA, 1, 10)            # (1, 1, 2, 2, 4, 2, 6, 2, 6, 4)
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev75', '39', True)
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



from math import isqrt as _isqrt  #8 (line in Coconut source)
from math import prod as _prod  #8 (line in Coconut source)

from prelude.Data.Vector import Vector  #10 (line in Coconut source)
from prelude.Math.NumberTheory.ArithmeticFunctions.Class import ArithmeticFunction  #11 (line in Coconut source)
from prelude.Math.NumberTheory.ArithmeticFunctions.Moebius import sieveBlockMoebius  # NOQA (re-exported)  #12 (line in Coconut source)
from prelude.Math.NumberTheory.Primes.Internal import primes_between  #13 (line in Coconut source)
from prelude.Math.NumberTheory.Primes.Internal import split_off  #13 (line in Coconut source)
from prelude.Math.NumberTheory.Primes.Types import Prime  #14 (line in Coconut source)
from prelude.base.classes import mappend  #15 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #18 (line in Coconut source)
if TYPE_CHECKING:  #18 (line in Coconut source)
    class _coconut_data_fields_SieveBlockConfig(_coconut.typing.Tuple['_coconut_typevar_A_0', '_coconut.typing.Callable[[Prime[int], int], _coconut_typevar_A_0]', '_coconut.typing.Callable[[_coconut_typevar_A_0, _coconut_typevar_A_0], _coconut_typevar_A_0]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #18 (line in Coconut source)
        __match_args__ = ('sbcEmpty', 'sbcFunctionOnPrimePower', 'sbcAppend')  #18 (line in Coconut source)
        def __new__(cls,  #18 (line in Coconut source)
            sbcEmpty: '_coconut_typevar_A_0',  #19 (line in Coconut source)
            sbcFunctionOnPrimePower: '_coconut.typing.Callable[[Prime[int], int], _coconut_typevar_A_0]',  #20 (line in Coconut source)
            sbcAppend: '_coconut.typing.Callable[[_coconut_typevar_A_0, _coconut_typevar_A_0], _coconut_typevar_A_0]'):  #21 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #18 (line in Coconut source)
        @_coconut.property  #18 (line in Coconut source)
        def sbcEmpty(self) -> '_coconut_typevar_A_0':  #18 (line in Coconut source)
            raise _coconut.NotImplementedError()  #18 (line in Coconut source)
        @_coconut.property  #18 (line in Coconut source)
        def sbcFunctionOnPrimePower(self) -> '_coconut.typing.Callable[[Prime[int], int], _coconut_typevar_A_0]':  #18 (line in Coconut source)
            raise _coconut.NotImplementedError()  #18 (line in Coconut source)
        @_coconut.property  #18 (line in Coconut source)
        def sbcAppend(self) -> '_coconut.typing.Callable[[_coconut_typevar_A_0, _coconut_typevar_A_0], _coconut_typevar_A_0]':  #18 (line in Coconut source)
            raise _coconut.NotImplementedError()  #18 (line in Coconut source)
else:  #18 (line in Coconut source)
    class _coconut_data_fields_SieveBlockConfig(_coconut.NamedTuple("SieveBlockConfig", [("sbcEmpty", '_coconut_typevar_A_0'), ("sbcFunctionOnPrimePower", '_coconut.typing.Callable[[Prime[int], int], _coconut_typevar_A_0]'), ("sbcAppend", '_coconut.typing.Callable[[_coconut_typevar_A_0, _coconut_typevar_A_0], _coconut_typevar_A_0]')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #18 (line in Coconut source)
        __slots__ = ()  #18 (line in Coconut source)
class SieveBlockConfig(_coconut_data_fields_SieveBlockConfig[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_A_0]):  #18 (line in Coconut source)
    """
    data SieveBlockConfig a = SieveBlockConfig
        { sbcEmpty :: a, sbcFunctionOnPrimePower :: Prime Word -> Word -> a, sbcAppend :: a -> a -> a }
    """  #26 (line in Coconut source)


    __slots__ = ()  #18 (line in Coconut source)
    _coconut_is_data = True  #18 (line in Coconut source)
    __match_args__ = ('sbcEmpty', 'sbcFunctionOnPrimePower', 'sbcAppend')  #18 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #18 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #18 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #18 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #18 (line in Coconut source)
    def __eq__(self, other):  #18 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #18 (line in Coconut source)
    def __hash__(self):  #18 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #18 (line in Coconut source)
    if not TYPE_CHECKING:  #18 (line in Coconut source)
        sbcEmpty: _coconut_typevar_A_0  #18 (line in Coconut source)
        sbcFunctionOnPrimePower: _coconut.typing.Callable[[Prime[int], int], _coconut_typevar_A_0]  #18 (line in Coconut source)
        sbcAppend: _coconut.typing.Callable[[_coconut_typevar_A_0, _coconut_typevar_A_0], _coconut_typevar_A_0]  #18 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #18 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #18 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #18 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #18 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #18 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (sbcEmpty, sbcFunctionOnPrimePower, sbcAppend,) = _coconut.data_field_getters(3)  #18 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #18 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('sbcEmpty', 'sbcFunctionOnPrimePower', 'sbcAppend'))  #18 (line in Coconut source)

_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #29 (line in Coconut source)

def multiplicativeSieveBlockConfig(  #29 (line in Coconut source)
    func: _coconut.typing.Callable[[Prime[int], int], _coconut_typevar_A_1]  #30 (line in Coconut source)
    ) -> SieveBlockConfig[_coconut_typevar_A_1]:  #31 (line in Coconut source)
    """
    multiplicativeSieveBlockConfig :: Num a => (Prime Word -> Word -> a) -> SieveBlockConfig a
    """  #34 (line in Coconut source)
    return SieveBlockConfig(1, func, (_coconut.operator.mul))  # type: ignore  #35 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(multiplicativeSieveBlockConfig)  #29 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #38 (line in Coconut source)

def additiveSieveBlockConfig(func: _coconut.typing.Callable[[Prime[int], int], _coconut_typevar_A_2]) -> SieveBlockConfig[_coconut_typevar_A_2]:  #38 (line in Coconut source)
    """
    additiveSieveBlockConfig :: Num a => (Prime Word -> Word -> a) -> SieveBlockConfig a
    """  #41 (line in Coconut source)
    return SieveBlockConfig(0, func, (_coconut.operator.add))  # type: ignore  #42 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(additiveSieveBlockConfig)  #38 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #45 (line in Coconut source)

def sieveBlock(config: SieveBlockConfig[_coconut_typevar_A_3], low: int, size: int) -> Vector[_coconut_typevar_A_3]:  #45 (line in Coconut source)
    """
    sieveBlock :: Vector v a => SieveBlockConfig a -> Word -> Word -> v a
    sieveBlockUnboxed = sieveBlock
    -- the function's values for so many numbers from low, which should be at least 1
    """  #50 (line in Coconut source)
    small = primes_between(2, _isqrt(max(low + size - 1, 0)))  #51 (line in Coconut source)
    # the small primes that divide each number, by its index
    dividing = collectby(  #53 (line in Coconut source)
        (_coconut.operator.itemgetter((0))),  #54 (line in Coconut source)
        ((i, p) for p in small for i in range(-low % p, size, p)),  #55 (line in Coconut source)
        value_func=(_coconut.operator.itemgetter((1))))  #56 (line in Coconut source)

    def powers_of(n: int, primes: _coconut.typing.Sequence[int]) -> _coconut.typing.Iterable[(_coconut.typing.Tuple[int, int])]:  #59 (line in Coconut source)
        """Its small primes' powers, and the large prime that's left, if there is one."""  #60 (line in Coconut source)
        found = [(p, split_off(p, n)[0]) for p in primes] if n else []  #61 (line in Coconut source)
        rest = n // _prod((p**k for p, k in found))  #62 (line in Coconut source)
        return found if rest <= 1 else [*found, (rest, 1)]  #63 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(powers_of, None, lambda: {"int": lambda: int, "_coconut": lambda: _coconut})  #59 (line in Coconut source)


    empty, func, append = config  #65 (line in Coconut source)
    on_power = memoize()(lambda p, k: func(Prime(p), k))  #66 (line in Coconut source)
    return tuple(  #67 (line in Coconut source)
        (reduce(  #68 (line in Coconut source)
            append,  #69 (line in Coconut source)
            (on_power(p, k) for p, k in powers_of(low + i, dividing.get(i, []))),  #70 (line in Coconut source)
            empty)  #71 (line in Coconut source)
        for i in range(size)))  #73 (line in Coconut source)


#: sieveBlockUnboxed :: Unbox a => SieveBlockConfig a -> Word -> Word -> Vector a
if not TYPE_CHECKING: _coconut_lazy_annotate_def(sieveBlock)  #45 (line in Coconut source)


sieveBlockUnboxed = sieveBlock  #78 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #81 (line in Coconut source)

def runFunctionOverBlock(  #81 (line in Coconut source)
    func: ArithmeticFunction[int, _coconut_typevar_A_4],  #82 (line in Coconut source)
    low: int,  #83 (line in Coconut source)
    size: int  #84 (line in Coconut source)
    ) -> Vector[_coconut_typevar_A_4]:  #85 (line in Coconut source)
    """
    runFunctionOverBlock :: ArithmeticFunction Word a -> Word -> Word -> Vector a
    -- func(n) for so many numbers from low, which should be at least 1
    """  #89 (line in Coconut source)
    return tuple(  #90 (line in Coconut source)
        map(  #91 (line in Coconut source)
            func.finish,  #92 (line in Coconut source)
            sieveBlock(SieveBlockConfig(func.empty, func.onFactor, mappend), low, size)))  #93 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runFunctionOverBlock)  #81 (line in Coconut source)


__all__ = [  #98 (line in Coconut source)
    "sieveBlockUnboxed",  #99 (line in Coconut source)
    "sieveBlockMoebius",  #100 (line in Coconut source)
    "SieveBlockConfig",  #101 (line in Coconut source)
    "multiplicativeSieveBlockConfig",  #102 (line in Coconut source)
    "additiveSieveBlockConfig",  #103 (line in Coconut source)
    "sieveBlock",  #104 (line in Coconut source)
    "runFunctionOverBlock"]  #105 (line in Coconut source)
