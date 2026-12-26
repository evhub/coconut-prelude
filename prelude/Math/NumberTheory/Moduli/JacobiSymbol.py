#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xac9c0658

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../../../prelude-source/Math/NumberTheory/Moduli/JacobiSymbol.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
The Jacobi symbol, for Math.NumberTheory.Moduli.Sqrt.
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




from prelude.base.deriving import deriving  #6 (line in Coconut source)
from prelude.base.deriving import Ord  #6 (line in Coconut source)
from prelude.base.deriving import Read  #6 (line in Coconut source)
from prelude.base.types import error  #7 (line in Coconut source)
from prelude.Math.NumberTheory.Primes.Internal import jacobi_int  #8 (line in Coconut source)


@deriving(Ord, Read)  #11 (line in Coconut source)
@_coconut.class_named(_coconut_py_str('JacobiSymbol'))  #12 (line in Coconut source)
class _coconut_union_JacobiSymbol(_coconut.union_base):  #12 (line in Coconut source)
    """
    data JacobiSymbol = MinusOne | Zero | One
    -- a Semigroup, which multiplies them
    """  #16 (line in Coconut source)
    __slots__ = ()  #12 (line in Coconut source)
    if TYPE_CHECKING:  #12 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[MinusOne], _coconut.typing.Type[Zero], _coconut.typing.Type[One]], ...]]'  #12 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_JacobiSymbol]]'  #12 (line in Coconut source)
    else:  #12 (line in Coconut source)
        _coconut_union_variants = ('MinusOne', 'Zero', 'One')  #12 (line in Coconut source)

    @_coconut_tco  #24 (line in Coconut source)
    def __mappend__(self: JacobiSymbol, other: JacobiSymbol) -> JacobiSymbol:  # pyright: ignore[reportGeneralTypeIssues]  #24 (line in Coconut source)
        return _coconut_tail_call_of(_symbol)(  #24 (line in Coconut source)
            symbolToNum(self) * symbolToNum(other))  #25 (line in Coconut source)


    @_coconut_tco  #28 (line in Coconut source)
    def __stimes__(self: JacobiSymbol, n: int) -> JacobiSymbol:  # pyright: ignore[reportGeneralTypeIssues]  #28 (line in Coconut source)
        return _coconut_tail_call_of(_symbol)(symbolToNum(self)**n)  #28 (line in Coconut source)


    @staticmethod  #30 (line in Coconut source)
    def __mempty__() -> JacobiSymbol:  #31 (line in Coconut source)
        return One()  #31 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #12 (line in Coconut source)
class MinusOne(_coconut_union_JacobiSymbol, _coconut.collections.namedtuple("MinusOne", ()), _coconut.union_variant):  #17 (line in Coconut source)
    __slots__ = ()  #17 (line in Coconut source)
    _coconut_is_data = True  #17 (line in Coconut source)
    __match_args__ = ()  #17 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #17 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #17 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #17 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #17 (line in Coconut source)
    def __eq__(self, other):  #17 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #17 (line in Coconut source)
    def __hash__(self):  #17 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #17 (line in Coconut source)
    if not TYPE_CHECKING:  #17 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #17 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #17 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #17 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #17 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #17 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #17 (line in Coconut source)


class Zero(_coconut_union_JacobiSymbol, _coconut.collections.namedtuple("Zero", ()), _coconut.union_variant):  #19 (line in Coconut source)
    __slots__ = ()  #19 (line in Coconut source)
    _coconut_is_data = True  #19 (line in Coconut source)
    __match_args__ = ()  #19 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #19 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #19 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #19 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #19 (line in Coconut source)
    def __eq__(self, other):  #19 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #19 (line in Coconut source)
    def __hash__(self):  #19 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #19 (line in Coconut source)
    if not TYPE_CHECKING:  #19 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #19 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #19 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #19 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #19 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #19 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #19 (line in Coconut source)


class One(_coconut_union_JacobiSymbol, _coconut.collections.namedtuple("One", ()), _coconut.union_variant):  #21 (line in Coconut source)
    __slots__ = ()  #21 (line in Coconut source)
    _coconut_is_data = True  #21 (line in Coconut source)
    __match_args__ = ()  #21 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #21 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #21 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #21 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #21 (line in Coconut source)
    def __eq__(self, other):  #21 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #21 (line in Coconut source)
    def __hash__(self):  #21 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #21 (line in Coconut source)
    if not TYPE_CHECKING:  #21 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #21 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #21 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #21 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #21 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #21 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #21 (line in Coconut source)


if TYPE_CHECKING:  #12 (line in Coconut source)
    JacobiSymbol = MinusOne | Zero | One  #12 (line in Coconut source)
else:  #12 (line in Coconut source)
    _coconut_union_JacobiSymbol.__union_variants__ = (MinusOne, Zero, One)  #12 (line in Coconut source)
    _coconut_union_JacobiSymbol.__union__ = _coconut_union_JacobiSymbol  #12 (line in Coconut source)
    JacobiSymbol = _coconut_union_JacobiSymbol  #12 (line in Coconut source)

def _symbol(n: int) -> JacobiSymbol:  #34 (line in Coconut source)
    return (Zero(), One(), MinusOne())[n]  #34 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_symbol)  #34 (line in Coconut source)


if TYPE_CHECKING:  #37 (line in Coconut source)
    def symbolToNum(symbol: JacobiSymbol) -> int:  #37 (line in Coconut source)
        """
    symbolToNum :: Num a => JacobiSymbol -> a
    -- 0, 1, or -1
    """  #37 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #37 (line in Coconut source)
            if _coconut.isinstance(symbol, Zero) or _coconut.isinstance(symbol, One) or _coconut.isinstance(symbol, MinusOne):  #37 (line in Coconut source)
                pass  #37 (line in Coconut source)
            else:  #37 (line in Coconut source)
                _coconut.match_must_be_total(symbol)  #37 (line in Coconut source)
        if _coconut.isinstance(symbol, Zero):  #43 (line in Coconut source)
            return 0  #43 (line in Coconut source)
        if _coconut.isinstance(symbol, One):  #44 (line in Coconut source)
            return 1  #44 (line in Coconut source)
        if _coconut.isinstance(symbol, MinusOne):  #45 (line in Coconut source)
            return -1  #45 (line in Coconut source)


        raise _coconut.NotImplementedError  #37 (line in Coconut source)
else:  #37 (line in Coconut source)
    @_coconut_match_params('1 symbol', {"symbol": 'JacobiSymbol', "return": 'int'})  #37 (line in Coconut source)
    def symbolToNum(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #37 (line in Coconut source)
        """
    symbolToNum :: Num a => JacobiSymbol -> a
    -- 0, 1, or -1
    """  #37 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #37 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #37 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #37 (line in Coconut source)
        if not _coconut_match_check_0:  #43 (line in Coconut source)
            if _coconut_match_args_len == 1:  #43 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #43 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, Zero):  #43 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_data_fields(_coconut_match_temp_0, Zero, 'Zero', 0)  #43 (line in Coconut source)
                    if _coconut_match_temp_1 is not None:  #43 (line in Coconut source)
                        if not _coconut_match_kwargs:  #43 (line in Coconut source)
                            _coconut_match_check_0 = True  #43 (line in Coconut source)
            if _coconut_match_check_0:  #43 (line in Coconut source)

                return 0  #43 (line in Coconut source)

        if not _coconut_match_check_0:  #44 (line in Coconut source)
            if _coconut_match_args_len == 1:  #44 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0]  #44 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_2, One):  #44 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_data_fields(_coconut_match_temp_2, One, 'One', 0)  #44 (line in Coconut source)
                    if _coconut_match_temp_3 is not None:  #44 (line in Coconut source)
                        if not _coconut_match_kwargs:  #44 (line in Coconut source)
                            _coconut_match_check_0 = True  #44 (line in Coconut source)
            if _coconut_match_check_0:  #44 (line in Coconut source)

                return 1  #44 (line in Coconut source)

        if not _coconut_match_check_0:  #45 (line in Coconut source)
            if _coconut_match_args_len == 1:  #45 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0]  #45 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_4, MinusOne):  #45 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_data_fields(_coconut_match_temp_4, MinusOne, 'MinusOne', 0)  #45 (line in Coconut source)
                    if _coconut_match_temp_5 is not None:  #45 (line in Coconut source)
                        if not _coconut_match_kwargs:  #45 (line in Coconut source)
                            _coconut_match_check_0 = True  #45 (line in Coconut source)
            if _coconut_match_check_0:  #45 (line in Coconut source)

                return -1  #45 (line in Coconut source)



        if _coconut_match_check_0 is False:  #37 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def symbolToNum', _coconut_match_args, _coconut_match_kwargs)  #37 (line in Coconut source)




if TYPE_CHECKING:  #48 (line in Coconut source)
    @_coconut_tco  #48 (line in Coconut source)
    def jacobi(a: int, b: int) -> JacobiSymbol:  #48 (line in Coconut source)
        """
    jacobi :: (Integral a, Bits a) => a -> a -> JacobiSymbol
    -- jacobi(a, b), for an odd positive b: if b is prime, whether a is a square by that modulus
    --  (One), or isn't (MinusOne), or is a multiple of it (Zero)
    """  #48 (line in Coconut source)

        if b < 0:  #55 (line in Coconut source)
            return error("Math.NumberTheory.Moduli.jacobi: negative denominator")  #55 (line in Coconut source)
        if b % 2 == 0:  #56 (line in Coconut source)
            return error("Math.NumberTheory.Moduli.jacobi: even denominator")  #56 (line in Coconut source)
        return _symbol(jacobi_int(a, b))  #57 (line in Coconut source)


else:  #48 (line in Coconut source)
    @_coconut_tco  #48 (line in Coconut source)
    @_coconut_match_params('0 a, b', {"a": 'int', "b": 'int', "return": 'JacobiSymbol'})  #48 (line in Coconut source)
    def jacobi(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #48 (line in Coconut source)
        """
    jacobi :: (Integral a, Bits a) => a -> a -> JacobiSymbol
    -- jacobi(a, b), for an odd positive b: if b is prime, whether a is a square by that modulus
    --  (One), or isn't (MinusOne), or is a multiple of it (Zero)
    """  #48 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #48 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #48 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #48 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #48 (line in Coconut source)
        if not _coconut_match_check_1:  #55 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #55 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("b" in _coconut_match_kwargs)):  #55 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("b")  #55 (line in Coconut source)
                _coconut_match_set_name_b = _coconut_match_temp_6  #55 (line in Coconut source)
                if not _coconut_match_kwargs:  #55 (line in Coconut source)
                    _coconut_match_check_1 = True  #55 (line in Coconut source)
            if _coconut_match_check_1:  #55 (line in Coconut source)
                b = _coconut_match_set_name_b  #55 (line in Coconut source)
                if b < 0:  #55 (line in Coconut source)

                    return _coconut_tail_call_of(error)("Math.NumberTheory.Moduli.jacobi: negative denominator")  #55 (line in Coconut source)
                else:  #55 (line in Coconut source)
                    _coconut_match_check_1 = False  #55 (line in Coconut source)

        if not _coconut_match_check_1:  #56 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #56 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("b" in _coconut_match_kwargs)):  #56 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("b")  #56 (line in Coconut source)
                _coconut_match_set_name_b = _coconut_match_temp_7  #56 (line in Coconut source)
                if not _coconut_match_kwargs:  #56 (line in Coconut source)
                    _coconut_match_check_1 = True  #56 (line in Coconut source)
            if _coconut_match_check_1:  #56 (line in Coconut source)
                b = _coconut_match_set_name_b  #56 (line in Coconut source)
                if b % 2 == 0:  #56 (line in Coconut source)

                    return _coconut_tail_call_of(error)("Math.NumberTheory.Moduli.jacobi: even denominator")  #56 (line in Coconut source)
                else:  #56 (line in Coconut source)
                    _coconut_match_check_1 = False  #56 (line in Coconut source)

        if not _coconut_match_check_1:  #57 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #57 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("a" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("b" in _coconut_match_kwargs)):  #57 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("a")  #57 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("b")  #57 (line in Coconut source)
                _coconut_match_set_name_a = _coconut_match_temp_8  #57 (line in Coconut source)
                _coconut_match_set_name_b = _coconut_match_temp_9  #57 (line in Coconut source)
                if not _coconut_match_kwargs:  #57 (line in Coconut source)
                    _coconut_match_check_1 = True  #57 (line in Coconut source)
            if _coconut_match_check_1:  #57 (line in Coconut source)
                a = _coconut_match_set_name_a  #57 (line in Coconut source)
                b = _coconut_match_set_name_b  #57 (line in Coconut source)

                return _coconut_tail_call_of(_symbol)(jacobi_int(a, b))  #57 (line in Coconut source)



        if _coconut_match_check_1 is False:  #48 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def jacobi', _coconut_match_args, _coconut_match_kwargs)  #48 (line in Coconut source)




__all__ = [  #60 (line in Coconut source)
    "JacobiSymbol",  #61 (line in Coconut source)
    "MinusOne",  #62 (line in Coconut source)
    "Zero",  #63 (line in Coconut source)
    "One",  #64 (line in Coconut source)
    "symbolToNum",  #65 (line in Coconut source)
    "jacobi"]  #66 (line in Coconut source)
