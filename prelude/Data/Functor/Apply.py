#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xeb297230

# Compiled with Coconut version 3.4.0-post_dev141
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
if TYPE_CHECKING:
    from __coconut__ import TYPE_CHECKING, Expected, reduce, takewhile, dropwhile, tee, count, makedata, derive_data_methods, consume, process_map, thread_map, addpattern, recursive_generator, starmap, reiterable, scan, groupsof, memoize, zip_longest, override, flatten, ident, call, safe_call, flip, const, lift, lift_apart, all_equal, collectby, mapreduce, multi_enumerate, cartesian_product, multiset, frozendict, sentinel, cycle, iterate, unfold, windowsof, and_then, and_then_await, async_map, py_bytes, py_chr, py_dict, py_hex, py_input, py_int, py_map, py_object, py_oct, py_open, py_print, py_range, py_str, py_super, py_zip, py_filter, py_reversed, py_enumerate, py_repr, py_breakpoint, py_min, py_max, py_sum, py_pow, py_round, py_isinstance, py_issubclass, MatchError, CoconutWarning, MYPY, enumerate, filter, isinstance, issubclass, map, max, min, reversed, zip, concurrent_map, datamaker, of, parallel_map, prepattern, recursive_iterator  # pyright: ignore[reportAssignmentType, reportWildcardImportFromLibrary]
else:
    from __coconut__ import *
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



if TYPE_CHECKING:  #13 (line in Coconut source)
    import typing as T  #13 (line in Coconut source)
else:  #13 (line in Coconut source)
    try:  #13 (line in Coconut source)
        T = _coconut.typing  #13 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #13 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #13 (line in Coconut source)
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
            return rebuild(  #25 (line in Coconut source)
                _coconut_case_fs_0, ((k, func(xs[k])) for k, func in _coconut_case_fs_0.items() if k in xs))  #26 (line in Coconut source)
        return ap(fs, xs)  #28 (line in Coconut source)


else:  #20 (line in Coconut source)
    @_coconut_tco  #20 (line in Coconut source)
    @_coconut_match_params('0 fs, xs', {"fs": 'T.Any', "xs": 'T.Any', "return": 'T.Any'})  #20 (line in Coconut source)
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

                return _coconut_tail_call_of(rebuild)(  #25 (line in Coconut source)
                    fs, ((k, func(xs[k])) for k, func in fs.items() if k in xs))  #26 (line in Coconut source)

        if not _coconut_match_check_0:  #28 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #28 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("fs" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("xs" in _coconut_match_kwargs)):  #28 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("fs")  #28 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("xs")  #28 (line in Coconut source)
                _coconut_match_set_name_fs = _coconut_match_temp_2  #28 (line in Coconut source)
                _coconut_match_set_name_xs = _coconut_match_temp_3  #28 (line in Coconut source)
                if not _coconut_match_kwargs:  #28 (line in Coconut source)
                    _coconut_match_check_0 = True  #28 (line in Coconut source)
            if _coconut_match_check_0:  #28 (line in Coconut source)
                fs = _coconut_match_set_name_fs  #28 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #28 (line in Coconut source)

                return _coconut_tail_call_of(ap)(fs, xs)  #28 (line in Coconut source)



        if _coconut_match_check_0 is False:  #20 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def ap1', _coconut_match_args, _coconut_match_kwargs)  #20 (line in Coconut source)




@_coconut_tco  #31 (line in Coconut source)
def ap1Flipped(xs: T.Any, fs: T.Any) -> T.Any:  #31 (line in Coconut source)
    """
    (<..>) :: Apply w => w a -> w (a -> b) -> w b
    """  #34 (line in Coconut source)
    return _coconut_tail_call_of(liftF2)((lambda x, func: func(x)), xs, fs)  #35 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(ap1Flipped)  #31 (line in Coconut source)


@_coconut_tco  #38 (line in Coconut source)
def liftF2(func: _coconut.typing.Callable[[T.Any, T.Any], T.Any], xs: T.Any, ys: T.Any) -> T.Any:  #38 (line in Coconut source)
    """
    liftF2 :: Apply f => (a -> b -> c) -> f a -> f b -> f c
    """  #41 (line in Coconut source)
    return _coconut_tail_call_of(ap1)(fmap((lambda x: lambda y: func(x, y)), xs), ys)  #42 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(liftF2)  #38 (line in Coconut source)


@_coconut_tco  #45 (line in Coconut source)
def liftF3(  #45 (line in Coconut source)
    func: _coconut.typing.Callable[[T.Any, T.Any, T.Any], T.Any],  #46 (line in Coconut source)
    xs: T.Any,  #47 (line in Coconut source)
    ys: T.Any,  #48 (line in Coconut source)
    zs: T.Any  #49 (line in Coconut source)
    ) -> T.Any:  #50 (line in Coconut source)
    """
    liftF3 :: Apply w => (a -> b -> c -> d) -> w a -> w b -> w c -> w d
    """  #53 (line in Coconut source)
    return _coconut_tail_call_of(ap1)(liftF2((lambda x, y: lambda z: func(x, y, z)), xs, ys), zs)  #54 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(liftF3)  #45 (line in Coconut source)


@_coconut_tco  #57 (line in Coconut source)
def ap1Right(xs: T.Any, ys: T.Any) -> T.Any:  #57 (line in Coconut source)
    """
    (.>) :: Apply f => f a -> f b -> f b
    """  #60 (line in Coconut source)
    return _coconut_tail_call_of(liftF2)((lambda _, y: y), xs, ys)  #61 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(ap1Right)  #57 (line in Coconut source)


@_coconut_tco  #64 (line in Coconut source)
def ap1Left(xs: T.Any, ys: T.Any) -> T.Any:  #64 (line in Coconut source)
    """
    (<.) :: Apply f => f a -> f b -> f a
    """  #67 (line in Coconut source)
    return _coconut_tail_call_of(liftF2)((lambda x, _: x), xs, ys)  #68 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(ap1Left)  #64 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #71 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #77 (line in Coconut source)
if TYPE_CHECKING:  #71 (line in Coconut source)
    class _coconut_data_fields_WrappedApplicative(_coconut.typing.Tuple['T.Any'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #71 (line in Coconut source)
        __match_args__ = ('unwrapApplicative',)  #71 (line in Coconut source)
        def __new__(cls, unwrapApplicative: 'T.Any') -> 'WrappedApplicative[_coconut.typing.Any]':  #71 (line in Coconut source)
            raise _coconut.NotImplementedError()  #71 (line in Coconut source)
        @_coconut.property  #71 (line in Coconut source)
        def unwrapApplicative(self) -> 'T.Any':  #71 (line in Coconut source)
            raise _coconut.NotImplementedError()  #71 (line in Coconut source)
else:  #71 (line in Coconut source)
    class _coconut_data_fields_WrappedApplicative(_coconut.NamedTuple("WrappedApplicative", [("unwrapApplicative", 'T.Any')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #71 (line in Coconut source)
        __slots__ = ()  #71 (line in Coconut source)
class WrappedApplicative(_coconut_data_fields_WrappedApplicative[_coconut_typevar_A_0], Monadic[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_A_0]):  #71 (line in Coconut source)
    """
    newtype WrappedApplicative f a = WrapApplicative {unwrapApplicative :: f a}
    -- (every Applicative here is an Apply already)
    """  #75 (line in Coconut source)

    __slots__ = ()  #71 (line in Coconut source)
    _coconut_is_data = True  #71 (line in Coconut source)
    __match_args__ = ('unwrapApplicative',)  #71 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #71 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #71 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #71 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #71 (line in Coconut source)
    def __eq__(self, other):  #71 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #71 (line in Coconut source)
    def __hash__(self):  #71 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #71 (line in Coconut source)
    if not TYPE_CHECKING:  #71 (line in Coconut source)
        unwrapApplicative: T.Any  #71 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #71 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #71 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #71 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #71 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #71 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #71 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (unwrapApplicative,) = _coconut.data_field_getters(1)  #71 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #71 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #71 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #71 (line in Coconut source)
        __iter_getitem__ = None  #71 (line in Coconut source)

    def __fmap__(self, func: _coconut.typing.Callable[[_coconut_typevar_A_0], _coconut_typevar_B_0]) -> WrappedApplicative[_coconut_typevar_B_0]:  #77 (line in Coconut source)
        return WrappedApplicative(fmap(func, self.unwrapApplicative))  #78 (line in Coconut source)


    def __ap__(self, other: WrappedApplicative[T.Any]) -> WrappedApplicative[T.Any]:  #80 (line in Coconut source)
        return WrappedApplicative(ap(self.unwrapApplicative, other.unwrapApplicative))  #81 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('unwrapApplicative',))  #81 (line in Coconut source)

WrapApplicative = WrappedApplicative  #84 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #87 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #93 (line in Coconut source)
_coconut_typevar_B_2 = _coconut.typing.TypeVar("_coconut_typevar_B_2", infer_variance=True)  #95 (line in Coconut source)
if TYPE_CHECKING:  #87 (line in Coconut source)
    class _coconut_data_fields_MaybeApply(_coconut.typing.Tuple['Either[T.Any, _coconut_typevar_A_1]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_1]):  #87 (line in Coconut source)
        __match_args__ = ('runMaybeApply',)  #87 (line in Coconut source)
        def __new__(cls, runMaybeApply: 'Either[T.Any, _coconut_typevar_A_1]'):  #87 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #87 (line in Coconut source)
        @_coconut.property  #87 (line in Coconut source)
        def runMaybeApply(self) -> 'Either[T.Any, _coconut_typevar_A_1]':  #87 (line in Coconut source)
            raise _coconut.NotImplementedError()  #87 (line in Coconut source)
else:  #87 (line in Coconut source)
    class _coconut_data_fields_MaybeApply(_coconut.NamedTuple("MaybeApply", [("runMaybeApply", 'Either[T.Any, _coconut_typevar_A_1]')]), _coconut.typing.Generic[_coconut_typevar_A_1]):  #87 (line in Coconut source)
        __slots__ = ()  #87 (line in Coconut source)
class MaybeApply(_coconut_data_fields_MaybeApply[_coconut_typevar_A_1], Monadic[_coconut_typevar_A_1], _coconut.typing.Generic[_coconut_typevar_A_1]):  #87 (line in Coconut source)
    """
    newtype MaybeApply f a = MaybeApply {runMaybeApply :: Either (f a) a}
    -- an Applicative from an Apply, which holds what's pure separately
    """  #91 (line in Coconut source)
    __slots__ = ()  #87 (line in Coconut source)
    _coconut_is_data = True  #87 (line in Coconut source)
    __match_args__ = ('runMaybeApply',)  #87 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #87 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #87 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #87 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #87 (line in Coconut source)
    def __eq__(self, other):  #87 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #87 (line in Coconut source)
    def __hash__(self):  #87 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #87 (line in Coconut source)
    if not TYPE_CHECKING:  #87 (line in Coconut source)
        runMaybeApply: Either[T.Any, _coconut_typevar_A_1]  #87 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #87 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #87 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #87 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #87 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #87 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #87 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (runMaybeApply,) = _coconut.data_field_getters(1)  #87 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #87 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #87 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #87 (line in Coconut source)
        __iter_getitem__ = None  #87 (line in Coconut source)

    @staticmethod  #92 (line in Coconut source)
    def __pure__(x: _coconut_typevar_B_1) -> MaybeApply[_coconut_typevar_B_1]:  #93 (line in Coconut source)
        return MaybeApply(Right(x))  #93 (line in Coconut source)


    def __fmap__(self, func: _coconut.typing.Callable[[_coconut_typevar_A_1], _coconut_typevar_B_2]) -> MaybeApply[_coconut_typevar_B_2]:  #95 (line in Coconut source)
        return MaybeApply(Right(func(self.runMaybeApply.x)) if (isinstance)(self.runMaybeApply, Right) else Left(  #96 (line in Coconut source)
            fmap(func, self.runMaybeApply.x)))  #97 (line in Coconut source)


    @_coconut_tco  #100 (line in Coconut source)
    def __ap__(self, other: MaybeApply[T.Any]) -> MaybeApply[T.Any]:  #100 (line in Coconut source)
        return _coconut_tail_call_of(_maybe_ap)(self.runMaybeApply, other.runMaybeApply)  #101 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('runMaybeApply',))  #101 (line in Coconut source)

if TYPE_CHECKING:  #104 (line in Coconut source)
    @_coconut_tco  #104 (line in Coconut source)
    def _maybe_ap(fs: Either[T.Any, T.Any], xs: Either[T.Any, T.Any]) -> MaybeApply[T.Any]:  #104 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #104 (line in Coconut source)
            if _coconut.isinstance(fs, _coconut.unhandled_data_type(Right, 1)[0] or Right):  #104 (line in Coconut source)
                pass  #104 (line in Coconut source)
            elif _coconut.isinstance(fs, _coconut.unhandled_data_type(Left, 1)[0] or Left):  #104 (line in Coconut source)
                _coconut.match_unhandled(fs)  #104 (line in Coconut source)
                if _coconut.isinstance(xs, _coconut.unhandled_data_type(Right, 1)[0] or Right) or _coconut.isinstance(xs, _coconut.unhandled_data_type(Left, 1)[0] or Left):  #104 (line in Coconut source)
                    pass  #104 (line in Coconut source)
                else:  #104 (line in Coconut source)
                    _coconut.match_must_be_total(xs)  #104 (line in Coconut source)
            else:  #104 (line in Coconut source)
                _coconut.match_must_be_total(fs)  #104 (line in Coconut source)
        _coconut_case_fields_0 = _coconut_match_fields(None, Right, 'Right', 1)  # type: _coconut_matched_fields  #106 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, Left, 'Left', 1)  # type: _coconut_matched_fields  #107 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, Right, 'Right', 1)  # type: _coconut_matched_fields  #107 (line in Coconut source)
        _coconut_case_fields_3 = _coconut_match_fields(None, Left, 'Left', 1)  # type: _coconut_matched_fields  #108 (line in Coconut source)
        if _coconut.isinstance(fs, Right):  #106 (line in Coconut source)
            _coconut_case_func_0 = _coconut.data_fields_tuple(_coconut.fields_of(Right)(fs))[0]  #106 (line in Coconut source)
            return MaybeApply(xs).__fmap__(_coconut_case_func_0)  #106 (line in Coconut source)
        _coconut_case_item_0 = fs  #107 (line in Coconut source)
        _coconut_case_item_1 = xs  #107 (line in Coconut source)
        if _coconut.bool():  #107 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_0, Left)  #107 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_1, Right)  #107 (line in Coconut source)
            _coconut_case_fs_1 = _coconut.data_fields_tuple(_coconut.fields_of(Left)(_coconut_case_item_0))[0]  #107 (line in Coconut source)
            x = _coconut.data_fields_tuple(_coconut.fields_of(Right)(_coconut_case_item_1))[0]  #107 (line in Coconut source)
            return MaybeApply(Left(fmap((lambda func: func(x)), _coconut_case_fs_1)))  #107 (line in Coconut source)
        _coconut_case_item_2 = fs  #108 (line in Coconut source)
        _coconut_case_item_3 = xs  #108 (line in Coconut source)
        if _coconut.bool():  #108 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_2, Left)  #108 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_3, Left)  #108 (line in Coconut source)
            _coconut_case_fs_2 = _coconut.data_fields_tuple(_coconut.fields_of(Left)(_coconut_case_item_2))[0]  #108 (line in Coconut source)
            _coconut_case_xs_0 = _coconut.data_fields_tuple(_coconut.fields_of(Left)(_coconut_case_item_3))[0]  #108 (line in Coconut source)
            return MaybeApply(Left(ap1(_coconut_case_fs_2, _coconut_case_xs_0)))  #108 (line in Coconut source)


        raise _coconut.NotImplementedError  #104 (line in Coconut source)
else:  #104 (line in Coconut source)
    @_coconut_tco  #104 (line in Coconut source)
    @_coconut_match_params('1 fs, xs', {"fs": 'Either[T.Any, T.Any]', "xs": 'Either[T.Any, T.Any]', "return": 'MaybeApply[T.Any]'})  #104 (line in Coconut source)
    def _maybe_ap(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #104 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #104 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #104 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #104 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #104 (line in Coconut source)
        if not TYPE_CHECKING:  #104 (line in Coconut source)
            _coconut_match_temp_4 = _coconut_sentinel  #104 (line in Coconut source)
        if not _coconut_match_check_1:  #106 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #106 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("xs" in _coconut_match_kwargs)):  #106 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[0]  #106 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("xs")  #106 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_5, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right)):  #106 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_fields(_coconut_match_temp_5, Right, 'Right', 1)  # type: _coconut_matched_fields  #106 (line in Coconut source)
                    _coconut_match_set_name_xs = _coconut_match_temp_6  #106 (line in Coconut source)
                    if _coconut_match_temp_7 is not None:  #106 (line in Coconut source)
                        _coconut_match_set_name_func = _coconut_match_temp_7[0]  #106 (line in Coconut source)
                        if not _coconut_match_kwargs:  #106 (line in Coconut source)
                            _coconut_match_check_1 = True  #106 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_7 is None:  #106 (line in Coconut source)
                        _coconut_match_check_1 = None  #106 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_5, Right, 'Right', 1, ())  #106 (line in Coconut source)
            if _coconut_match_check_1:  #106 (line in Coconut source)
                func = _coconut_match_set_name_func  #106 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #106 (line in Coconut source)

                return _coconut_tail_call_of(MaybeApply(xs).__fmap__)(func)  #106 (line in Coconut source)

        if not _coconut_match_check_1:  #107 (line in Coconut source)
            if not TYPE_CHECKING:  #107 (line in Coconut source)
                _coconut_case_fact_0 = (_coconut.isinstance(_coconut_match_args[0], Left if TYPE_CHECKING or _coconut_type(Left) is _coconut_type else _coconut_checkable(Left))) if _coconut_match_args_len == 2 else False  #107 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0:  #107 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #107 (line in Coconut source)
                if _coconut_match_args_len == 2:  #107 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_args[0]  #107 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_args[1]  #107 (line in Coconut source)
                    if ((not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_8, Left if TYPE_CHECKING or _coconut_type(Left) is _coconut_type else _coconut_checkable(Left)))) and (_coconut.isinstance(_coconut_match_temp_9, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right))):  #107 (line in Coconut source)
                        _coconut_match_temp_4 = _coconut_match_fields(_coconut_match_temp_8, Left, 'Left', 1)  # type: _coconut_matched_fields  #107 (line in Coconut source)
                        _coconut_match_temp_10 = _coconut_match_fields(_coconut_match_temp_9, Right, 'Right', 1)  # type: _coconut_matched_fields  #107 (line in Coconut source)
                        if (_coconut_match_temp_4 is not None) and (_coconut_match_temp_10 is not None):  #107 (line in Coconut source)
                            _coconut_match_set_name_fs = _coconut_match_temp_4[0]  #107 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_10[0]  #107 (line in Coconut source)
                            if not _coconut_match_kwargs:  #107 (line in Coconut source)
                                _coconut_match_check_1 = True  #107 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_4 is None:  #107 (line in Coconut source)
                            _coconut_match_check_1 = None  #107 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_8, Left, 'Left', 1, ())  #107 (line in Coconut source)
                if _coconut_match_check_1:  #107 (line in Coconut source)
                    fs = _coconut_match_set_name_fs  #107 (line in Coconut source)
                    x = _coconut_match_set_name_x  #107 (line in Coconut source)

                    return MaybeApply(Left(fmap((lambda func: func(x)), fs)))  #107 (line in Coconut source)

        if not _coconut_match_check_1:  #108 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0:  #108 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #108 (line in Coconut source)
                if _coconut_match_args_len == 2:  #108 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut_match_args[0]  #108 (line in Coconut source)
                    _coconut_match_temp_12 = _coconut_match_args[1]  #108 (line in Coconut source)
                    if ((not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_11, Left if TYPE_CHECKING or _coconut_type(Left) is _coconut_type else _coconut_checkable(Left)))) and (_coconut.isinstance(_coconut_match_temp_12, Left if TYPE_CHECKING or _coconut_type(Left) is _coconut_type else _coconut_checkable(Left))):  #108 (line in Coconut source)
                        _coconut_match_temp_13 = _coconut_match_fields(_coconut_match_temp_11, Left, 'Left', 1) if TYPE_CHECKING or _coconut_match_temp_4 is not _coconut_match_temp_11 else _coconut_match_temp_11  # type: _coconut_matched_fields  #108 (line in Coconut source)
                        _coconut_match_temp_14 = _coconut_match_fields(_coconut_match_temp_12, Left, 'Left', 1)  # type: _coconut_matched_fields  #108 (line in Coconut source)
                        if (_coconut_match_temp_13 is not None) and (_coconut_match_temp_14 is not None):  #108 (line in Coconut source)
                            _coconut_match_set_name_fs = _coconut_match_temp_13[0]  #108 (line in Coconut source)
                            _coconut_match_set_name_xs = _coconut_match_temp_14[0]  #108 (line in Coconut source)
                            if not _coconut_match_kwargs:  #108 (line in Coconut source)
                                _coconut_match_check_1 = True  #108 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_13 is None:  #108 (line in Coconut source)
                            _coconut_match_check_1 = None  #108 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_11, Left, 'Left', 1, ())  #108 (line in Coconut source)
                if _coconut_match_check_1:  #108 (line in Coconut source)
                    fs = _coconut_match_set_name_fs  #108 (line in Coconut source)
                    xs = _coconut_match_set_name_xs  #108 (line in Coconut source)

                    return MaybeApply(Left(ap1(fs, xs)))  #108 (line in Coconut source)



        if not _coconut_match_check_1:  #104 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _maybe_ap', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_1 is None and _coconut_match_left_out_0)  #104 (line in Coconut source)




if TYPE_CHECKING:  #111 (line in Coconut source)
    @_coconut_tco  #111 (line in Coconut source)
    def apMaybe(fs: T.Any, xs: MaybeApply[T.Any]) -> T.Any:  #111 (line in Coconut source)
        """
    (<.*>) :: Apply f => f (a -> b) -> MaybeApply f a -> f b
    """  #111 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_1() -> None:  #111 (line in Coconut source)
            if _coconut.isinstance(xs, MaybeApply):  #111 (line in Coconut source)
                _coconut_exhaustiveness_field_0 = xs[0]  #111 (line in Coconut source)
                if _coconut.isinstance(_coconut_exhaustiveness_field_0, _coconut.unhandled_data_type(Left, 1)[0] or Left) or _coconut.isinstance(_coconut_exhaustiveness_field_0, _coconut.unhandled_data_type(Right, 1)[0] or Right):  #111 (line in Coconut source)
                    pass  #111 (line in Coconut source)
                else:  #111 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_exhaustiveness_field_0)  #111 (line in Coconut source)
            else:  #111 (line in Coconut source)
                _coconut.match_must_be_total(xs)  #111 (line in Coconut source)
        _coconut_case_fields_4 = _coconut_match_fields(None, Left, 'Left', 1)  # type: _coconut_matched_fields  #116 (line in Coconut source)
        _coconut_case_fields_5 = _coconut_match_fields(None, Right, 'Right', 1)  # type: _coconut_matched_fields  #117 (line in Coconut source)
        if _coconut.isinstance(xs, MaybeApply) and _coconut.isinstance(xs.runMaybeApply, Left) and _coconut.bool():  #116 (line in Coconut source)
            _coconut_case_xs_1 = _coconut.data_fields_tuple(_coconut.fields_of(Left)(xs.runMaybeApply))[0]  #116 (line in Coconut source)
            return ap1(fs, _coconut_case_xs_1)  #116 (line in Coconut source)
        if _coconut.isinstance(xs, MaybeApply) and _coconut.isinstance(xs.runMaybeApply, Right) and _coconut.bool():  #117 (line in Coconut source)
            x = _coconut.data_fields_tuple(_coconut.fields_of(Right)(xs.runMaybeApply))[0]  #117 (line in Coconut source)
            return fmap((lambda func: func(x)), fs)  #117 (line in Coconut source)


        raise _coconut.NotImplementedError  #111 (line in Coconut source)
else:  #111 (line in Coconut source)
    @_coconut_tco  #111 (line in Coconut source)
    @_coconut_match_params('2 fs, xs', {"fs": 'T.Any', "xs": 'MaybeApply[T.Any]', "return": 'T.Any'})  #111 (line in Coconut source)
    def apMaybe(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #111 (line in Coconut source)
        """
    (<.*>) :: Apply f => f (a -> b) -> MaybeApply f a -> f b
    """  #111 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #111 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #111 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #111 (line in Coconut source)
        if not _coconut_match_check_2:  #116 (line in Coconut source)
            if not TYPE_CHECKING:  #116 (line in Coconut source)
                _coconut_case_fact_1 = (_coconut.isinstance(_coconut_match_args[1], MaybeApply)) if _coconut_match_args_len == 2 else False  #116 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_1:  #116 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("fs" not in _coconut_match_kwargs):  #116 (line in Coconut source)
                    _coconut_match_set_name_fs = _coconut_match_args[0]  #116 (line in Coconut source)
                    _coconut_match_temp_15 = _coconut_match_args[1]  #116 (line in Coconut source)
                    if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_15, MaybeApply)):  #116 (line in Coconut source)
                        _coconut_match_temp_16 = _coconut_match_data_fields(_coconut_match_temp_15, MaybeApply, 'MaybeApply', 1)  #116 (line in Coconut source)
                        if _coconut_match_temp_16 is not None:  #116 (line in Coconut source)
                            _coconut_match_temp_17 = _coconut_match_temp_16[0]  #116 (line in Coconut source)
                            if _coconut.isinstance(_coconut_match_temp_17, Left if TYPE_CHECKING or _coconut_type(Left) is _coconut_type else _coconut_checkable(Left)):  #116 (line in Coconut source)
                                _coconut_match_temp_18 = _coconut_match_fields(_coconut_match_temp_17, Left, 'Left', 1)  # type: _coconut_matched_fields  #116 (line in Coconut source)
                                if _coconut_match_temp_18 is not None:  #116 (line in Coconut source)
                                    _coconut_match_set_name_xs = _coconut_match_temp_18[0]  #116 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #116 (line in Coconut source)
                                        _coconut_match_check_2 = True  #116 (line in Coconut source)
                                elif not TYPE_CHECKING and _coconut_match_temp_18 is None:  #116 (line in Coconut source)
                                    _coconut_match_check_2 = None  #116 (line in Coconut source)
                                    _coconut_match_left_out_1 = (_coconut_match_temp_17, Left, 'Left', 1, ())  #116 (line in Coconut source)
                if _coconut_match_check_2:  #116 (line in Coconut source)
                    fs = _coconut_match_set_name_fs  #116 (line in Coconut source)
                    xs = _coconut_match_set_name_xs  #116 (line in Coconut source)

                    return _coconut_tail_call_of(ap1)(fs, xs)  #116 (line in Coconut source)

        if not _coconut_match_check_2:  #117 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_1:  #117 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("fs" not in _coconut_match_kwargs):  #117 (line in Coconut source)
                    _coconut_match_set_name_fs = _coconut_match_args[0]  #117 (line in Coconut source)
                    _coconut_match_temp_19 = _coconut_match_args[1]  #117 (line in Coconut source)
                    if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_19, MaybeApply)):  #117 (line in Coconut source)
                        _coconut_match_temp_20 = _coconut_match_data_fields(_coconut_match_temp_19, MaybeApply, 'MaybeApply', 1)  #117 (line in Coconut source)
                        if _coconut_match_temp_20 is not None:  #117 (line in Coconut source)
                            _coconut_match_temp_21 = _coconut_match_temp_20[0]  #117 (line in Coconut source)
                            if _coconut.isinstance(_coconut_match_temp_21, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right)):  #117 (line in Coconut source)
                                _coconut_match_temp_22 = _coconut_match_fields(_coconut_match_temp_21, Right, 'Right', 1)  # type: _coconut_matched_fields  #117 (line in Coconut source)
                                if _coconut_match_temp_22 is not None:  #117 (line in Coconut source)
                                    _coconut_match_set_name_x = _coconut_match_temp_22[0]  #117 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #117 (line in Coconut source)
                                        _coconut_match_check_2 = True  #117 (line in Coconut source)
                                elif not TYPE_CHECKING and _coconut_match_temp_22 is None:  #117 (line in Coconut source)
                                    _coconut_match_check_2 = None  #117 (line in Coconut source)
                                    _coconut_match_left_out_1 = (_coconut_match_temp_21, Right, 'Right', 1, ())  #117 (line in Coconut source)
                if _coconut_match_check_2:  #117 (line in Coconut source)
                    fs = _coconut_match_set_name_fs  #117 (line in Coconut source)
                    x = _coconut_match_set_name_x  #117 (line in Coconut source)

                    return _coconut_tail_call_of(fmap)((lambda func: func(x)), fs)  #117 (line in Coconut source)



        if not _coconut_match_check_2:  #111 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def apMaybe', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_2 is None and _coconut_match_left_out_1)  #111 (line in Coconut source)




if TYPE_CHECKING:  #120 (line in Coconut source)
    @_coconut_tco  #120 (line in Coconut source)
    def maybeAp(fs: MaybeApply[T.Any], xs: T.Any) -> T.Any:  #120 (line in Coconut source)
        """
    (<*.>) :: Apply f => MaybeApply f (a -> b) -> f a -> f b
    """  #120 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_2() -> None:  #120 (line in Coconut source)
            if _coconut.isinstance(fs, MaybeApply):  #120 (line in Coconut source)
                _coconut_exhaustiveness_field_1 = fs[0]  #120 (line in Coconut source)
                if _coconut.isinstance(_coconut_exhaustiveness_field_1, _coconut.unhandled_data_type(Left, 1)[0] or Left) or _coconut.isinstance(_coconut_exhaustiveness_field_1, _coconut.unhandled_data_type(Right, 1)[0] or Right):  #120 (line in Coconut source)
                    pass  #120 (line in Coconut source)
                else:  #120 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_exhaustiveness_field_1)  #120 (line in Coconut source)
            else:  #120 (line in Coconut source)
                _coconut.match_must_be_total(fs)  #120 (line in Coconut source)
        _coconut_case_fields_6 = _coconut_match_fields(None, Left, 'Left', 1)  # type: _coconut_matched_fields  #125 (line in Coconut source)
        _coconut_case_fields_7 = _coconut_match_fields(None, Right, 'Right', 1)  # type: _coconut_matched_fields  #126 (line in Coconut source)
        if _coconut.isinstance(fs, MaybeApply) and _coconut.isinstance(fs.runMaybeApply, Left) and _coconut.bool():  #125 (line in Coconut source)
            _coconut_case_fs_3 = _coconut.data_fields_tuple(_coconut.fields_of(Left)(fs.runMaybeApply))[0]  #125 (line in Coconut source)
            return ap1(_coconut_case_fs_3, xs)  #125 (line in Coconut source)
        if _coconut.isinstance(fs, MaybeApply) and _coconut.isinstance(fs.runMaybeApply, Right) and _coconut.bool():  #126 (line in Coconut source)
            func = _coconut.data_fields_tuple(_coconut.fields_of(Right)(fs.runMaybeApply))[0]  #126 (line in Coconut source)
            return fmap(func, xs)  #126 (line in Coconut source)


        raise _coconut.NotImplementedError  #120 (line in Coconut source)
else:  #120 (line in Coconut source)
    @_coconut_tco  #120 (line in Coconut source)
    @_coconut_match_params('1 fs, xs', {"fs": 'MaybeApply[T.Any]', "xs": 'T.Any', "return": 'T.Any'})  #120 (line in Coconut source)
    def maybeAp(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #120 (line in Coconut source)
        """
    (<*.>) :: Apply f => MaybeApply f (a -> b) -> f a -> f b
    """  #120 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #120 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #120 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #120 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #120 (line in Coconut source)
        if not _coconut_match_check_3:  #125 (line in Coconut source)
            if not TYPE_CHECKING:  #125 (line in Coconut source)
                _coconut_case_fact_2 = (_coconut.isinstance(_coconut_match_args[0], MaybeApply)) if 1 <= _coconut_match_args_len <= 2 else False  #125 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_2:  #125 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #125 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("xs" in _coconut_match_kwargs)):  #125 (line in Coconut source)
                    _coconut_match_temp_23 = _coconut_match_args[0]  #125 (line in Coconut source)
                    _coconut_match_temp_24 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("xs")  #125 (line in Coconut source)
                    if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_23, MaybeApply)):  #125 (line in Coconut source)
                        _coconut_match_temp_25 = _coconut_match_data_fields(_coconut_match_temp_23, MaybeApply, 'MaybeApply', 1)  #125 (line in Coconut source)
                        _coconut_match_set_name_xs = _coconut_match_temp_24  #125 (line in Coconut source)
                        if _coconut_match_temp_25 is not None:  #125 (line in Coconut source)
                            _coconut_match_temp_26 = _coconut_match_temp_25[0]  #125 (line in Coconut source)
                            if _coconut.isinstance(_coconut_match_temp_26, Left if TYPE_CHECKING or _coconut_type(Left) is _coconut_type else _coconut_checkable(Left)):  #125 (line in Coconut source)
                                _coconut_match_temp_27 = _coconut_match_fields(_coconut_match_temp_26, Left, 'Left', 1)  # type: _coconut_matched_fields  #125 (line in Coconut source)
                                if _coconut_match_temp_27 is not None:  #125 (line in Coconut source)
                                    _coconut_match_set_name_fs = _coconut_match_temp_27[0]  #125 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #125 (line in Coconut source)
                                        _coconut_match_check_3 = True  #125 (line in Coconut source)
                                elif not TYPE_CHECKING and _coconut_match_temp_27 is None:  #125 (line in Coconut source)
                                    _coconut_match_check_3 = None  #125 (line in Coconut source)
                                    _coconut_match_left_out_2 = (_coconut_match_temp_26, Left, 'Left', 1, ())  #125 (line in Coconut source)
                if _coconut_match_check_3:  #125 (line in Coconut source)
                    fs = _coconut_match_set_name_fs  #125 (line in Coconut source)
                    xs = _coconut_match_set_name_xs  #125 (line in Coconut source)

                    return _coconut_tail_call_of(ap1)(fs, xs)  #125 (line in Coconut source)

        if not _coconut_match_check_3:  #126 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_2:  #126 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #126 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("xs" in _coconut_match_kwargs)):  #126 (line in Coconut source)
                    _coconut_match_temp_28 = _coconut_match_args[0]  #126 (line in Coconut source)
                    _coconut_match_temp_29 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("xs")  #126 (line in Coconut source)
                    if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_28, MaybeApply)):  #126 (line in Coconut source)
                        _coconut_match_temp_30 = _coconut_match_data_fields(_coconut_match_temp_28, MaybeApply, 'MaybeApply', 1)  #126 (line in Coconut source)
                        _coconut_match_set_name_xs = _coconut_match_temp_29  #126 (line in Coconut source)
                        if _coconut_match_temp_30 is not None:  #126 (line in Coconut source)
                            _coconut_match_temp_31 = _coconut_match_temp_30[0]  #126 (line in Coconut source)
                            if _coconut.isinstance(_coconut_match_temp_31, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right)):  #126 (line in Coconut source)
                                _coconut_match_temp_32 = _coconut_match_fields(_coconut_match_temp_31, Right, 'Right', 1)  # type: _coconut_matched_fields  #126 (line in Coconut source)
                                if _coconut_match_temp_32 is not None:  #126 (line in Coconut source)
                                    _coconut_match_set_name_func = _coconut_match_temp_32[0]  #126 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #126 (line in Coconut source)
                                        _coconut_match_check_3 = True  #126 (line in Coconut source)
                                elif not TYPE_CHECKING and _coconut_match_temp_32 is None:  #126 (line in Coconut source)
                                    _coconut_match_check_3 = None  #126 (line in Coconut source)
                                    _coconut_match_left_out_2 = (_coconut_match_temp_31, Right, 'Right', 1, ())  #126 (line in Coconut source)
                if _coconut_match_check_3:  #126 (line in Coconut source)
                    func = _coconut_match_set_name_func  #126 (line in Coconut source)
                    xs = _coconut_match_set_name_xs  #126 (line in Coconut source)

                    return _coconut_tail_call_of(fmap)(func, xs)  #126 (line in Coconut source)



        if not _coconut_match_check_3:  #120 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def maybeAp', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_3 is None and _coconut_match_left_out_2)  #120 (line in Coconut source)




_coconut_op_U3c_U2e_U3e = ap1  #134 (line in Coconut source)
_coconut_op_U2e_U3e = ap1Right  #135 (line in Coconut source)
_coconut_op_U3c_U2e = ap1Left  #136 (line in Coconut source)
_coconut_op_U3c_U2e_U2a_U3e = apMaybe  #137 (line in Coconut source)
_coconut_op_U3c_U2a_U2e_U3e = maybeAp  #138 (line in Coconut source)


__all__ = [  #141 (line in Coconut source)
    "ap1",  #142 (line in Coconut source)
    "ap1Flipped",  #143 (line in Coconut source)
    "ap1Right",  #144 (line in Coconut source)
    "ap1Left",  #145 (line in Coconut source)
    "liftF2",  #146 (line in Coconut source)
    "liftF3",  #147 (line in Coconut source)
    "WrappedApplicative",  #148 (line in Coconut source)
    "WrapApplicative",  #149 (line in Coconut source)
    "MaybeApply",  #150 (line in Coconut source)
    "apMaybe",  #151 (line in Coconut source)
    "maybeAp", "_coconut_op_U3c_U2e_U3e", "_coconut_op_U2e_U3e", "_coconut_op_U3c_U2e", "_coconut_op_U3c_U2e_U2a_U3e", "_coconut_op_U3c_U2a_U2e_U3e"]  #152 (line in Coconut source)
