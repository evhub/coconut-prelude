#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x3384d110

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../prelude-source/Control/Concurrent/ReadWriteVar.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Control.Concurrent.ReadWriteVar (the concurrent-extra package): variables
that any number of threads can read while none is changing them. Unlike with
an MVar, those that only read don't wait for each other. Import it qualified.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev144', '39', True)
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



if TYPE_CHECKING:  #7 (line in Coconut source)
    import typing as T  #7 (line in Coconut source)
else:  #7 (line in Coconut source)
    try:  #7 (line in Coconut source)
        T = _coconut.typing  #7 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #7 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #7 (line in Coconut source)

from prelude.base.do_notation import do  #9 (line in Coconut source)
from prelude.base.io import IO  #10 (line in Coconut source)
from prelude.base.types import Maybe  #11 (line in Coconut source)
from prelude.base.types import Unit  #11 (line in Coconut source)
import prelude.Control.Concurrent.ReadWriteLock as RWLock  #12 (line in Coconut source)
from prelude.Data.IORef import IORef  #13 (line in Coconut source)
from prelude.Data.IORef import newIORef  #13 (line in Coconut source)
from prelude.Data.IORef import readIORef  #13 (line in Coconut source)
from prelude.Data.IORef import writeIORef  #13 (line in Coconut source)
from prelude.Data.Maybe import isJust  #14 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #17 (line in Coconut source)
if TYPE_CHECKING:  #17 (line in Coconut source)
    class _coconut_data_fields_RWVar(_coconut.typing.Tuple['RWLock.RWLock', 'IORef[_coconut_typevar_A_0]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #17 (line in Coconut source)
        __match_args__ = ('lock', 'ref')  #17 (line in Coconut source)
        def __new__(cls, lock: 'RWLock.RWLock', ref: 'IORef[_coconut_typevar_A_0]'):  #17 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #17 (line in Coconut source)
        @_coconut.property  #17 (line in Coconut source)
        def lock(self) -> 'RWLock.RWLock':  #17 (line in Coconut source)
            raise _coconut.NotImplementedError()  #17 (line in Coconut source)
        @_coconut.property  #17 (line in Coconut source)
        def ref(self) -> 'IORef[_coconut_typevar_A_0]':  #17 (line in Coconut source)
            raise _coconut.NotImplementedError()  #17 (line in Coconut source)
else:  #17 (line in Coconut source)
    class _coconut_data_fields_RWVar(_coconut.NamedTuple("RWVar", [("lock", 'RWLock.RWLock'), ("ref", 'IORef[_coconut_typevar_A_0]')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #17 (line in Coconut source)
        __slots__ = ()  #17 (line in Coconut source)
class RWVar(_coconut_data_fields_RWVar[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_A_0]):  #17 (line in Coconut source)
    """
    data RWVar a
    """  #20 (line in Coconut source)
    __slots__ = ()  #17 (line in Coconut source)
    _coconut_is_data = True  #17 (line in Coconut source)
    __match_args__ = ('lock', 'ref')  #17 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #17 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #17 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #17 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #17 (line in Coconut source)
    def __eq__(self, other):  #17 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #17 (line in Coconut source)
    def __hash__(self):  #17 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #17 (line in Coconut source)
    if not TYPE_CHECKING:  #17 (line in Coconut source)
        lock: RWLock.RWLock  #17 (line in Coconut source)
        ref: IORef[_coconut_typevar_A_0]  #17 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #17 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #17 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #17 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #17 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #17 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (lock, ref,) = _coconut.data_field_getters(2)  #17 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #17 (line in Coconut source)

    def __repr__(self) -> str:  #21 (line in Coconut source)
        return "<RWVar>"  #21 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('lock', 'ref'))  #21 (line in Coconut source)

@do  #24 (line in Coconut source)
@_coconut_lazy_annotated  #25 (line in Coconut source)
async def _new(value: T.Any) -> IO[RWVar[T.Any]]:  #25 (line in Coconut source)
    lock = await RWLock.new  #26 (line in Coconut source)
    ref = await newIORef(value)  #27 (line in Coconut source)
    return IO.__pure__(RWVar(lock, ref))  #28 (line in Coconut source)



_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #31 (line in Coconut source)

@_coconut_tco  #34 (line in Coconut source)
def new(value: _coconut_typevar_A_1) -> IO[RWVar[_coconut_typevar_A_1]]:  #31 (line in Coconut source)
    """
    new :: a -> IO (RWVar a)
    """  #34 (line in Coconut source)
    return _coconut_tail_call_of(_new)(value)  #35 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(new)  #31 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #38 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #38 (line in Coconut source)

@_coconut_tco  #42 (line in Coconut source)
def with_(var: RWVar[_coconut_typevar_A_2], func: _coconut.typing.Callable[[_coconut_typevar_A_2], IO[_coconut_typevar_B_0]]) -> IO[_coconut_typevar_B_0]:  #38 (line in Coconut source)
    """
    with :: RWVar a -> (a -> IO b) -> IO b
    -- nobody changes it while func's action runs
    """  #42 (line in Coconut source)
    return _coconut_tail_call_of(RWLock.withRead)(var.lock, readIORef(var.ref).__bind__(func))  #43 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(with_)  #38 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #46 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #46 (line in Coconut source)

@_coconut_tco  #50 (line in Coconut source)
def tryWith(var: RWVar[_coconut_typevar_A_3], func: _coconut.typing.Callable[[_coconut_typevar_A_3], IO[_coconut_typevar_B_1]]) -> IO[Maybe[_coconut_typevar_B_1]]:  #46 (line in Coconut source)
    """
    tryWith :: RWVar a -> (a -> IO b) -> IO (Maybe b)
    -- Nothing, at once, if someone's changing it
    """  #50 (line in Coconut source)
    return _coconut_tail_call_of(RWLock.tryWithRead)(var.lock, readIORef(var.ref).__bind__(func))  #51 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tryWith)  #46 (line in Coconut source)


@_coconut_tco  #54 (line in Coconut source)
def _changed(ref: IORef[T.Any], func: _coconut.typing.Callable[[T.Any], IO[(_coconut.typing.Tuple[T.Any, T.Any])]]) -> IO[T.Any]:  #54 (line in Coconut source)
    if TYPE_CHECKING:  #55 (line in Coconut source)
        _coconut_lambda_0 = (lambda _coconut_lambda_arg_0: ([(writeIORef(ref, value).__fmap__(const(result))) for [value, result] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #56 (line in Coconut source)
    else:  #55 (line in Coconut source)
        @_coconut_tco  #55 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #55 (line in Coconut source)
        def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #55 (line in Coconut source)
            if TYPE_CHECKING:  #55 (line in Coconut source)
                _coconut_match_set_name_value = _coconut.unmatched  #55 (line in Coconut source)
                _coconut_match_set_name_result = _coconut.unmatched  #55 (line in Coconut source)
                value = _coconut.unmatched  #56 (line in Coconut source)
                result = _coconut.unmatched  #56 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #56 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #55 (line in Coconut source)
            if not (_coconut_match_args_len == 1):  #55 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((value, result))', _coconut_match_args, _coconut_match_kwargs)  #55 (line in Coconut source)
            _coconut_match_temp_0 = _coconut_match_args[0]  #55 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list) or _coconut.isinstance(_coconut_match_temp_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_0) == 2)):  #55 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((value, result))', _coconut_match_args, _coconut_match_kwargs)  #55 (line in Coconut source)
            _coconut_match_set_name_value = _coconut_match_temp_0[0]  #55 (line in Coconut source)
            _coconut_match_set_name_result = _coconut_match_temp_0[1]  #55 (line in Coconut source)
            if _coconut_match_kwargs:  #55 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((value, result))', _coconut_match_args, _coconut_match_kwargs)  #55 (line in Coconut source)
            value = _coconut_match_set_name_value  #55 (line in Coconut source)
            result = _coconut_match_set_name_result  #55 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_0, _coconut.str_like_types)):  #55 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((value, result))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #55 (line in Coconut source)
            return _coconut_tail_call_of(writeIORef(ref, value).__fmap__)(const(result))  #56 (line in Coconut source)

    return _coconut_tail_call_of(readIORef(ref).__bind__(func).__bind__)(  #55 (line in Coconut source)
        ((lambda _coconut_lambda_arg_0: ([(writeIORef(ref, value).__fmap__(const(result))) for [value, result] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_0))  #56 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_changed)  #54 (line in Coconut source)


def _only(func: _coconut.typing.Callable[[T.Any], IO[T.Any]]) -> _coconut.typing.Callable[[T.Any], IO[(_coconut.typing.Tuple[T.Any, Unit])]]:  #60 (line in Coconut source)
    return lambda value: func(value).__fmap__(lambda changed: (changed, ()))  #61 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_only)  #60 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #64 (line in Coconut source)
_coconut_typevar_B_2 = _coconut.typing.TypeVar("_coconut_typevar_B_2", infer_variance=True)  #64 (line in Coconut source)

@_coconut_tco  #68 (line in Coconut source)
def modify(var: RWVar[_coconut_typevar_A_4], func: _coconut.typing.Callable[[_coconut_typevar_A_4], IO[(_coconut.typing.Tuple[_coconut_typevar_A_4, _coconut_typevar_B_2])]]) -> IO[_coconut_typevar_B_2]:  #64 (line in Coconut source)
    """
    modify :: RWVar a -> (a -> IO (a, b)) -> IO b
    -- it keeps its value if there's an exception
    """  #68 (line in Coconut source)
    return _coconut_tail_call_of(RWLock.withWrite)(var.lock, _changed(var.ref, func))  #69 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(modify)  #64 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #72 (line in Coconut source)

@_coconut_tco  #75 (line in Coconut source)
def modify_(var: RWVar[_coconut_typevar_A_5], func: _coconut.typing.Callable[[_coconut_typevar_A_5], IO[_coconut_typevar_A_5]]) -> IO[Unit]:  #72 (line in Coconut source)
    """
    modify_ :: RWVar a -> (a -> IO a) -> IO ()
    """  #75 (line in Coconut source)
    return _coconut_tail_call_of(modify)(var, _only(func))  #76 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(modify_)  #72 (line in Coconut source)


_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #79 (line in Coconut source)
_coconut_typevar_B_3 = _coconut.typing.TypeVar("_coconut_typevar_B_3", infer_variance=True)  #79 (line in Coconut source)

@_coconut_tco  #83 (line in Coconut source)
def tryModify(var: RWVar[_coconut_typevar_A_6], func: _coconut.typing.Callable[[_coconut_typevar_A_6], IO[(_coconut.typing.Tuple[_coconut_typevar_A_6, _coconut_typevar_B_3])]]) -> IO[Maybe[_coconut_typevar_B_3]]:  #79 (line in Coconut source)
    """
    tryModify :: RWVar a -> (a -> IO (a, b)) -> IO (Maybe b)
    -- Nothing, at once, if someone's reading or changing it
    """  #83 (line in Coconut source)
    return _coconut_tail_call_of(RWLock.tryWithWrite)(var.lock, _changed(var.ref, func))  #84 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tryModify)  #79 (line in Coconut source)


_coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #87 (line in Coconut source)

@_coconut_tco  #90 (line in Coconut source)
def tryModify_(var: RWVar[_coconut_typevar_A_7], func: _coconut.typing.Callable[[_coconut_typevar_A_7], IO[_coconut_typevar_A_7]]) -> IO[bool]:  #87 (line in Coconut source)
    """
    tryModify_ :: RWVar a -> (a -> IO a) -> IO Bool
    """  #90 (line in Coconut source)
    return _coconut_tail_call_of(tryModify(var, _only(func)).__fmap__)(isJust)  #91 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tryModify_)  #87 (line in Coconut source)


__all__ = [  #94 (line in Coconut source)
    "RWVar",  #95 (line in Coconut source)
    "new",  #96 (line in Coconut source)
    "with_",  #97 (line in Coconut source)
    "tryWith",  #98 (line in Coconut source)
    "modify_",  #99 (line in Coconut source)
    "modify",  #100 (line in Coconut source)
    "tryModify_",  #101 (line in Coconut source)
    "tryModify"]  #102 (line in Coconut source)
