#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x3cb5a6dc

# Compiled with Coconut version 3.4.0-post_dev140
# This file was compiled from ../../prelude-source/Polysemy/State.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Polysemy.State (from the polysemy package): an effect for a value that
changes. Whether its changes survive an error depends on which is interpreted
first: they do in `m |> runError |> runState$(0)`, and don't in
`m |> runState$(0) |> runError`.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev140', '39', True)
    _coconut_cached__coconut__ = _coconut_sys.modules.get('__coconut__')
    _coconut_file_dir = _coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.abspath(__file__)))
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
            _coconut_module_name = ".".join((__name__ if "__path__" in globals() else __name__.rpartition(".")[0]).split(".")[:-1])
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



if TYPE_CHECKING:  #8 (line in Coconut source)
    import typing as T  #8 (line in Coconut source)
else:  #8 (line in Coconut source)
    try:  #8 (line in Coconut source)
        T = _coconut.typing  #8 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #8 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #8 (line in Coconut source)

from prelude.base.types import Unit  #10 (line in Coconut source)
from prelude.Data.IORef import IORef  #11 (line in Coconut source)
from prelude.Data.IORef import newIORef  #11 (line in Coconut source)
from prelude.Data.IORef import readIORef  #11 (line in Coconut source)
from prelude.Data.IORef import writeIORef  #11 (line in Coconut source)
from prelude.Polysemy.Internal import Action  #12 (line in Coconut source)
from prelude.Polysemy.Internal import Effect  #12 (line in Coconut source)
from prelude.Polysemy.Internal import Sem  #12 (line in Coconut source)
from prelude.Polysemy.Internal import embed  #12 (line in Coconut source)
from prelude.Polysemy.Internal import interpret  #12 (line in Coconut source)
from prelude.Polysemy.Internal import send  #12 (line in Coconut source)
from prelude.Polysemy.Internal import stateful  #12 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #23 (line in Coconut source)
class State(Effect[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_A_0]):  #23 (line in Coconut source)
    """
    data State s m a where
        Get :: State s m s
        Put :: s -> State s m ()
    """  #28 (line in Coconut source)


class Get(_coconut.collections.namedtuple("Get", ()), State[T.Any]):  #31 (line in Coconut source)
    __slots__ = ()  #31 (line in Coconut source)
    _coconut_is_data = True  #31 (line in Coconut source)
    __match_args__ = ()  #31 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #31 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #31 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #31 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #31 (line in Coconut source)
    def __eq__(self, other):  #31 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #31 (line in Coconut source)
    def __hash__(self):  #31 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #31 (line in Coconut source)
    if not TYPE_CHECKING:  #31 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #31 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #31 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #31 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #31 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #31 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #31 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #31 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #31 (line in Coconut source)
        __iter_getitem__ = None  #31 (line in Coconut source)

class Put(_coconut.NamedTuple("Put", [("value", 'T.Any')]), State[Unit]):  #32 (line in Coconut source)
    __slots__ = ()  #32 (line in Coconut source)
    _coconut_is_data = True  #32 (line in Coconut source)
    __match_args__ = ('value',)  #32 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #32 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #32 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #32 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #32 (line in Coconut source)
    def __eq__(self, other):  #32 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #32 (line in Coconut source)
    def __hash__(self):  #32 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #32 (line in Coconut source)
    if not TYPE_CHECKING:  #32 (line in Coconut source)
        value: T.Any  #32 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #32 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #32 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #32 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #32 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #32 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (value,) = _coconut.data_field_getters(1)  #32 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #32 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #32 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #32 (line in Coconut source)
        __iter_getitem__ = None  #32 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('value',))  #32 (line in Coconut source)


#: get :: Member (State s) r => Sem r s
get: Sem[T.Any] = send(Get())  #36 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #36 (line in Coconut source)


@_coconut_tco  #39 (line in Coconut source)
def put(value: T.Any) -> Sem[Unit]:  #39 (line in Coconut source)
    """
    put :: Member (State s) r => s -> Sem r ()
    """  #42 (line in Coconut source)
    return _coconut_tail_call_of(send)(Put(value))  #43 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(put)  #39 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #46 (line in Coconut source)

@_coconut_tco  #49 (line in Coconut source)
def gets(func: _coconut.typing.Callable[[T.Any], _coconut_typevar_A_1]) -> Sem[_coconut_typevar_A_1]:  #46 (line in Coconut source)
    """
    gets :: forall s a r. Member (State s) r => (s -> a) -> Sem r a
    """  #49 (line in Coconut source)
    return _coconut_tail_call_of(get.__fmap__)(func)  #50 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(gets)  #46 (line in Coconut source)


@_coconut_tco  #53 (line in Coconut source)
def modify(func: _coconut.typing.Callable[[T.Any], T.Any]) -> Sem[Unit]:  #53 (line in Coconut source)
    """
    modify :: Member (State s) r => (s -> s) -> Sem r ()
    """  #56 (line in Coconut source)
    return _coconut_tail_call_of(get.__bind__)(lambda value: put(func(value)))  #57 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(modify)  #53 (line in Coconut source)


if TYPE_CHECKING:  #60 (line in Coconut source)
    @_coconut_tco  #60 (line in Coconut source)
    def _stepping_state(op: _coconut.typing.Union[Get, Put], state: T.Any) -> Sem[(_coconut.typing.Tuple[T.Any, T.Any])]:  #60 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #60 (line in Coconut source)
            if _coconut.isinstance(op, Get) or _coconut.isinstance(op, Put):  #60 (line in Coconut source)
                pass  #60 (line in Coconut source)
            else:  #60 (line in Coconut source)
                _coconut.match_must_be_total(op)  #60 (line in Coconut source)
        if _coconut.isinstance(op, Get):  #62 (line in Coconut source)
            return Sem.__pure__((state, state))  #62 (line in Coconut source)
        if _coconut.isinstance(op, Put):  #63 (line in Coconut source)
            value = op.value  #63 (line in Coconut source)
            return Sem.__pure__((value, ()))  #63 (line in Coconut source)


        raise _coconut.NotImplementedError  #60 (line in Coconut source)
else:  #60 (line in Coconut source)
    @_coconut_tco  #60 (line in Coconut source)
    @_coconut_match_params('1 op, state', {"op": '_coconut.typing.Union[Get, Put]', "state": 'T.Any', "return": 'Sem[(_coconut.typing.Tuple[T.Any, T.Any])]'})  #60 (line in Coconut source)
    def _stepping_state(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #60 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #60 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #60 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #60 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #60 (line in Coconut source)
        if not _coconut_match_check_0:  #62 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #62 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("state" in _coconut_match_kwargs)):  #62 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #62 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("state")  #62 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, Get):  #62 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_data_fields(_coconut_match_temp_0, Get, 'Get', 0)  #62 (line in Coconut source)
                    _coconut_match_set_name_state = _coconut_match_temp_1  #62 (line in Coconut source)
                    if _coconut_match_temp_2 is not None:  #62 (line in Coconut source)
                        if not _coconut_match_kwargs:  #62 (line in Coconut source)
                            _coconut_match_check_0 = True  #62 (line in Coconut source)
            if _coconut_match_check_0:  #62 (line in Coconut source)
                state = _coconut_match_set_name_state  #62 (line in Coconut source)

                return _coconut_tail_call_of(Sem.__pure__)((state, state))  #62 (line in Coconut source)

        if not _coconut_match_check_0:  #63 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #63 (line in Coconut source)
            if _coconut_match_args_len == 2:  #63 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[0]  #63 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_3, Put):  #63 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_data_fields(_coconut_match_temp_3, Put, 'Put', 1)  #63 (line in Coconut source)
                    if _coconut_match_temp_4 is not None:  #63 (line in Coconut source)
                        _coconut_match_set_name_value = _coconut_match_temp_4[0]  #63 (line in Coconut source)
                        if not _coconut_match_kwargs:  #63 (line in Coconut source)
                            _coconut_match_check_0 = True  #63 (line in Coconut source)
            if _coconut_match_check_0:  #63 (line in Coconut source)
                value = _coconut_match_set_name_value  #63 (line in Coconut source)

                return _coconut_tail_call_of(Sem.__pure__)((value, ()))  #63 (line in Coconut source)



        if _coconut_match_check_0 is False:  #60 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _stepping_state', _coconut_match_args, _coconut_match_kwargs)  #60 (line in Coconut source)




_coconut_typevar_S_0 = _coconut.typing.TypeVar("_coconut_typevar_S_0", infer_variance=True)  #66 (line in Coconut source)
_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #66 (line in Coconut source)

@_coconut_tco  #69 (line in Coconut source)
def runState(state: _coconut_typevar_S_0, m: Action[_coconut_typevar_A_2]) -> Sem[(_coconut.typing.Tuple[_coconut_typevar_S_0, _coconut_typevar_A_2])]:  #66 (line in Coconut source)
    """
    runState :: s -> Sem (State s ': r) a -> Sem r (s, a)
    """  #69 (line in Coconut source)
    return _coconut_tail_call_of(stateful)(State, _stepping_state, state, m)  #70 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runState)  #66 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #73 (line in Coconut source)

@_coconut_tco  #76 (line in Coconut source)
def evalState(state: T.Any, m: Action[_coconut_typevar_A_3]) -> Sem[_coconut_typevar_A_3]:  #73 (line in Coconut source)
    """
    evalState :: s -> Sem (State s ': r) a -> Sem r a
    """  #76 (line in Coconut source)
    return _coconut_tail_call_of(runState(state, m).__fmap__)(_coconut.operator.itemgetter((1)))  #77 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(evalState)  #73 (line in Coconut source)


_coconut_typevar_S_1 = _coconut.typing.TypeVar("_coconut_typevar_S_1", infer_variance=True)  #80 (line in Coconut source)

@_coconut_tco  #83 (line in Coconut source)
def execState(state: _coconut_typevar_S_1, m: Action[T.Any]) -> Sem[_coconut_typevar_S_1]:  #80 (line in Coconut source)
    """
    execState :: s -> Sem (State s ': r) a -> Sem r s
    """  #83 (line in Coconut source)
    return _coconut_tail_call_of(runState(state, m).__fmap__)(_coconut.operator.itemgetter((0)))  #84 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(execState)  #80 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #87 (line in Coconut source)

@_coconut_tco  #91 (line in Coconut source)
def runStateIORef(ref: IORef[T.Any], m: Action[_coconut_typevar_A_4]) -> Sem[_coconut_typevar_A_4]:  #87 (line in Coconut source)
    """
    runStateIORef :: forall s r a. Member (Embed IO) r => IORef s -> Sem (State s ': r) a -> Sem r a
    -- with the state in an IORef, so that nothing undoes its changes
    """  #91 (line in Coconut source)
    if TYPE_CHECKING:  #93 (line in Coconut source)
        @_coconut_tco  #93 (line in Coconut source)
        def _coconut_where_handler_0(op: _coconut.typing.Union[Get, Put]) -> Sem[T.Any]:  #93 (line in Coconut source)

            def _coconut_case_def_exhaustiveness_check_0_1() -> None:  #93 (line in Coconut source)
                if _coconut.isinstance(op, Get) or _coconut.isinstance(op, Put):  #93 (line in Coconut source)
                    pass  #93 (line in Coconut source)
                else:  #93 (line in Coconut source)
                    _coconut.match_must_be_total(op)  #93 (line in Coconut source)
            if _coconut.isinstance(op, Get):  #95 (line in Coconut source)
                return embed(readIORef(ref))  #95 (line in Coconut source)
            if _coconut.isinstance(op, Put):  #96 (line in Coconut source)
                value = op.value  #96 (line in Coconut source)
                return embed(writeIORef(ref, value))  #96 (line in Coconut source)


            raise _coconut.NotImplementedError  #93 (line in Coconut source)
    else:  #93 (line in Coconut source)
        @_coconut_tco  #93 (line in Coconut source)
        @_coconut_match_params('1 op', {"op": '_coconut.typing.Union[Get, Put]', "return": 'Sem[T.Any]'}, closure={"_coconut": lambda: _coconut, "Get": lambda: Get, "Put": lambda: Put, "Sem": lambda: Sem, "T": lambda: T})  #93 (line in Coconut source)
        def _coconut_where_handler_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #93 (line in Coconut source)

            _coconut_match_check_1 = False  # type: _coconut.bool  #93 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #93 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #93 (line in Coconut source)
            if not _coconut_match_check_1:  #95 (line in Coconut source)
                if _coconut_match_args_len == 1:  #95 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_args[0]  #95 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_5, Get):  #95 (line in Coconut source)
                        _coconut_match_temp_6 = _coconut_match_data_fields(_coconut_match_temp_5, Get, 'Get', 0)  #95 (line in Coconut source)
                        if _coconut_match_temp_6 is not None:  #95 (line in Coconut source)
                            if not _coconut_match_kwargs:  #95 (line in Coconut source)
                                _coconut_match_check_1 = True  #95 (line in Coconut source)
                if _coconut_match_check_1:  #95 (line in Coconut source)

                    return _coconut_tail_call_of(embed)(readIORef(ref))  #95 (line in Coconut source)

            if not _coconut_match_check_1:  #96 (line in Coconut source)
                if _coconut_match_args_len == 1:  #96 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_args[0]  #96 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_7, Put):  #96 (line in Coconut source)
                        _coconut_match_temp_8 = _coconut_match_data_fields(_coconut_match_temp_7, Put, 'Put', 1)  #96 (line in Coconut source)
                        if _coconut_match_temp_8 is not None:  #96 (line in Coconut source)
                            _coconut_match_set_name_value = _coconut_match_temp_8[0]  #96 (line in Coconut source)
                            if not _coconut_match_kwargs:  #96 (line in Coconut source)
                                _coconut_match_check_1 = True  #96 (line in Coconut source)
                if _coconut_match_check_1:  #96 (line in Coconut source)
                    value = _coconut_match_set_name_value  #96 (line in Coconut source)

                    return _coconut_tail_call_of(embed)(writeIORef(ref, value))  #96 (line in Coconut source)



            if _coconut_match_check_1 is False:  #93 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def handler', _coconut_match_args, _coconut_match_kwargs)  #93 (line in Coconut source)




    return _coconut_tail_call_of(interpret)(State, _coconut_where_handler_0, m)  #92 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(runStateIORef)  #87 (line in Coconut source)


_coconut_typevar_S_2 = _coconut.typing.TypeVar("_coconut_typevar_S_2", infer_variance=True)  #99 (line in Coconut source)
_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #99 (line in Coconut source)

@_coconut_tco  #102 (line in Coconut source)
def stateToIO(state: _coconut_typevar_S_2, m: Action[_coconut_typevar_A_5]) -> Sem[(_coconut.typing.Tuple[_coconut_typevar_S_2, _coconut_typevar_A_5])]:  #99 (line in Coconut source)
    """
    stateToIO :: forall s r a. Member (Embed IO) r => s -> Sem (State s ': r) a -> Sem r (s, a)
    """  #102 (line in Coconut source)
    return _coconut_tail_call_of(embed(newIORef(state)).__bind__)(lambda ref: runStateIORef(ref, m).__bind__(  #103 (line in Coconut source)
        lambda x: embed(readIORef(ref)).__fmap__(lambda end: (end, x))))  #104 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(stateToIO)  #99 (line in Coconut source)


__all__ = [  #108 (line in Coconut source)
    "State",  #109 (line in Coconut source)
    "Get",  #110 (line in Coconut source)
    "Put",  #111 (line in Coconut source)
    "get",  #112 (line in Coconut source)
    "put",  #113 (line in Coconut source)
    "gets",  #114 (line in Coconut source)
    "modify",  #115 (line in Coconut source)
    "runState",  #116 (line in Coconut source)
    "evalState",  #117 (line in Coconut source)
    "execState",  #118 (line in Coconut source)
    "runStateIORef",  #119 (line in Coconut source)
    "stateToIO"]  #120 (line in Coconut source)
