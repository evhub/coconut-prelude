#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x1ef3bbe1

# Compiled with Coconut version 3.4.0-post_dev142
# This file was compiled from ../../../../prelude-source/Math/NumberTheory/ArithmeticFunctions/Class.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Math.NumberTheory.ArithmeticFunctions.Class (from arithmoi): functions of a number's factors.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev142', '39', True)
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



if TYPE_CHECKING:  #5 (line in Coconut source)
    import typing as T  #5 (line in Coconut source)
else:  #5 (line in Coconut source)
    try:  #5 (line in Coconut source)
        T = _coconut.typing  #5 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #5 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #5 (line in Coconut source)

from prelude.Math.NumberTheory.Primes.Types import factorise  #7 (line in Coconut source)
from prelude.Math.NumberTheory.Primes.Types import Prime  #7 (line in Coconut source)
from prelude.base.classes import mappend  #8 (line in Coconut source)
from prelude.base.num import acos  #9 (line in Coconut source)
from prelude.base.num import acosh  #9 (line in Coconut source)
from prelude.base.num import asin  #9 (line in Coconut source)
from prelude.base.num import asinh  #9 (line in Coconut source)
from prelude.base.num import atan  #9 (line in Coconut source)
from prelude.base.num import atanh  #9 (line in Coconut source)
from prelude.base.num import cos  #9 (line in Coconut source)
from prelude.base.num import cosh  #9 (line in Coconut source)
from prelude.base.num import exp  #9 (line in Coconut source)
from prelude.base.num import FloatingNumber  #9 (line in Coconut source)
from prelude.base.num import log  #9 (line in Coconut source)
from prelude.base.num import signum  #9 (line in Coconut source)
from prelude.base.num import sin  #9 (line in Coconut source)
from prelude.base.num import sinh  #9 (line in Coconut source)


_coconut_typevar_N_0 = _coconut.typing.TypeVar("_coconut_typevar_N_0", infer_variance=True)  #27 (line in Coconut source)
_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #27 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #43 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #52 (line in Coconut source)
if TYPE_CHECKING:  #27 (line in Coconut source)
    class _coconut_data_fields_ArithmeticFunction(_coconut.data_ops, _coconut.typing.Tuple['_coconut.typing.Callable[[Prime[_coconut_typevar_N_0], int], T.Any]', '_coconut.typing.Callable[[T.Any], _coconut_typevar_A_0]', 'T.Any'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_N_0, _coconut_typevar_A_0]):  #27 (line in Coconut source)
        __match_args__ = ('onFactor', 'finish', 'empty')  #27 (line in Coconut source)
        def __new__(cls,  #27 (line in Coconut source)
            onFactor: '_coconut.typing.Callable[[Prime[_coconut_typevar_N_0], int], T.Any]',  #28 (line in Coconut source)
            finish: '_coconut.typing.Callable[[T.Any], _coconut_typevar_A_0]',  #29 (line in Coconut source)
            empty: 'T.Any'):  #30 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #27 (line in Coconut source)
        @_coconut.property  #27 (line in Coconut source)
        def onFactor(self) -> '_coconut.typing.Callable[[Prime[_coconut_typevar_N_0], int], T.Any]':  #27 (line in Coconut source)
            raise _coconut.NotImplementedError()  #27 (line in Coconut source)
        @_coconut.property  #27 (line in Coconut source)
        def finish(self) -> '_coconut.typing.Callable[[T.Any], _coconut_typevar_A_0]':  #27 (line in Coconut source)
            raise _coconut.NotImplementedError()  #27 (line in Coconut source)
        @_coconut.property  #27 (line in Coconut source)
        def empty(self) -> 'T.Any':  #27 (line in Coconut source)
            raise _coconut.NotImplementedError()  #27 (line in Coconut source)
else:  #27 (line in Coconut source)
    class _coconut_data_fields_ArithmeticFunction(_coconut.NamedTuple("ArithmeticFunction", [("onFactor", '_coconut.typing.Callable[[Prime[_coconut_typevar_N_0], int], T.Any]'), ("finish", '_coconut.typing.Callable[[T.Any], _coconut_typevar_A_0]'), ("empty", 'T.Any')]), _coconut.typing.Generic[_coconut_typevar_N_0, _coconut_typevar_A_0]):  #27 (line in Coconut source)
        __slots__ = ()  #27 (line in Coconut source)
class ArithmeticFunction(_coconut_data_fields_ArithmeticFunction[_coconut_typevar_N_0, _coconut_typevar_A_0],  #27 (line in Coconut source)
    FloatingNumber, _coconut.typing.Generic[_coconut_typevar_N_0, _coconut_typevar_A_0]):  #31 (line in Coconut source)
    """
    data ArithmeticFunction n a where
        ArithmeticFunction :: Monoid m => (Prime n -> Word -> m) -> (m -> a) -> ArithmeticFunction n a
    -- a function of a number that's worked out from each prime power it's the product of. In
    --  Haskell, m is known from the type; here, its mempty is the last argument.

    Arithmetic on them (tauA + 2 * sigmaA(1)) gives a function that does it to their results, and
    factors a number only once; so does lift, with liftA2 or liftF2.
    """  #40 (line in Coconut source)
    __slots__ = ()  #27 (line in Coconut source)
    _coconut_is_data = True  #27 (line in Coconut source)
    __match_args__ = ('onFactor', 'finish', 'empty')  #27 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #27 (line in Coconut source)
    def __eq__(self, other):  #27 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #27 (line in Coconut source)
    def __hash__(self):  #27 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #27 (line in Coconut source)
    if not TYPE_CHECKING:  #27 (line in Coconut source)
        onFactor: _coconut.typing.Callable[[Prime[_coconut_typevar_N_0], int], T.Any]  #27 (line in Coconut source)
        finish: _coconut.typing.Callable[[T.Any], _coconut_typevar_A_0]  #27 (line in Coconut source)
        empty: T.Any  #27 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #27 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #27 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #27 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #27 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #27 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #27 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (onFactor, finish, empty,) = _coconut.data_field_getters(3)  #27 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #27 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #27 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #27 (line in Coconut source)
        __iter_getitem__ = None  #27 (line in Coconut source)

    @_coconut_tco  #41 (line in Coconut source)
    def __call__(self, n: _coconut_typevar_N_0) -> _coconut_typevar_A_0:  #41 (line in Coconut source)
        return _coconut_tail_call_of(runFunction)(self, n)  #41 (line in Coconut source)


    def __fmap__(  #43 (line in Coconut source)
        self, func: _coconut.typing.Callable[[_coconut_typevar_A_0], _coconut_typevar_B_0], /) -> ArithmeticFunction[_coconut_typevar_N_0, _coconut_typevar_B_0]:  #48 (line in Coconut source)
        return ArithmeticFunction(  #47 (line in Coconut source)
            self.onFactor, _coconut_base_compose(self.finish, (func, 0, False)), self.empty)  #48 (line in Coconut source)


    @staticmethod  #51 (line in Coconut source)
    def __pure__(x: _coconut_typevar_B_1) -> ArithmeticFunction[T.Any, _coconut_typevar_B_1]:  #52 (line in Coconut source)
        return ArithmeticFunction(  #52 (line in Coconut source)
            const(()), const(x), ())  #53 (line in Coconut source)


    @_coconut_tco  #56 (line in Coconut source)
    def __ap__(  #56 (line in Coconut source)
        self,  #57 (line in Coconut source)
        other: ArithmeticFunction[_coconut_typevar_N_0, T.Any]  #58 (line in Coconut source)
        ) -> ArithmeticFunction[_coconut_typevar_N_0, T.Any]:  #59 (line in Coconut source)
        return _coconut_tail_call_of(_both)(lambda f, x: f(x), self, other)  # type: ignore  #60 (line in Coconut source)


    @_coconut_tco  #62 (line in Coconut source)
    def __mappend__(  #62 (line in Coconut source)
        self,  #63 (line in Coconut source)
        other: ArithmeticFunction[T.Any, T.Any]  #64 (line in Coconut source)
        ) -> ArithmeticFunction[_coconut_typevar_N_0, _coconut_typevar_A_0]:  #65 (line in Coconut source)
        return _coconut_tail_call_of(_both)(mappend, self, other)  #66 (line in Coconut source)


    @_coconut_tco  # type: ignore[override]  #68 (line in Coconut source)
    def __add__(self, other: T.Any) -> T.Any:  # type: ignore[override]  #68 (line in Coconut source)
        return _coconut_tail_call_of(_both)((_coconut.operator.add), self, other)  # type: ignore[override]  #68 (line in Coconut source)


    @_coconut_tco  #70 (line in Coconut source)
    def __radd__(self, other: T.Any) -> T.Any:  #70 (line in Coconut source)
        return _coconut_tail_call_of(_both)((_coconut.operator.add), other, self)  #70 (line in Coconut source)


    @_coconut_tco  #72 (line in Coconut source)
    def __sub__(self, other: T.Any) -> T.Any:  #72 (line in Coconut source)
        return _coconut_tail_call_of(_both)((_coconut_minus), self, other)  #72 (line in Coconut source)


    @_coconut_tco  #74 (line in Coconut source)
    def __rsub__(self, other: T.Any) -> T.Any:  #74 (line in Coconut source)
        return _coconut_tail_call_of(_both)((_coconut_minus), other, self)  #74 (line in Coconut source)


    @_coconut_tco  # type: ignore[override]  #76 (line in Coconut source)
    def __mul__(self, other: T.Any) -> T.Any:  # type: ignore[override]  #76 (line in Coconut source)
        return _coconut_tail_call_of(_both)((_coconut.operator.mul), self, other)  # type: ignore[override]  #76 (line in Coconut source)


    @_coconut_tco  # type: ignore[override]  #78 (line in Coconut source)
    def __rmul__(self, other: T.Any) -> T.Any:  # type: ignore[override]  #78 (line in Coconut source)
        return _coconut_tail_call_of(_both)((_coconut.operator.mul), other, self)  # type: ignore[override]  #78 (line in Coconut source)


    @_coconut_tco  #80 (line in Coconut source)
    def __truediv__(self, other: T.Any) -> T.Any:  #80 (line in Coconut source)
        return _coconut_tail_call_of(_both)((_coconut.operator.truediv), self, other)  #80 (line in Coconut source)


    @_coconut_tco  #82 (line in Coconut source)
    def __rtruediv__(self, other: T.Any) -> T.Any:  #82 (line in Coconut source)
        return _coconut_tail_call_of(_both)((_coconut.operator.truediv), other, self)  #82 (line in Coconut source)


    @_coconut_tco  #84 (line in Coconut source)
    def __pow__(self, other: T.Any) -> T.Any:  #84 (line in Coconut source)
        return _coconut_tail_call_of(_both)((_coconut.operator.pow), self, other)  #84 (line in Coconut source)


    @_coconut_tco  #86 (line in Coconut source)
    def __rpow__(self, other: T.Any) -> T.Any:  #86 (line in Coconut source)
        return _coconut_tail_call_of(_both)((_coconut.operator.pow), other, self)  #86 (line in Coconut source)


    @_coconut_tco  # type: ignore  #88 (line in Coconut source)
    def __neg__(self) -> T.Any:  # type: ignore  #88 (line in Coconut source)
        return _coconut_tail_call_of(self.__fmap__)((_coconut_minus))  # type: ignore  #88 (line in Coconut source)


    @_coconut_tco  # type: ignore  #90 (line in Coconut source)
    def __abs__(self) -> T.Any:  # type: ignore  #90 (line in Coconut source)
        return _coconut_tail_call_of(self.__fmap__)(abs)  # type: ignore  #90 (line in Coconut source)


    @_coconut_tco  # type: ignore  #92 (line in Coconut source)
    def __signum__(self) -> T.Any:  # type: ignore  #92 (line in Coconut source)
        return _coconut_tail_call_of(self.__fmap__)(signum)  # type: ignore  #92 (line in Coconut source)


    @_coconut_tco  # type: ignore  #94 (line in Coconut source)
    def __exp__(self) -> T.Any:  # type: ignore  #94 (line in Coconut source)
        return _coconut_tail_call_of(self.__fmap__)(exp)  # type: ignore  #94 (line in Coconut source)


    @_coconut_tco  # type: ignore  #96 (line in Coconut source)
    def __log__(self) -> T.Any:  # type: ignore  #96 (line in Coconut source)
        return _coconut_tail_call_of(self.__fmap__)(log)  # type: ignore  #96 (line in Coconut source)


    @_coconut_tco  # type: ignore  #98 (line in Coconut source)
    def __sin__(self) -> T.Any:  # type: ignore  #98 (line in Coconut source)
        return _coconut_tail_call_of(self.__fmap__)(sin)  # type: ignore  #98 (line in Coconut source)


    @_coconut_tco  # type: ignore  #100 (line in Coconut source)
    def __cos__(self) -> T.Any:  # type: ignore  #100 (line in Coconut source)
        return _coconut_tail_call_of(self.__fmap__)(cos)  # type: ignore  #100 (line in Coconut source)


    @_coconut_tco  # type: ignore  #102 (line in Coconut source)
    def __asin__(self) -> T.Any:  # type: ignore  #102 (line in Coconut source)
        return _coconut_tail_call_of(self.__fmap__)(asin)  # type: ignore  #102 (line in Coconut source)


    @_coconut_tco  # type: ignore  #104 (line in Coconut source)
    def __acos__(self) -> T.Any:  # type: ignore  #104 (line in Coconut source)
        return _coconut_tail_call_of(self.__fmap__)(acos)  # type: ignore  #104 (line in Coconut source)


    @_coconut_tco  # type: ignore  #106 (line in Coconut source)
    def __atan__(self) -> T.Any:  # type: ignore  #106 (line in Coconut source)
        return _coconut_tail_call_of(self.__fmap__)(atan)  # type: ignore  #106 (line in Coconut source)


    @_coconut_tco  # type: ignore  #108 (line in Coconut source)
    def __sinh__(self) -> T.Any:  # type: ignore  #108 (line in Coconut source)
        return _coconut_tail_call_of(self.__fmap__)(sinh)  # type: ignore  #108 (line in Coconut source)


    @_coconut_tco  # type: ignore  #110 (line in Coconut source)
    def __cosh__(self) -> T.Any:  # type: ignore  #110 (line in Coconut source)
        return _coconut_tail_call_of(self.__fmap__)(cosh)  # type: ignore  #110 (line in Coconut source)


    @_coconut_tco  # type: ignore  #112 (line in Coconut source)
    def __asinh__(self) -> T.Any:  # type: ignore  #112 (line in Coconut source)
        return _coconut_tail_call_of(self.__fmap__)(asinh)  # type: ignore  #112 (line in Coconut source)


    @_coconut_tco  # type: ignore  #114 (line in Coconut source)
    def __acosh__(self) -> T.Any:  # type: ignore  #114 (line in Coconut source)
        return _coconut_tail_call_of(self.__fmap__)(acosh)  # type: ignore  #114 (line in Coconut source)


    @_coconut_tco  # type: ignore  #116 (line in Coconut source)
    def __atanh__(self) -> T.Any:  # type: ignore  #116 (line in Coconut source)
        return _coconut_tail_call_of(self.__fmap__)(atanh)  # type: ignore  #116 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('onFactor', 'finish', 'empty'))  # type: ignore  #116 (line in Coconut source)

def _both(  #119 (line in Coconut source)
    op: _coconut.typing.Callable[[T.Any, T.Any], T.Any],  #120 (line in Coconut source)
    x: T.Any,  #121 (line in Coconut source)
    y: T.Any  #122 (line in Coconut source)
    ) -> ArithmeticFunction[T.Any, T.Any]:  #123 (line in Coconut source)
    """op of two functions' results, either of which can be an ordinary value."""  #124 (line in Coconut source)
    _coconut_where_f_0, _coconut_where_g_0 = (  #130 (line in Coconut source)
        z if (_coconut.isinstance)(z, ArithmeticFunction) else ArithmeticFunction.__pure__(z)  #131 (line in Coconut source)
        for z in (x, y))  #132 (line in Coconut source)


    if TYPE_CHECKING:  #125 (line in Coconut source)
        _coconut_lambda_0 = (lambda _coconut_lambda_arg_0: ([(op(_coconut_where_f_0.finish(a), _coconut_where_g_0.finish(b))) for [a, b] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #127 (line in Coconut source)
    else:  #125 (line in Coconut source)
        @_coconut_tco  #125 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #125 (line in Coconut source)
        def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #125 (line in Coconut source)
            if TYPE_CHECKING:  #125 (line in Coconut source)
                _coconut_match_set_name_a = _coconut.unmatched  #125 (line in Coconut source)
                _coconut_match_set_name_b = _coconut.unmatched  #125 (line in Coconut source)
                a = _coconut.unmatched  #127 (line in Coconut source)
                b = _coconut.unmatched  #127 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #127 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #125 (line in Coconut source)
            if not (_coconut_match_args_len == 1):  #125 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((a, b))', _coconut_match_args, _coconut_match_kwargs)  #125 (line in Coconut source)
            _coconut_match_temp_0 = _coconut_match_args[0]  #125 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list) or _coconut.isinstance(_coconut_match_temp_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_0) == 2)):  #125 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((a, b))', _coconut_match_args, _coconut_match_kwargs)  #125 (line in Coconut source)
            _coconut_match_set_name_a = _coconut_match_temp_0[0]  #125 (line in Coconut source)
            _coconut_match_set_name_b = _coconut_match_temp_0[1]  #125 (line in Coconut source)
            if _coconut_match_kwargs:  #125 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((a, b))', _coconut_match_args, _coconut_match_kwargs)  #125 (line in Coconut source)
            a = _coconut_match_set_name_a  #125 (line in Coconut source)
            b = _coconut_match_set_name_b  #125 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_0, _coconut.str_like_types)):  #125 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((a, b))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #125 (line in Coconut source)
            return _coconut_tail_call_of(op)(_coconut_where_f_0.finish(a), _coconut_where_g_0.finish(b))  #127 (line in Coconut source)

    return ArithmeticFunction(  #125 (line in Coconut source)
        lambda p, k: (_coconut_where_f_0.onFactor(p, k), _coconut_where_g_0.onFactor(p, k)),  #126 (line in Coconut source)
        (((lambda _coconut_lambda_arg_0: ([(op(_coconut_where_f_0.finish(a), _coconut_where_g_0.finish(b))) for [a, b] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_0)),  #127 (line in Coconut source)
        (_coconut_where_f_0.empty, _coconut_where_g_0.empty))  #128 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_both)  #119 (line in Coconut source)


_coconut_typevar_N_1 = _coconut.typing.TypeVar("_coconut_typevar_N_1", infer_variance=True)  #136 (line in Coconut source)
_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #136 (line in Coconut source)

@_coconut_tco  #140 (line in Coconut source)
def runFunction(func: ArithmeticFunction[_coconut_typevar_N_1, _coconut_typevar_A_1], n: _coconut_typevar_N_1) -> _coconut_typevar_A_1:  #136 (line in Coconut source)
    """
    runFunction :: UniqueFactorisation n => ArithmeticFunction n a -> n -> a
    -- (or just call it)
    """  #140 (line in Coconut source)
    return _coconut_tail_call_of(runFunctionOnFactors)(func, factorise(n))  #141 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runFunction)  #136 (line in Coconut source)


_coconut_typevar_N_2 = _coconut.typing.TypeVar("_coconut_typevar_N_2", infer_variance=True)  #144 (line in Coconut source)
_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #144 (line in Coconut source)

@_coconut_tco  #150 (line in Coconut source)
def runFunctionOnFactors(  #144 (line in Coconut source)
    func: ArithmeticFunction[_coconut_typevar_N_2, _coconut_typevar_A_2],  #145 (line in Coconut source)
    factors: _coconut.typing.Iterable[(_coconut.typing.Tuple[Prime[_coconut_typevar_N_2], int])]) -> _coconut_typevar_A_2:  #146 (line in Coconut source)
    """
    runFunctionOnFactors :: ArithmeticFunction n a -> [(Prime n, Word)] -> a
    """  #150 (line in Coconut source)
    return _coconut_tail_call_of(func.finish)(reduce(mappend, starmap(func.onFactor, factors), func.empty))  #151 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runFunctionOnFactors)  #144 (line in Coconut source)


__all__ = [  #154 (line in Coconut source)
    "ArithmeticFunction",  #155 (line in Coconut source)
    "runFunction",  #156 (line in Coconut source)
    "runFunctionOnFactors"]  #157 (line in Coconut source)
