#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xdcb33653

# Compiled with Coconut version 3.4.0-post_dev36
# This file was compiled from ../../../prelude-source/Data/Functor/Apply.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.Functor.Apply (the semigroupoids package): applying the functions in one
structure to the values in another, without needing a pure.

That's what mappings can do, since there's no mapping that has x at every key.
Two of them are put together at the keys that they both have:

    liftF2((+), {"a": 1, "b": 2}, {"b": 3, "c": 4}) == {"b": 5}

Everything else with an Applicative works in the same way as it does there.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev36', '39', True)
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



if TYPE_CHECKING:  #13 (line in Coconut source)
    import typing as T  #13 (line in Coconut source)
else:  #13 (line in Coconut source)
    try:  #13 (line in Coconut source)
        T = _coconut.typing  #13 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #13 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #13 (line in Coconut source)
from collections.abc import Mapping as _Mapping  #14 (line in Coconut source)

from prelude.base.classes import Monadic  #16 (line in Coconut source)
from prelude.base.classes import fmap  #16 (line in Coconut source)
from prelude.base.classes import ap  #16 (line in Coconut source)
from prelude.base.classes import rebuild  #16 (line in Coconut source)
from prelude.base.types import Either  #17 (line in Coconut source)
from prelude.base.types import Left  #17 (line in Coconut source)
from prelude.base.types import Right  #17 (line in Coconut source)


if TYPE_CHECKING:  #20 (line in Coconut source)
    @_coconut_tco  #20 (line in Coconut source)
    def ap1(fs: T.Any, xs: T.Any) -> T.Any:  #20 (line in Coconut source)
        """
    (<.>) :: Apply f => f (a -> b) -> f a -> f b
    """  #20 (line in Coconut source)

        _coconut_case_instance_0 = _coconut.instance_of(_Mapping, _coconut.typing.cast(_Mapping, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #25 (line in Coconut source)
        if _coconut.is_instance(fs, _coconut_case_instance_0):  #25 (line in Coconut source)
            _coconut_case_fs_0 = fs  #25 (line in Coconut source)
            return rebuild(_coconut_case_fs_0, ((k, func(xs[k])) for k, func in _coconut_case_fs_0.items() if k in xs))  #25 (line in Coconut source)
        return ap(fs, xs)  #26 (line in Coconut source)


else:  #20 (line in Coconut source)
    @_coconut_tco  #20 (line in Coconut source)
    @_coconut_match_params('0 fs, xs', {"fs": 'T.Any', "xs": 'T.Any', "return": 'T.Any'})  #23 (line in Coconut source)
    def ap1(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #20 (line in Coconut source)
        """
    (<.>) :: Apply f => f (a -> b) -> f a -> f b
    """  #20 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #20 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #20 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #20 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #20 (line in Coconut source)
        if not _coconut_match_check_0:  #25 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #25 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("fs" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("xs" in _coconut_match_kwargs)):  #25 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("fs")  #25 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("xs")  #25 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_0, _Mapping):  #25 (line in Coconut source)
                    _coconut_match_set_name_fs = _coconut_match_temp_0  #25 (line in Coconut source)
                    _coconut_match_set_name_xs = _coconut_match_temp_1  #25 (line in Coconut source)
                    if not _coconut_match_kwargs:  #25 (line in Coconut source)
                        _coconut_match_check_0 = True  #25 (line in Coconut source)
            if _coconut_match_check_0:  #25 (line in Coconut source)
                fs = _coconut_match_set_name_fs  #25 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #25 (line in Coconut source)

                return _coconut_tail_call_of(rebuild)(fs, ((k, func(xs[k])) for k, func in fs.items() if k in xs))  #25 (line in Coconut source)

        if not _coconut_match_check_0:  #26 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #26 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("fs" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("xs" in _coconut_match_kwargs)):  #26 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("fs")  #26 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("xs")  #26 (line in Coconut source)
                _coconut_match_set_name_fs = _coconut_match_temp_2  #26 (line in Coconut source)
                _coconut_match_set_name_xs = _coconut_match_temp_3  #26 (line in Coconut source)
                if not _coconut_match_kwargs:  #26 (line in Coconut source)
                    _coconut_match_check_0 = True  #26 (line in Coconut source)
            if _coconut_match_check_0:  #26 (line in Coconut source)
                fs = _coconut_match_set_name_fs  #26 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #26 (line in Coconut source)

                return _coconut_tail_call_of(ap)(fs, xs)  #26 (line in Coconut source)



        if _coconut_match_check_0 is False:  #20 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def ap1:', _coconut_match_args, _coconut_match_kwargs)  #20 (line in Coconut source)




@_coconut_tco  #29 (line in Coconut source)
def ap1Flipped(xs: T.Any, fs: T.Any) -> T.Any:  #29 (line in Coconut source)
    """
    (<..>) :: Apply w => w a -> w (a -> b) -> w b
    """  #32 (line in Coconut source)
    return _coconut_tail_call_of(liftF2)((lambda x, func: func(x)), xs, fs)  #33 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(ap1Flipped)  #29 (line in Coconut source)


@_coconut_tco  #36 (line in Coconut source)
def liftF2(func: _coconut.typing.Callable[[T.Any, T.Any], T.Any], xs: T.Any, ys: T.Any) -> T.Any:  #36 (line in Coconut source)
    """
    liftF2 :: Apply f => (a -> b -> c) -> f a -> f b -> f c
    """  #39 (line in Coconut source)
    return _coconut_tail_call_of(ap1)(fmap((lambda x: lambda y: func(x, y)), xs), ys)  #40 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(liftF2)  #36 (line in Coconut source)


@_coconut_tco  #43 (line in Coconut source)
def liftF3(func: _coconut.typing.Callable[[T.Any, T.Any, T.Any], T.Any], xs: T.Any, ys: T.Any, zs: T.Any) -> T.Any:  #43 (line in Coconut source)
    """
    liftF3 :: Apply w => (a -> b -> c -> d) -> w a -> w b -> w c -> w d
    """  #46 (line in Coconut source)
    return _coconut_tail_call_of(ap1)(liftF2((lambda x, y: lambda z: func(x, y, z)), xs, ys), zs)  #47 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(liftF3)  #43 (line in Coconut source)


@_coconut_tco  #50 (line in Coconut source)
def ap1Right(xs: T.Any, ys: T.Any) -> T.Any:  #50 (line in Coconut source)
    """
    (.>) :: Apply f => f a -> f b -> f b
    """  #53 (line in Coconut source)
    return _coconut_tail_call_of(liftF2)((lambda _, y: y), xs, ys)  #54 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(ap1Right)  #50 (line in Coconut source)


@_coconut_tco  #57 (line in Coconut source)
def ap1Left(xs: T.Any, ys: T.Any) -> T.Any:  #57 (line in Coconut source)
    """
    (<.) :: Apply f => f a -> f b -> f a
    """  #60 (line in Coconut source)
    return _coconut_tail_call_of(liftF2)((lambda x, _: x), xs, ys)  #61 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(ap1Left)  #57 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #64 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #70 (line in Coconut source)
if TYPE_CHECKING:  #64 (line in Coconut source)
    class _coconut_data_fields_WrappedApplicative(_coconut.typing.Tuple['T.Any'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #64 (line in Coconut source)
        __match_args__ = ('unwrapApplicative',)  #64 (line in Coconut source)
        def __new__(cls, unwrapApplicative: 'T.Any') -> 'WrappedApplicative[_coconut.typing.Any]':  #64 (line in Coconut source)
            raise _coconut.NotImplementedError()  #64 (line in Coconut source)
        @_coconut.property  #64 (line in Coconut source)
        def unwrapApplicative(self) -> 'T.Any':  #64 (line in Coconut source)
            raise _coconut.NotImplementedError()  #64 (line in Coconut source)
else:  #64 (line in Coconut source)
    class _coconut_data_fields_WrappedApplicative(_coconut.typing.NamedTuple("WrappedApplicative", [("unwrapApplicative", 'T.Any')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #64 (line in Coconut source)
        __slots__ = ()  #64 (line in Coconut source)
class WrappedApplicative(_coconut_data_fields_WrappedApplicative[_coconut_typevar_A_0], Monadic[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_A_0]):  #64 (line in Coconut source)
    """
    newtype WrappedApplicative f a = WrapApplicative {unwrapApplicative :: f a}
    -- (every Applicative here is an Apply already)
    """  #68 (line in Coconut source)

    __slots__ = ()  #64 (line in Coconut source)
    _coconut_is_data = True  #64 (line in Coconut source)
    __match_args__ = ('unwrapApplicative',)  #64 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #64 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #64 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #64 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #64 (line in Coconut source)
    def __eq__(self, other):  #64 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #64 (line in Coconut source)
    def __hash__(self):  #64 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #64 (line in Coconut source)
    if not TYPE_CHECKING:  #64 (line in Coconut source)
        unwrapApplicative: T.Any  #64 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #64 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #64 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #64 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #64 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #64 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (unwrapApplicative,) = _coconut.data_field_getters(1)  #64 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #64 (line in Coconut source)

    def __fmap__(self, func: _coconut.typing.Callable[[_coconut_typevar_A_0], _coconut_typevar_B_0]) -> WrappedApplicative[_coconut_typevar_B_0]:  #70 (line in Coconut source)
        return WrappedApplicative(fmap(func, self.unwrapApplicative))  #71 (line in Coconut source)


    def __ap__(self, other: WrappedApplicative[T.Any]) -> WrappedApplicative[T.Any]:  #73 (line in Coconut source)
        return WrappedApplicative(ap(self.unwrapApplicative, other.unwrapApplicative))  #74 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('unwrapApplicative',))  #74 (line in Coconut source)

WrapApplicative = WrappedApplicative  #77 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #80 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #86 (line in Coconut source)
_coconut_typevar_B_2 = _coconut.typing.TypeVar("_coconut_typevar_B_2", infer_variance=True)  #88 (line in Coconut source)
if TYPE_CHECKING:  #80 (line in Coconut source)
    class _coconut_data_fields_MaybeApply(_coconut.typing.Tuple['Either[T.Any, _coconut_typevar_A_1]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_1]):  #80 (line in Coconut source)
        __match_args__ = ('runMaybeApply',)  #80 (line in Coconut source)
        def __new__(cls, runMaybeApply: 'Either[T.Any, _coconut_typevar_A_1]'):  #80 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #80 (line in Coconut source)
        @_coconut.property  #80 (line in Coconut source)
        def runMaybeApply(self) -> 'Either[T.Any, _coconut_typevar_A_1]':  #80 (line in Coconut source)
            raise _coconut.NotImplementedError()  #80 (line in Coconut source)
else:  #80 (line in Coconut source)
    class _coconut_data_fields_MaybeApply(_coconut.typing.NamedTuple("MaybeApply", [("runMaybeApply", 'Either[T.Any, _coconut_typevar_A_1]')]), _coconut.typing.Generic[_coconut_typevar_A_1]):  #80 (line in Coconut source)
        __slots__ = ()  #80 (line in Coconut source)
class MaybeApply(_coconut_data_fields_MaybeApply[_coconut_typevar_A_1], Monadic[_coconut_typevar_A_1], _coconut.typing.Generic[_coconut_typevar_A_1]):  #80 (line in Coconut source)
    """
    newtype MaybeApply f a = MaybeApply {runMaybeApply :: Either (f a) a}
    -- an Applicative from an Apply, which holds what's pure separately
    """  #84 (line in Coconut source)
    __slots__ = ()  #80 (line in Coconut source)
    _coconut_is_data = True  #80 (line in Coconut source)
    __match_args__ = ('runMaybeApply',)  #80 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #80 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #80 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #80 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #80 (line in Coconut source)
    def __eq__(self, other):  #80 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #80 (line in Coconut source)
    def __hash__(self):  #80 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #80 (line in Coconut source)
    if not TYPE_CHECKING:  #80 (line in Coconut source)
        runMaybeApply: Either[T.Any, _coconut_typevar_A_1]  #80 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #80 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #80 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #80 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #80 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #80 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (runMaybeApply,) = _coconut.data_field_getters(1)  #80 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #80 (line in Coconut source)

    @staticmethod  #85 (line in Coconut source)
    def __pure__(x: _coconut_typevar_B_1) -> MaybeApply[_coconut_typevar_B_1]:  #86 (line in Coconut source)
        return MaybeApply(Right(x))  #86 (line in Coconut source)


    def __fmap__(self, func: _coconut.typing.Callable[[_coconut_typevar_A_1], _coconut_typevar_B_2]) -> MaybeApply[_coconut_typevar_B_2]:  #88 (line in Coconut source)
        return MaybeApply(Right(func(self.runMaybeApply.x)) if (isinstance)(self.runMaybeApply, Right) else Left(  #89 (line in Coconut source)
            fmap(func, self.runMaybeApply.x)))  #90 (line in Coconut source)


    @_coconut_tco  #93 (line in Coconut source)
    def __ap__(self, other: MaybeApply[T.Any]) -> MaybeApply[T.Any]:  #93 (line in Coconut source)
        return _coconut_tail_call_of(_maybe_ap)(self.runMaybeApply, other.runMaybeApply)  #94 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('runMaybeApply',))  #94 (line in Coconut source)

if TYPE_CHECKING:  #97 (line in Coconut source)
    @_coconut_tco  #97 (line in Coconut source)
    def _maybe_ap(fs: Either[T.Any, T.Any], xs: Either[T.Any, T.Any]) -> MaybeApply[T.Any]:  #97 (line in Coconut source)

        _coconut_case_fields_0 = _coconut_match_fields(None, Right, 'Right', 1)  # type: _coconut_matched_fields  #99 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, Left, 'Left', 1)  # type: _coconut_matched_fields  #100 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, Right, 'Right', 1)  # type: _coconut_matched_fields  #100 (line in Coconut source)
        _coconut_case_fields_3 = _coconut_match_fields(None, Left, 'Left', 1)  # type: _coconut_matched_fields  #101 (line in Coconut source)
        if _coconut.isinstance(fs, Right):  #99 (line in Coconut source)
            _coconut_case_func_0 = _coconut.fields_of(Right)(fs)[0]  #99 (line in Coconut source)
            return MaybeApply(xs).__fmap__(_coconut_case_func_0)  #99 (line in Coconut source)
        _coconut_case_item_0 = fs  #100 (line in Coconut source)
        _coconut_case_item_1 = xs  #100 (line in Coconut source)
        if _coconut.bool():  #100 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_0, Left)  #100 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_1, Right)  #100 (line in Coconut source)
            _coconut_case_fs_1 = _coconut.fields_of(Left)(_coconut_case_item_0)[0]  #100 (line in Coconut source)
            x = _coconut.fields_of(Right)(_coconut_case_item_1)[0]  #100 (line in Coconut source)
            return MaybeApply(Left(fmap((lambda func: func(x)), _coconut_case_fs_1)))  #100 (line in Coconut source)
        _coconut_case_item_2 = fs  #101 (line in Coconut source)
        _coconut_case_item_3 = xs  #101 (line in Coconut source)
        if _coconut.bool():  #101 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_2, Left)  #101 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_3, Left)  #101 (line in Coconut source)
            _coconut_case_fs_2 = _coconut.fields_of(Left)(_coconut_case_item_2)[0]  #101 (line in Coconut source)
            _coconut_case_xs_0 = _coconut.fields_of(Left)(_coconut_case_item_3)[0]  #101 (line in Coconut source)
            return MaybeApply(Left(ap1(_coconut_case_fs_2, _coconut_case_xs_0)))  #101 (line in Coconut source)


        raise _coconut.NotImplementedError  #97 (line in Coconut source)
    def _coconut_case_def_exhaustiveness_check_0_0(fs: Either[T.Any, T.Any], xs: Either[T.Any, T.Any]) -> None:  #97 (line in Coconut source)
        if _coconut.isinstance(fs, _coconut.unhandled_data_type(Right, 1)[0] or Right):  #97 (line in Coconut source)
            pass  #97 (line in Coconut source)
        elif _coconut.isinstance(fs, _coconut.unhandled_data_type(Left, 1)[0] or Left):  #97 (line in Coconut source)
            _coconut.match_unhandled(fs)  #97 (line in Coconut source)
            if _coconut.isinstance(xs, _coconut.unhandled_data_type(Right, 1)[0] or Right) or _coconut.isinstance(xs, _coconut.unhandled_data_type(Left, 1)[0] or Left):  #97 (line in Coconut source)
                pass  #97 (line in Coconut source)
            else:  #97 (line in Coconut source)
                _coconut.match_must_be_total(xs)  #97 (line in Coconut source)
        else:  #97 (line in Coconut source)
            _coconut.match_must_be_total(fs)  #97 (line in Coconut source)

else:  #97 (line in Coconut source)
    @_coconut_tco  #97 (line in Coconut source)
    @_coconut_match_params('1 fs, xs', {"fs": 'Either[T.Any, T.Any]', "xs": 'Either[T.Any, T.Any]', "return": 'MaybeApply[T.Any]'})  #98 (line in Coconut source)
    def _maybe_ap(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #97 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #97 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #97 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #97 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #97 (line in Coconut source)
        if not _coconut_match_check_1:  #99 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #99 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("xs" in _coconut_match_kwargs)):  #99 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0]  #99 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("xs")  #99 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_4, Right):  #99 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_fields(_coconut_match_temp_4, Right, 'Right', 1)  # type: _coconut_matched_fields  #99 (line in Coconut source)
                    _coconut_match_set_name_xs = _coconut_match_temp_5  #99 (line in Coconut source)
                    if _coconut_match_temp_6 is not None:  #99 (line in Coconut source)
                        _coconut_match_set_name_func = _coconut_match_temp_6[0]  #99 (line in Coconut source)
                        if not _coconut_match_kwargs:  #99 (line in Coconut source)
                            _coconut_match_check_1 = True  #99 (line in Coconut source)
            if _coconut_match_check_1:  #99 (line in Coconut source)
                func = _coconut_match_set_name_func  #99 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #99 (line in Coconut source)

                return _coconut_tail_call_of(MaybeApply(xs).__fmap__)(func)  #99 (line in Coconut source)

        if not _coconut_match_check_1:  #100 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #100 (line in Coconut source)
            if _coconut_match_args_len == 2:  #100 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[0]  #100 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[1]  #100 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_temp_7, Left)) and (_coconut.isinstance(_coconut_match_temp_8, Right)):  #100 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_fields(_coconut_match_temp_7, Left, 'Left', 1)  # type: _coconut_matched_fields  #100 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_fields(_coconut_match_temp_8, Right, 'Right', 1)  # type: _coconut_matched_fields  #100 (line in Coconut source)
                    if (_coconut_match_temp_9 is not None) and (_coconut_match_temp_10 is not None):  #100 (line in Coconut source)
                        _coconut_match_set_name_fs = _coconut_match_temp_9[0]  #100 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_10[0]  #100 (line in Coconut source)
                        if not _coconut_match_kwargs:  #100 (line in Coconut source)
                            _coconut_match_check_1 = True  #100 (line in Coconut source)
            if _coconut_match_check_1:  #100 (line in Coconut source)
                fs = _coconut_match_set_name_fs  #100 (line in Coconut source)
                x = _coconut_match_set_name_x  #100 (line in Coconut source)

                return MaybeApply(Left(fmap((lambda func: func(x)), fs)))  #100 (line in Coconut source)

        if not _coconut_match_check_1:  #101 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #101 (line in Coconut source)
            if _coconut_match_args_len == 2:  #101 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[0]  #101 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[1]  #101 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_temp_11, Left)) and (_coconut.isinstance(_coconut_match_temp_12, Left)):  #101 (line in Coconut source)
                    _coconut_match_temp_13 = _coconut_match_fields(_coconut_match_temp_11, Left, 'Left', 1)  # type: _coconut_matched_fields  #101 (line in Coconut source)
                    _coconut_match_temp_14 = _coconut_match_fields(_coconut_match_temp_12, Left, 'Left', 1)  # type: _coconut_matched_fields  #101 (line in Coconut source)
                    if (_coconut_match_temp_13 is not None) and (_coconut_match_temp_14 is not None):  #101 (line in Coconut source)
                        _coconut_match_set_name_fs = _coconut_match_temp_13[0]  #101 (line in Coconut source)
                        _coconut_match_set_name_xs = _coconut_match_temp_14[0]  #101 (line in Coconut source)
                        if not _coconut_match_kwargs:  #101 (line in Coconut source)
                            _coconut_match_check_1 = True  #101 (line in Coconut source)
            if _coconut_match_check_1:  #101 (line in Coconut source)
                fs = _coconut_match_set_name_fs  #101 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #101 (line in Coconut source)

                return MaybeApply(Left(ap1(fs, xs)))  #101 (line in Coconut source)



        if _coconut_match_check_1 is False:  #97 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _maybe_ap:', _coconut_match_args, _coconut_match_kwargs)  #97 (line in Coconut source)




if TYPE_CHECKING:  #104 (line in Coconut source)
    @_coconut_tco  #104 (line in Coconut source)
    def apMaybe(fs: T.Any, xs: MaybeApply[T.Any]) -> T.Any:  #104 (line in Coconut source)
        """
    (<.*>) :: Apply f => f (a -> b) -> MaybeApply f a -> f b
    """  #104 (line in Coconut source)

        _coconut_case_fields_4 = _coconut_match_fields(None, Left, 'Left', 1)  # type: _coconut_matched_fields  #109 (line in Coconut source)
        _coconut_case_fields_5 = _coconut_match_fields(None, Right, 'Right', 1)  # type: _coconut_matched_fields  #110 (line in Coconut source)
        if _coconut.isinstance(xs, MaybeApply) and _coconut.isinstance(xs.runMaybeApply, Left) and _coconut.bool():  #109 (line in Coconut source)
            _coconut_case_xs_1 = _coconut.fields_of(Left)(xs.runMaybeApply)[0]  #109 (line in Coconut source)
            return ap1(fs, _coconut_case_xs_1)  #109 (line in Coconut source)
        if _coconut.isinstance(xs, MaybeApply) and _coconut.isinstance(xs.runMaybeApply, Right) and _coconut.bool():  #110 (line in Coconut source)
            x = _coconut.fields_of(Right)(xs.runMaybeApply)[0]  #110 (line in Coconut source)
            return fmap((lambda func: func(x)), fs)  #110 (line in Coconut source)


        raise _coconut.NotImplementedError  #104 (line in Coconut source)
    def _coconut_case_def_exhaustiveness_check_0_1(fs: T.Any, xs: MaybeApply[T.Any]) -> None:  #104 (line in Coconut source)
        if _coconut.isinstance(xs, MaybeApply):  #104 (line in Coconut source)
            _coconut_exhaustiveness_field_0 = xs[0]  #104 (line in Coconut source)
            if _coconut.isinstance(_coconut_exhaustiveness_field_0, _coconut.unhandled_data_type(Left, 1)[0] or Left) or _coconut.isinstance(_coconut_exhaustiveness_field_0, _coconut.unhandled_data_type(Right, 1)[0] or Right):  #104 (line in Coconut source)
                pass  #104 (line in Coconut source)
            else:  #104 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_exhaustiveness_field_0)  #104 (line in Coconut source)
        else:  #104 (line in Coconut source)
            _coconut.match_must_be_total(xs)  #104 (line in Coconut source)

else:  #104 (line in Coconut source)
    @_coconut_tco  #104 (line in Coconut source)
    @_coconut_match_params('2 fs, xs', {"fs": 'T.Any', "xs": 'MaybeApply[T.Any]', "return": 'T.Any'})  #107 (line in Coconut source)
    def apMaybe(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #104 (line in Coconut source)
        """
    (<.*>) :: Apply f => f (a -> b) -> MaybeApply f a -> f b
    """  #104 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #104 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #104 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #104 (line in Coconut source)
        if not _coconut_match_check_2:  #109 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("fs" not in _coconut_match_kwargs):  #109 (line in Coconut source)
                _coconut_match_set_name_fs = _coconut_match_args[0]  #109 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_match_args[1]  #109 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_15, MaybeApply):  #109 (line in Coconut source)
                    _coconut_match_temp_16 = _coconut_match_data_fields(_coconut_match_temp_15, MaybeApply, 'MaybeApply', 1)  #109 (line in Coconut source)
                    if _coconut_match_temp_16 is not None:  #109 (line in Coconut source)
                        _coconut_match_temp_17 = _coconut_match_temp_16[0]  #109 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_17, Left):  #109 (line in Coconut source)
                            _coconut_match_temp_18 = _coconut_match_fields(_coconut_match_temp_17, Left, 'Left', 1)  # type: _coconut_matched_fields  #109 (line in Coconut source)
                            if _coconut_match_temp_18 is not None:  #109 (line in Coconut source)
                                _coconut_match_set_name_xs = _coconut_match_temp_18[0]  #109 (line in Coconut source)
                                if not _coconut_match_kwargs:  #109 (line in Coconut source)
                                    _coconut_match_check_2 = True  #109 (line in Coconut source)
            if _coconut_match_check_2:  #109 (line in Coconut source)
                fs = _coconut_match_set_name_fs  #109 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #109 (line in Coconut source)

                return _coconut_tail_call_of(ap1)(fs, xs)  #109 (line in Coconut source)

        if not _coconut_match_check_2:  #110 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("fs" not in _coconut_match_kwargs):  #110 (line in Coconut source)
                _coconut_match_set_name_fs = _coconut_match_args[0]  #110 (line in Coconut source)
                _coconut_match_temp_19 = _coconut_match_args[1]  #110 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_19, MaybeApply):  #110 (line in Coconut source)
                    _coconut_match_temp_20 = _coconut_match_data_fields(_coconut_match_temp_19, MaybeApply, 'MaybeApply', 1)  #110 (line in Coconut source)
                    if _coconut_match_temp_20 is not None:  #110 (line in Coconut source)
                        _coconut_match_temp_21 = _coconut_match_temp_20[0]  #110 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_21, Right):  #110 (line in Coconut source)
                            _coconut_match_temp_22 = _coconut_match_fields(_coconut_match_temp_21, Right, 'Right', 1)  # type: _coconut_matched_fields  #110 (line in Coconut source)
                            if _coconut_match_temp_22 is not None:  #110 (line in Coconut source)
                                _coconut_match_set_name_x = _coconut_match_temp_22[0]  #110 (line in Coconut source)
                                if not _coconut_match_kwargs:  #110 (line in Coconut source)
                                    _coconut_match_check_2 = True  #110 (line in Coconut source)
            if _coconut_match_check_2:  #110 (line in Coconut source)
                fs = _coconut_match_set_name_fs  #110 (line in Coconut source)
                x = _coconut_match_set_name_x  #110 (line in Coconut source)

                return _coconut_tail_call_of(fmap)((lambda func: func(x)), fs)  #110 (line in Coconut source)



        if _coconut_match_check_2 is False:  #104 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def apMaybe:', _coconut_match_args, _coconut_match_kwargs)  #104 (line in Coconut source)




if TYPE_CHECKING:  #113 (line in Coconut source)
    @_coconut_tco  #113 (line in Coconut source)
    def maybeAp(fs: MaybeApply[T.Any], xs: T.Any) -> T.Any:  #113 (line in Coconut source)
        """
    (<*.>) :: Apply f => MaybeApply f (a -> b) -> f a -> f b
    """  #113 (line in Coconut source)

        _coconut_case_fields_6 = _coconut_match_fields(None, Left, 'Left', 1)  # type: _coconut_matched_fields  #118 (line in Coconut source)
        _coconut_case_fields_7 = _coconut_match_fields(None, Right, 'Right', 1)  # type: _coconut_matched_fields  #119 (line in Coconut source)
        if _coconut.isinstance(fs, MaybeApply) and _coconut.isinstance(fs.runMaybeApply, Left) and _coconut.bool():  #118 (line in Coconut source)
            _coconut_case_fs_3 = _coconut.fields_of(Left)(fs.runMaybeApply)[0]  #118 (line in Coconut source)
            return ap1(_coconut_case_fs_3, xs)  #118 (line in Coconut source)
        if _coconut.isinstance(fs, MaybeApply) and _coconut.isinstance(fs.runMaybeApply, Right) and _coconut.bool():  #119 (line in Coconut source)
            func = _coconut.fields_of(Right)(fs.runMaybeApply)[0]  #119 (line in Coconut source)
            return fmap(func, xs)  #119 (line in Coconut source)


        raise _coconut.NotImplementedError  #113 (line in Coconut source)
    def _coconut_case_def_exhaustiveness_check_0_2(fs: MaybeApply[T.Any], xs: T.Any) -> None:  #113 (line in Coconut source)
        if _coconut.isinstance(fs, MaybeApply):  #113 (line in Coconut source)
            _coconut_exhaustiveness_field_1 = fs[0]  #113 (line in Coconut source)
            if _coconut.isinstance(_coconut_exhaustiveness_field_1, _coconut.unhandled_data_type(Left, 1)[0] or Left) or _coconut.isinstance(_coconut_exhaustiveness_field_1, _coconut.unhandled_data_type(Right, 1)[0] or Right):  #113 (line in Coconut source)
                pass  #113 (line in Coconut source)
            else:  #113 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_exhaustiveness_field_1)  #113 (line in Coconut source)
        else:  #113 (line in Coconut source)
            _coconut.match_must_be_total(fs)  #113 (line in Coconut source)

else:  #113 (line in Coconut source)
    @_coconut_tco  #113 (line in Coconut source)
    @_coconut_match_params('1 fs, xs', {"fs": 'MaybeApply[T.Any]', "xs": 'T.Any', "return": 'T.Any'})  #116 (line in Coconut source)
    def maybeAp(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #113 (line in Coconut source)
        """
    (<*.>) :: Apply f => MaybeApply f (a -> b) -> f a -> f b
    """  #113 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #113 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #113 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #113 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #113 (line in Coconut source)
        if not _coconut_match_check_3:  #118 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #118 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("xs" in _coconut_match_kwargs)):  #118 (line in Coconut source)
                _coconut_match_temp_23 = _coconut_match_args[0]  #118 (line in Coconut source)
                _coconut_match_temp_24 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("xs")  #118 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_23, MaybeApply):  #118 (line in Coconut source)
                    _coconut_match_temp_25 = _coconut_match_data_fields(_coconut_match_temp_23, MaybeApply, 'MaybeApply', 1)  #118 (line in Coconut source)
                    _coconut_match_set_name_xs = _coconut_match_temp_24  #118 (line in Coconut source)
                    if _coconut_match_temp_25 is not None:  #118 (line in Coconut source)
                        _coconut_match_temp_26 = _coconut_match_temp_25[0]  #118 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_26, Left):  #118 (line in Coconut source)
                            _coconut_match_temp_27 = _coconut_match_fields(_coconut_match_temp_26, Left, 'Left', 1)  # type: _coconut_matched_fields  #118 (line in Coconut source)
                            if _coconut_match_temp_27 is not None:  #118 (line in Coconut source)
                                _coconut_match_set_name_fs = _coconut_match_temp_27[0]  #118 (line in Coconut source)
                                if not _coconut_match_kwargs:  #118 (line in Coconut source)
                                    _coconut_match_check_3 = True  #118 (line in Coconut source)
            if _coconut_match_check_3:  #118 (line in Coconut source)
                fs = _coconut_match_set_name_fs  #118 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #118 (line in Coconut source)

                return _coconut_tail_call_of(ap1)(fs, xs)  #118 (line in Coconut source)

        if not _coconut_match_check_3:  #119 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #119 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("xs" in _coconut_match_kwargs)):  #119 (line in Coconut source)
                _coconut_match_temp_28 = _coconut_match_args[0]  #119 (line in Coconut source)
                _coconut_match_temp_29 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("xs")  #119 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_28, MaybeApply):  #119 (line in Coconut source)
                    _coconut_match_temp_30 = _coconut_match_data_fields(_coconut_match_temp_28, MaybeApply, 'MaybeApply', 1)  #119 (line in Coconut source)
                    _coconut_match_set_name_xs = _coconut_match_temp_29  #119 (line in Coconut source)
                    if _coconut_match_temp_30 is not None:  #119 (line in Coconut source)
                        _coconut_match_temp_31 = _coconut_match_temp_30[0]  #119 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_31, Right):  #119 (line in Coconut source)
                            _coconut_match_temp_32 = _coconut_match_fields(_coconut_match_temp_31, Right, 'Right', 1)  # type: _coconut_matched_fields  #119 (line in Coconut source)
                            if _coconut_match_temp_32 is not None:  #119 (line in Coconut source)
                                _coconut_match_set_name_func = _coconut_match_temp_32[0]  #119 (line in Coconut source)
                                if not _coconut_match_kwargs:  #119 (line in Coconut source)
                                    _coconut_match_check_3 = True  #119 (line in Coconut source)
            if _coconut_match_check_3:  #119 (line in Coconut source)
                func = _coconut_match_set_name_func  #119 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #119 (line in Coconut source)

                return _coconut_tail_call_of(fmap)(func, xs)  #119 (line in Coconut source)



        if _coconut_match_check_3 is False:  #113 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def maybeAp:', _coconut_match_args, _coconut_match_kwargs)  #113 (line in Coconut source)




_coconut_op_U3c_U2e_U3e = ap1  #127 (line in Coconut source)
_coconut_op_U2e_U3e = ap1Right  #128 (line in Coconut source)
_coconut_op_U3c_U2e = ap1Left  #129 (line in Coconut source)
_coconut_op_U3c_U2e_U2a_U3e = apMaybe  #130 (line in Coconut source)
_coconut_op_U3c_U2a_U2e_U3e = maybeAp  #131 (line in Coconut source)


__all__ = [  #134 (line in Coconut source)
    "ap1",  #135 (line in Coconut source)
    "ap1Flipped",  #136 (line in Coconut source)
    "ap1Right",  #137 (line in Coconut source)
    "ap1Left",  #138 (line in Coconut source)
    "liftF2",  #139 (line in Coconut source)
    "liftF3",  #140 (line in Coconut source)
    "WrappedApplicative",  #141 (line in Coconut source)
    "WrapApplicative",  #142 (line in Coconut source)
    "MaybeApply",  #143 (line in Coconut source)
    "apMaybe",  #144 (line in Coconut source)
    "maybeAp", "_coconut_op_U3c_U2e_U3e", "_coconut_op_U2e_U3e", "_coconut_op_U3c_U2e", "_coconut_op_U3c_U2e_U2a_U3e", "_coconut_op_U3c_U2a_U2e_U3e"]  #145 (line in Coconut source)
