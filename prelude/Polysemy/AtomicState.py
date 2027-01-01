#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x3f1fb8da

# Compiled with Coconut version 3.4.0-post_dev141
# This file was compiled from ../../prelude-source/Polysemy/AtomicState.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Polysemy.AtomicState (from the polysemy package): a State whose changes are
each made at once, so that threads can share it.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev141', '39', True)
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



if TYPE_CHECKING:  #6 (line in Coconut source)
    import typing as T  #6 (line in Coconut source)
else:  #6 (line in Coconut source)
    try:  #6 (line in Coconut source)
        T = _coconut.typing  #6 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #6 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #6 (line in Coconut source)

from prelude.base.types import Unit  #8 (line in Coconut source)
from prelude.Control.Concurrent.STM import TVar  #9 (line in Coconut source)
from prelude.Control.Concurrent.STM import atomically  #9 (line in Coconut source)
from prelude.Control.Concurrent.STM import readTVarIO  #9 (line in Coconut source)
from prelude.Control.Concurrent.STM import stateTVar  #9 (line in Coconut source)
from prelude.Data.IORef import IORef  #10 (line in Coconut source)
from prelude.Data.IORef import atomicModifyIORef  #10 (line in Coconut source)
from prelude.Data.IORef import newIORef  #10 (line in Coconut source)
from prelude.Data.IORef import readIORef  #10 (line in Coconut source)
from prelude.Polysemy.Internal import Action  #11 (line in Coconut source)
from prelude.Polysemy.Internal import Effect  #11 (line in Coconut source)
from prelude.Polysemy.Internal import Sem  #11 (line in Coconut source)
from prelude.Polysemy.Internal import embed  #11 (line in Coconut source)
from prelude.Polysemy.Internal import interpret  #11 (line in Coconut source)
from prelude.Polysemy.Internal import raiseUnder  #11 (line in Coconut source)
from prelude.Polysemy.Internal import send  #11 (line in Coconut source)
from prelude.Polysemy.State import State  #20 (line in Coconut source)
from prelude.Polysemy.State import evalState  #20 (line in Coconut source)
from prelude.Polysemy.State import execState  #20 (line in Coconut source)
from prelude.Polysemy.State import get  #20 (line in Coconut source)
from prelude.Polysemy.State import gets  #20 (line in Coconut source)
from prelude.Polysemy.State import put  #20 (line in Coconut source)
from prelude.Polysemy.State import runState  #20 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #23 (line in Coconut source)
class AtomicState(Effect[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_A_0]):  #23 (line in Coconut source)
    """
    data AtomicState s m a where
        AtomicState :: (s -> (s, a)) -> AtomicState s m a
        AtomicGet   :: AtomicState s m s
    """  #28 (line in Coconut source)


class Change(_coconut.NamedTuple("Change", [("func", '_coconut.typing.Callable[[T.Any], (_coconut.typing.Tuple[T.Any, T.Any])]')]), AtomicState[T.Any]):  #31 (line in Coconut source)
    __slots__ = ()  #31 (line in Coconut source)
    _coconut_is_data = True  #31 (line in Coconut source)
    __match_args__ = ('func',)  #31 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #31 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #31 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #31 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #31 (line in Coconut source)
    def __eq__(self, other):  #31 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #31 (line in Coconut source)
    def __hash__(self):  #31 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #31 (line in Coconut source)
    if not TYPE_CHECKING:  #31 (line in Coconut source)
        func: _coconut.typing.Callable[[T.Any], (_coconut.typing.Tuple[T.Any, T.Any])]  #31 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #31 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #31 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #31 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #31 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #31 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (func,) = _coconut.data_field_getters(1)  #31 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #31 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #31 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #31 (line in Coconut source)
        __iter_getitem__ = None  #31 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('func',))  #31 (line in Coconut source)
class AtomicGet(_coconut.collections.namedtuple("AtomicGet", ()), AtomicState[T.Any]):  #32 (line in Coconut source)
    __slots__ = ()  #32 (line in Coconut source)
    _coconut_is_data = True  #32 (line in Coconut source)
    __match_args__ = ()  #32 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #32 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #32 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #32 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #32 (line in Coconut source)
    def __eq__(self, other):  #32 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #32 (line in Coconut source)
    def __hash__(self):  #32 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #32 (line in Coconut source)
    if not TYPE_CHECKING:  #32 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #32 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #32 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #32 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #32 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #32 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #32 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #32 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #32 (line in Coconut source)
        __iter_getitem__ = None  #32 (line in Coconut source)



_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #35 (line in Coconut source)

@_coconut_tco  #38 (line in Coconut source)
def atomicState(func: _coconut.typing.Callable[[T.Any], (_coconut.typing.Tuple[T.Any, _coconut_typevar_A_1])]) -> Sem[_coconut_typevar_A_1]:  #35 (line in Coconut source)
    """
    atomicState :: forall s a r. Member (AtomicState s) r => (s -> (s, a)) -> Sem r a
    """  #38 (line in Coconut source)
    return _coconut_tail_call_of(send)(Change(func))  #39 (line in Coconut source)


#: atomicGet :: forall s r. Member (AtomicState s) r => Sem r s
if not TYPE_CHECKING: _coconut_lazy_annotate_def(atomicState)  #35 (line in Coconut source)


atomicGet: Sem[T.Any] = send(AtomicGet())  #43 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #43 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #46 (line in Coconut source)

@_coconut_tco  #49 (line in Coconut source)
def atomicGets(func: _coconut.typing.Callable[[T.Any], _coconut_typevar_A_2]) -> Sem[_coconut_typevar_A_2]:  #46 (line in Coconut source)
    """
    atomicGets :: forall s s' r. Member (AtomicState s) r => (s -> s') -> Sem r s'
    """  #49 (line in Coconut source)
    return _coconut_tail_call_of(atomicGet.__fmap__)(func)  #50 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(atomicGets)  #46 (line in Coconut source)


@_coconut_tco  #53 (line in Coconut source)
def atomicPut(value: T.Any) -> Sem[Unit]:  #53 (line in Coconut source)
    """
    atomicPut :: Member (AtomicState s) r => s -> Sem r ()
    """  #56 (line in Coconut source)
    return _coconut_tail_call_of(atomicState)(lambda _: (value, ()))  #57 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(atomicPut)  #53 (line in Coconut source)


@_coconut_tco  #60 (line in Coconut source)
def atomicModify(func: _coconut.typing.Callable[[T.Any], T.Any]) -> Sem[Unit]:  #60 (line in Coconut source)
    """
    atomicModify :: Member (AtomicState s) r => (s -> s) -> Sem r ()
    """  #63 (line in Coconut source)
    return _coconut_tail_call_of(atomicState)(lambda value: (func(value), ()))  #64 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(atomicModify)  #60 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #67 (line in Coconut source)

@_coconut_tco  #70 (line in Coconut source)
def runAtomicStateIORef(ref: IORef[T.Any], m: Action[_coconut_typevar_A_3]) -> Sem[_coconut_typevar_A_3]:  #67 (line in Coconut source)
    """
    runAtomicStateIORef :: forall s r a. Member (Embed IO) r => IORef s -> Sem (AtomicState s ': r) a -> Sem r a
    """  #70 (line in Coconut source)
    if TYPE_CHECKING:  #72 (line in Coconut source)
        @_coconut_tco  #72 (line in Coconut source)
        def _coconut_where_handler_0(op: _coconut.typing.Union[Change, AtomicGet]) -> Sem[T.Any]:  #72 (line in Coconut source)

            def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #72 (line in Coconut source)
                if _coconut.isinstance(op, Change) or _coconut.isinstance(op, AtomicGet):  #72 (line in Coconut source)
                    pass  #72 (line in Coconut source)
                else:  #72 (line in Coconut source)
                    _coconut.match_must_be_total(op)  #72 (line in Coconut source)
            if _coconut.isinstance(op, Change):  #74 (line in Coconut source)
                func = op.func  #74 (line in Coconut source)
                return embed(atomicModifyIORef(ref, func))  #74 (line in Coconut source)
            if _coconut.isinstance(op, AtomicGet):  #75 (line in Coconut source)
                return embed(readIORef(ref))  #75 (line in Coconut source)


            raise _coconut.NotImplementedError  #72 (line in Coconut source)
    else:  #72 (line in Coconut source)
        @_coconut_tco  #72 (line in Coconut source)
        @_coconut_match_params('1 op', {"op": '_coconut.typing.Union[Change, AtomicGet]', "return": 'Sem[T.Any]'}, closure={"_coconut": lambda: _coconut, "Change": lambda: Change, "AtomicGet": lambda: AtomicGet, "Sem": lambda: Sem, "T": lambda: T})  #72 (line in Coconut source)
        def _coconut_where_handler_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #72 (line in Coconut source)

            _coconut_match_check_0 = False  # type: _coconut.bool  #72 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #72 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #72 (line in Coconut source)
            if not _coconut_match_check_0:  #74 (line in Coconut source)
                if _coconut_match_args_len == 1:  #74 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_match_args[0]  #74 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_0, Change):  #74 (line in Coconut source)
                        _coconut_match_temp_1 = _coconut_match_data_fields(_coconut_match_temp_0, Change, 'Change', 1)  #74 (line in Coconut source)
                        if _coconut_match_temp_1 is not None:  #74 (line in Coconut source)
                            _coconut_match_set_name_func = _coconut_match_temp_1[0]  #74 (line in Coconut source)
                            if not _coconut_match_kwargs:  #74 (line in Coconut source)
                                _coconut_match_check_0 = True  #74 (line in Coconut source)
                if _coconut_match_check_0:  #74 (line in Coconut source)
                    func = _coconut_match_set_name_func  #74 (line in Coconut source)

                    return _coconut_tail_call_of(embed)(atomicModifyIORef(ref, func))  #74 (line in Coconut source)

            if not _coconut_match_check_0:  #75 (line in Coconut source)
                if _coconut_match_args_len == 1:  #75 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_args[0]  #75 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_2, AtomicGet):  #75 (line in Coconut source)
                        _coconut_match_temp_3 = _coconut_match_data_fields(_coconut_match_temp_2, AtomicGet, 'AtomicGet', 0)  #75 (line in Coconut source)
                        if _coconut_match_temp_3 is not None:  #75 (line in Coconut source)
                            if not _coconut_match_kwargs:  #75 (line in Coconut source)
                                _coconut_match_check_0 = True  #75 (line in Coconut source)
                if _coconut_match_check_0:  #75 (line in Coconut source)

                    return _coconut_tail_call_of(embed)(readIORef(ref))  #75 (line in Coconut source)



            if _coconut_match_check_0 is False:  #72 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def handler', _coconut_match_args, _coconut_match_kwargs)  #72 (line in Coconut source)




    return _coconut_tail_call_of(interpret)(AtomicState, _coconut_where_handler_0, m)  #71 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(runAtomicStateIORef)  #67 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #78 (line in Coconut source)

@_coconut_tco  #81 (line in Coconut source)
def runAtomicStateTVar(tvar: TVar[T.Any], m: Action[_coconut_typevar_A_4]) -> Sem[_coconut_typevar_A_4]:  #78 (line in Coconut source)
    """
    runAtomicStateTVar :: Member (Embed IO) r => TVar s -> Sem (AtomicState s ': r) a -> Sem r a
    """  #81 (line in Coconut source)
    if TYPE_CHECKING:  #83 (line in Coconut source)
        @_coconut_tco  #83 (line in Coconut source)
        def _coconut_where_handler_1(op: _coconut.typing.Union[Change, AtomicGet]) -> Sem[T.Any]:  #83 (line in Coconut source)

            def _coconut_case_def_exhaustiveness_check_0_1() -> None:  #83 (line in Coconut source)
                if _coconut.isinstance(op, Change) or _coconut.isinstance(op, AtomicGet):  #83 (line in Coconut source)
                    pass  #83 (line in Coconut source)
                else:  #83 (line in Coconut source)
                    _coconut.match_must_be_total(op)  #83 (line in Coconut source)
            if _coconut.isinstance(op, Change):  #86 (line in Coconut source)
                func = op.func  #86 (line in Coconut source)
                return embed(atomically(stateTVar(tvar, lambda x: func(x)[::-1])))  #86 (line in Coconut source)
            if _coconut.isinstance(op, AtomicGet):  #87 (line in Coconut source)
                return embed(readTVarIO(tvar))  #87 (line in Coconut source)


            raise _coconut.NotImplementedError  #83 (line in Coconut source)
    else:  #83 (line in Coconut source)
        @_coconut_tco  #83 (line in Coconut source)
        @_coconut_match_params('1 op', {"op": '_coconut.typing.Union[Change, AtomicGet]', "return": 'Sem[T.Any]'}, closure={"_coconut": lambda: _coconut, "Change": lambda: Change, "AtomicGet": lambda: AtomicGet, "Sem": lambda: Sem, "T": lambda: T})  #83 (line in Coconut source)
        def _coconut_where_handler_1(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #83 (line in Coconut source)

            _coconut_match_check_1 = False  # type: _coconut.bool  #83 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #83 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #83 (line in Coconut source)
            # (stateTVar's functions have their results the other way around)
            if not _coconut_match_check_1:  #86 (line in Coconut source)
                if _coconut_match_args_len == 1:  #86 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_args[0]  #86 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_4, Change):  #86 (line in Coconut source)
                        _coconut_match_temp_5 = _coconut_match_data_fields(_coconut_match_temp_4, Change, 'Change', 1)  #86 (line in Coconut source)
                        if _coconut_match_temp_5 is not None:  #86 (line in Coconut source)
                            _coconut_match_set_name_func = _coconut_match_temp_5[0]  #86 (line in Coconut source)
                            if not _coconut_match_kwargs:  #86 (line in Coconut source)
                                _coconut_match_check_1 = True  #86 (line in Coconut source)
                if _coconut_match_check_1:  #86 (line in Coconut source)
                    func = _coconut_match_set_name_func  #86 (line in Coconut source)

                    return _coconut_tail_call_of(embed)(atomically(stateTVar(tvar, lambda x: func(x)[::-1])))  #86 (line in Coconut source)

            if not _coconut_match_check_1:  #87 (line in Coconut source)
                if _coconut_match_args_len == 1:  #87 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_args[0]  #87 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_6, AtomicGet):  #87 (line in Coconut source)
                        _coconut_match_temp_7 = _coconut_match_data_fields(_coconut_match_temp_6, AtomicGet, 'AtomicGet', 0)  #87 (line in Coconut source)
                        if _coconut_match_temp_7 is not None:  #87 (line in Coconut source)
                            if not _coconut_match_kwargs:  #87 (line in Coconut source)
                                _coconut_match_check_1 = True  #87 (line in Coconut source)
                if _coconut_match_check_1:  #87 (line in Coconut source)

                    return _coconut_tail_call_of(embed)(readTVarIO(tvar))  #87 (line in Coconut source)



            if _coconut_match_check_1 is False:  #83 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def handler', _coconut_match_args, _coconut_match_kwargs)  #83 (line in Coconut source)




    return _coconut_tail_call_of(interpret)(AtomicState, _coconut_where_handler_1, m)  #82 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(runAtomicStateTVar)  #78 (line in Coconut source)


_coconut_typevar_S_0 = _coconut.typing.TypeVar("_coconut_typevar_S_0", infer_variance=True)  #90 (line in Coconut source)
_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #90 (line in Coconut source)

@_coconut_tco  #93 (line in Coconut source)
def atomicStateToIO(state: _coconut_typevar_S_0, m: Action[_coconut_typevar_A_5]) -> Sem[(_coconut.typing.Tuple[_coconut_typevar_S_0, _coconut_typevar_A_5])]:  #90 (line in Coconut source)
    """
    atomicStateToIO :: forall s r a. Member (Embed IO) r => s -> Sem (AtomicState s ': r) a -> Sem r (s, a)
    """  #93 (line in Coconut source)
    return _coconut_tail_call_of(embed(newIORef(state)).__bind__)(lambda ref: runAtomicStateIORef(ref, m).__bind__(  #94 (line in Coconut source)
        lambda x: embed(readIORef(ref)).__fmap__(lambda end: (end, x))))  #95 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(atomicStateToIO)  #90 (line in Coconut source)


_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #99 (line in Coconut source)

@_coconut_tco  #102 (line in Coconut source)
def atomicStateToState(m: Action[_coconut_typevar_A_6]) -> Sem[_coconut_typevar_A_6]:  #99 (line in Coconut source)
    """
    atomicStateToState :: Member (State s) r => Sem (AtomicState s ': r) a -> Sem r a
    """  #102 (line in Coconut source)
    return _coconut_tail_call_of(interpret)(AtomicState, _with_state, m)  #103 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(atomicStateToState)  #99 (line in Coconut source)


if TYPE_CHECKING:  #106 (line in Coconut source)
    @_coconut_tco  #106 (line in Coconut source)
    def _with_state(op: _coconut.typing.Union[Change, AtomicGet]) -> Sem[T.Any]:  #106 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_2() -> None:  #106 (line in Coconut source)
            if _coconut.isinstance(op, Change) or _coconut.isinstance(op, AtomicGet):  #106 (line in Coconut source)
                pass  #106 (line in Coconut source)
            else:  #106 (line in Coconut source)
                _coconut.match_must_be_total(op)  #106 (line in Coconut source)
        if _coconut.isinstance(op, Change):  #108 (line in Coconut source)
            func = op.func  #108 (line in Coconut source)
            if TYPE_CHECKING:  #109 (line in Coconut source)
                _coconut_lambda_0 = (lambda _coconut_lambda_arg_0: ([(put(state).__fmap__(const(x))) for [state, x] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #109 (line in Coconut source)
            else:  #109 (line in Coconut source)
                @_coconut_tco  #109 (line in Coconut source)
                @_coconut_match_params('1 _coconut_match_arg_0')  #109 (line in Coconut source)
                def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #109 (line in Coconut source)
                    if TYPE_CHECKING:  #109 (line in Coconut source)
                        _coconut_match_set_name_state = _coconut.unmatched  #109 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut.unmatched  #109 (line in Coconut source)
                        state = _coconut.unmatched  #109 (line in Coconut source)
                        x = _coconut.unmatched  #109 (line in Coconut source)
                    _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #109 (line in Coconut source)

                    _coconut_match_args_len = _coconut.len(_coconut_match_args)  #109 (line in Coconut source)
                    if not (_coconut_match_args_len == 1):  #109 (line in Coconut source)
                        raise _coconut_FunctionMatchError('def ((state, x))', _coconut_match_args, _coconut_match_kwargs)  #109 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_args[0]  #109 (line in Coconut source)
                    if not (((_coconut.isinstance(_coconut_match_temp_8, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_8, _coconut.list) or _coconut.isinstance(_coconut_match_temp_8, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_8, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_8) == 2)):  #109 (line in Coconut source)
                        raise _coconut_FunctionMatchError('def ((state, x))', _coconut_match_args, _coconut_match_kwargs)  #109 (line in Coconut source)
                    _coconut_match_set_name_state = _coconut_match_temp_8[0]  #109 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_8[1]  #109 (line in Coconut source)
                    if _coconut_match_kwargs:  #109 (line in Coconut source)
                        raise _coconut_FunctionMatchError('def ((state, x))', _coconut_match_args, _coconut_match_kwargs)  #109 (line in Coconut source)
                    state = _coconut_match_set_name_state  #109 (line in Coconut source)
                    x = _coconut_match_set_name_x  #109 (line in Coconut source)
                    if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_8, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_8, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_8, _coconut.str_like_types)):  #109 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((state, x))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #109 (line in Coconut source)
                    return _coconut_tail_call_of(put(state).__fmap__)(const(x))  #109 (line in Coconut source)

            return gets(func).__bind__(((lambda _coconut_lambda_arg_0: ([(put(state).__fmap__(const(x))) for [state, x] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_0))  #109 (line in Coconut source)
        if _coconut.isinstance(op, AtomicGet):  #110 (line in Coconut source)
            return get  #110 (line in Coconut source)


        raise _coconut.NotImplementedError  #106 (line in Coconut source)
else:  #106 (line in Coconut source)
    @_coconut_tco  #106 (line in Coconut source)
    @_coconut_match_params('1 op', {"op": '_coconut.typing.Union[Change, AtomicGet]', "return": 'Sem[T.Any]'})  #106 (line in Coconut source)
    def _with_state(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #106 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #106 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #106 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #106 (line in Coconut source)
        if not _coconut_match_check_2:  #108 (line in Coconut source)
            if _coconut_match_args_len == 1:  #108 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[0]  #108 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_9, Change):  #108 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_data_fields(_coconut_match_temp_9, Change, 'Change', 1)  #108 (line in Coconut source)
                    if _coconut_match_temp_10 is not None:  #108 (line in Coconut source)
                        _coconut_match_set_name_func = _coconut_match_temp_10[0]  #108 (line in Coconut source)
                        if not _coconut_match_kwargs:  #108 (line in Coconut source)
                            _coconut_match_check_2 = True  #108 (line in Coconut source)
            if _coconut_match_check_2:  #108 (line in Coconut source)
                func = _coconut_match_set_name_func  #108 (line in Coconut source)

                if TYPE_CHECKING:  #109 (line in Coconut source)
                    _coconut_lambda_0 = (lambda _coconut_lambda_arg_0: ([(put(state).__fmap__(const(x))) for [state, x] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #109 (line in Coconut source)
                else:  #109 (line in Coconut source)
                    @_coconut_tco  #109 (line in Coconut source)
                    @_coconut_match_params('1 _coconut_match_arg_0')  #109 (line in Coconut source)
                    def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #109 (line in Coconut source)
                        if TYPE_CHECKING:  #109 (line in Coconut source)
                            _coconut_match_set_name_state = _coconut.unmatched  #109 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut.unmatched  #109 (line in Coconut source)
                            state = _coconut.unmatched  #109 (line in Coconut source)
                            x = _coconut.unmatched  #109 (line in Coconut source)
                        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #109 (line in Coconut source)

                        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #109 (line in Coconut source)
                        if not (_coconut_match_args_len == 1):  #109 (line in Coconut source)
                            raise _coconut_FunctionMatchError('def ((state, x))', _coconut_match_args, _coconut_match_kwargs)  #109 (line in Coconut source)
                        _coconut_match_temp_8 = _coconut_match_args[0]  #109 (line in Coconut source)
                        if not (((_coconut.isinstance(_coconut_match_temp_8, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_8, _coconut.list) or _coconut.isinstance(_coconut_match_temp_8, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_8, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_8) == 2)):  #109 (line in Coconut source)
                            raise _coconut_FunctionMatchError('def ((state, x))', _coconut_match_args, _coconut_match_kwargs)  #109 (line in Coconut source)
                        _coconut_match_set_name_state = _coconut_match_temp_8[0]  #109 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_8[1]  #109 (line in Coconut source)
                        if _coconut_match_kwargs:  #109 (line in Coconut source)
                            raise _coconut_FunctionMatchError('def ((state, x))', _coconut_match_args, _coconut_match_kwargs)  #109 (line in Coconut source)
                        state = _coconut_match_set_name_state  #109 (line in Coconut source)
                        x = _coconut_match_set_name_x  #109 (line in Coconut source)
                        if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_8, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_8, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_8, _coconut.str_like_types)):  #109 (line in Coconut source)
                            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((state, x))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #109 (line in Coconut source)
                        return _coconut_tail_call_of(put(state).__fmap__)(const(x))  #109 (line in Coconut source)

                return _coconut_tail_call_of(gets(func).__bind__)(((lambda _coconut_lambda_arg_0: ([(put(state).__fmap__(const(x))) for [state, x] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_0))  #109 (line in Coconut source)

        if not _coconut_match_check_2:  #110 (line in Coconut source)
            if _coconut_match_args_len == 1:  #110 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[0]  #110 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_11, AtomicGet):  #110 (line in Coconut source)
                    _coconut_match_temp_12 = _coconut_match_data_fields(_coconut_match_temp_11, AtomicGet, 'AtomicGet', 0)  #110 (line in Coconut source)
                    if _coconut_match_temp_12 is not None:  #110 (line in Coconut source)
                        if not _coconut_match_kwargs:  #110 (line in Coconut source)
                            _coconut_match_check_2 = True  #110 (line in Coconut source)
            if _coconut_match_check_2:  #110 (line in Coconut source)

                return get  #110 (line in Coconut source)



        if _coconut_match_check_2 is False:  #106 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _with_state', _coconut_match_args, _coconut_match_kwargs)  #106 (line in Coconut source)




_coconut_typevar_S_1 = _coconut.typing.TypeVar("_coconut_typevar_S_1", infer_variance=True)  #113 (line in Coconut source)
_coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #113 (line in Coconut source)

@_coconut_tco  #116 (line in Coconut source)
def runAtomicStateViaState(state: _coconut_typevar_S_1, m: Action[_coconut_typevar_A_7]) -> Sem[(_coconut.typing.Tuple[_coconut_typevar_S_1, _coconut_typevar_A_7])]:  #113 (line in Coconut source)
    """
    runAtomicStateViaState :: s -> Sem (AtomicState s ': r) a -> Sem r (s, a)
    """  #116 (line in Coconut source)
    return _coconut_tail_call_of(runState)(state, atomicStateToState(raiseUnder(AtomicState, State, m)))  #117 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runAtomicStateViaState)  #113 (line in Coconut source)


_coconut_typevar_A_8 = _coconut.typing.TypeVar("_coconut_typevar_A_8", infer_variance=True)  #120 (line in Coconut source)

@_coconut_tco  #123 (line in Coconut source)
def evalAtomicStateViaState(state: T.Any, m: Action[_coconut_typevar_A_8]) -> Sem[_coconut_typevar_A_8]:  #120 (line in Coconut source)
    """
    evalAtomicStateViaState :: s -> Sem (AtomicState s ': r) a -> Sem r a
    """  #123 (line in Coconut source)
    return _coconut_tail_call_of(evalState)(state, atomicStateToState(raiseUnder(AtomicState, State, m)))  #124 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(evalAtomicStateViaState)  #120 (line in Coconut source)


_coconut_typevar_S_2 = _coconut.typing.TypeVar("_coconut_typevar_S_2", infer_variance=True)  #127 (line in Coconut source)

@_coconut_tco  #130 (line in Coconut source)
def execAtomicStateViaState(state: _coconut_typevar_S_2, m: Action[T.Any]) -> Sem[_coconut_typevar_S_2]:  #127 (line in Coconut source)
    """
    execAtomicStateViaState :: s -> Sem (AtomicState s ': r) a -> Sem r s
    """  #130 (line in Coconut source)
    return _coconut_tail_call_of(execState)(state, atomicStateToState(raiseUnder(AtomicState, State, m)))  #131 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(execAtomicStateViaState)  #127 (line in Coconut source)


__all__ = [  #134 (line in Coconut source)
    "AtomicState",  #135 (line in Coconut source)
    "Change",  #136 (line in Coconut source)
    "AtomicGet",  #137 (line in Coconut source)
    "atomicState",  #138 (line in Coconut source)
    "atomicGet",  #139 (line in Coconut source)
    "atomicGets",  #140 (line in Coconut source)
    "atomicPut",  #141 (line in Coconut source)
    "atomicModify",  #142 (line in Coconut source)
    "runAtomicStateIORef",  #143 (line in Coconut source)
    "runAtomicStateTVar",  #144 (line in Coconut source)
    "atomicStateToIO",  #145 (line in Coconut source)
    "atomicStateToState",  #146 (line in Coconut source)
    "runAtomicStateViaState",  #147 (line in Coconut source)
    "evalAtomicStateViaState",  #148 (line in Coconut source)
    "execAtomicStateViaState"]  #149 (line in Coconut source)
