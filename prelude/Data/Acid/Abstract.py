#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x4c6a9c94

# Compiled with Coconut version 3.4.0-post_dev141
# This file was compiled from ../../../prelude-source/Data/Acid/Abstract.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.Acid.Abstract: what can be done with a state, wherever it is.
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

from prelude.base.classes import liftIO  #7 (line in Coconut source)
from prelude.base.do_notation import do  #8 (line in Coconut source)
from prelude.base.foldable import mapM_  #9 (line in Coconut source)
from prelude.base.io import IO  #10 (line in Coconut source)
from prelude.base.types import Either  #11 (line in Coconut source)
from prelude.base.types import Unit  #11 (line in Coconut source)
from prelude.base.types import either  #11 (line in Coconut source)
from prelude.Control.Concurrent import myThreadId  #12 (line in Coconut source)
from prelude.Control.Concurrent import throwTo  #12 (line in Coconut source)
from prelude.Control.Concurrent.MVar import MVar  #13 (line in Coconut source)
from prelude.Control.Concurrent.MVar import newEmptyMVar  #13 (line in Coconut source)
from prelude.Control.Concurrent.MVar import putMVar  #13 (line in Coconut source)
from prelude.Control.Concurrent.MVar import takeMVar  #13 (line in Coconut source)
from prelude.Control.Exception import throwIO  #14 (line in Coconut source)
from prelude.Data.Acid.Common import Query  #15 (line in Coconut source)
from prelude.Data.Acid.Common import Tagged  #15 (line in Coconut source)
from prelude.Data.Acid.Common import Update  #15 (line in Coconut source)

#: where the result of an update goes, or why there isn't one
_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #18 (line in Coconut source)
if TYPE_CHECKING:  #18 (line in Coconut source)
    Outcome = _coconut.TypeAliasType("Outcome", '_coconut.typing.Callable[[Either[BaseException, _coconut_typevar_A_0]], IO[Unit]]', type_params=(_coconut_typevar_A_0,))  # type: _coconut.typing.TypeAlias  #18 (line in Coconut source)
else:  #18 (line in Coconut source)
    Outcome = _coconut_type_alias('Outcome', '_coconut.typing.Callable[[Either[BaseException, _coconut_typevar_A_0]], IO[Unit]]', _coconut.globals(), None, None, (_coconut_typevar_A_0,))  #18 (line in Coconut source)



_coconut_typevar_S_0 = _coconut.typing.TypeVar("_coconut_typevar_S_0", infer_variance=True)  #21 (line in Coconut source)
if TYPE_CHECKING:  #21 (line in Coconut source)
    class _coconut_data_fields_AcidState(_coconut.typing.Tuple['_coconut.typing.Callable[[Update[_coconut_typevar_S_0, T.Any], Outcome[T.Any]], IO[Unit]]', '_coconut.typing.Callable[[Tagged, Outcome[bytes]], IO[Unit]]', '_coconut.typing.Callable[[Query[_coconut_typevar_S_0, T.Any]], IO[T.Any]]', '_coconut.typing.Callable[[Tagged], IO[bytes]]', 'IO[Unit]', 'IO[Unit]', 'IO[Unit]', 'T.Any'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_S_0]):  #21 (line in Coconut source)
        __match_args__ = ('scheduleWith', 'scheduleColdWith', 'queryWith', 'queryCold', 'checkpoint', 'archive', 'close', 'acidSubState')  #21 (line in Coconut source)
        def __new__(cls,  #21 (line in Coconut source)
            scheduleWith: '_coconut.typing.Callable[[Update[_coconut_typevar_S_0, T.Any], Outcome[T.Any]], IO[Unit]]',  #22 (line in Coconut source)
            scheduleColdWith: '_coconut.typing.Callable[[Tagged, Outcome[bytes]], IO[Unit]]',  #23 (line in Coconut source)
            queryWith: '_coconut.typing.Callable[[Query[_coconut_typevar_S_0, T.Any]], IO[T.Any]]',  #24 (line in Coconut source)
            queryCold: '_coconut.typing.Callable[[Tagged], IO[bytes]]',  #25 (line in Coconut source)
            checkpoint: 'IO[Unit]',  #26 (line in Coconut source)
            archive: 'IO[Unit]',  #27 (line in Coconut source)
            close: 'IO[Unit]',  #28 (line in Coconut source)
            acidSubState: 'T.Any'):  #29 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #21 (line in Coconut source)
        @_coconut.property  #21 (line in Coconut source)
        def scheduleWith(self) -> '_coconut.typing.Callable[[Update[_coconut_typevar_S_0, T.Any], Outcome[T.Any]], IO[Unit]]':  #21 (line in Coconut source)
            raise _coconut.NotImplementedError()  #21 (line in Coconut source)
        @_coconut.property  #21 (line in Coconut source)
        def scheduleColdWith(self) -> '_coconut.typing.Callable[[Tagged, Outcome[bytes]], IO[Unit]]':  #21 (line in Coconut source)
            raise _coconut.NotImplementedError()  #21 (line in Coconut source)
        @_coconut.property  #21 (line in Coconut source)
        def queryWith(self) -> '_coconut.typing.Callable[[Query[_coconut_typevar_S_0, T.Any]], IO[T.Any]]':  #21 (line in Coconut source)
            raise _coconut.NotImplementedError()  #21 (line in Coconut source)
        @_coconut.property  #21 (line in Coconut source)
        def queryCold(self) -> '_coconut.typing.Callable[[Tagged], IO[bytes]]':  #21 (line in Coconut source)
            raise _coconut.NotImplementedError()  #21 (line in Coconut source)
        @_coconut.property  #21 (line in Coconut source)
        def checkpoint(self) -> 'IO[Unit]':  #21 (line in Coconut source)
            raise _coconut.NotImplementedError()  #21 (line in Coconut source)
        @_coconut.property  #21 (line in Coconut source)
        def archive(self) -> 'IO[Unit]':  #21 (line in Coconut source)
            raise _coconut.NotImplementedError()  #21 (line in Coconut source)
        @_coconut.property  #21 (line in Coconut source)
        def close(self) -> 'IO[Unit]':  #21 (line in Coconut source)
            raise _coconut.NotImplementedError()  #21 (line in Coconut source)
        @_coconut.property  #21 (line in Coconut source)
        def acidSubState(self) -> 'T.Any':  #21 (line in Coconut source)
            raise _coconut.NotImplementedError()  #21 (line in Coconut source)
else:  #21 (line in Coconut source)
    class _coconut_data_fields_AcidState(_coconut.NamedTuple("AcidState", [("scheduleWith", '_coconut.typing.Callable[[Update[_coconut_typevar_S_0, T.Any], Outcome[T.Any]], IO[Unit]]'), ("scheduleColdWith", '_coconut.typing.Callable[[Tagged, Outcome[bytes]], IO[Unit]]'), ("queryWith", '_coconut.typing.Callable[[Query[_coconut_typevar_S_0, T.Any]], IO[T.Any]]'), ("queryCold", '_coconut.typing.Callable[[Tagged], IO[bytes]]'), ("checkpoint", 'IO[Unit]'), ("archive", 'IO[Unit]'), ("close", 'IO[Unit]'), ("acidSubState", 'T.Any')]), _coconut.typing.Generic[_coconut_typevar_S_0]):  #21 (line in Coconut source)
        __slots__ = ()  #21 (line in Coconut source)
class AcidState(_coconut_data_fields_AcidState[_coconut_typevar_S_0], _coconut.typing.Generic[_coconut_typevar_S_0]):  #21 (line in Coconut source)
    """
    data AcidState st
    -- a state that events can be done to, each one entirely or not at all, and
    --  one after another. `update` returns only once the event would survive
    --  the power going out.
    """  #36 (line in Coconut source)
    __slots__ = ()  #21 (line in Coconut source)
    _coconut_is_data = True  #21 (line in Coconut source)
    __match_args__ = ('scheduleWith', 'scheduleColdWith', 'queryWith', 'queryCold', 'checkpoint', 'archive', 'close', 'acidSubState')  #21 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #21 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #21 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #21 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #21 (line in Coconut source)
    def __eq__(self, other):  #21 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #21 (line in Coconut source)
    def __hash__(self):  #21 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #21 (line in Coconut source)
    if not TYPE_CHECKING:  #21 (line in Coconut source)
        scheduleWith: _coconut.typing.Callable[[Update[_coconut_typevar_S_0, T.Any], Outcome[T.Any]], IO[Unit]]  #21 (line in Coconut source)
        scheduleColdWith: _coconut.typing.Callable[[Tagged, Outcome[bytes]], IO[Unit]]  #21 (line in Coconut source)
        queryWith: _coconut.typing.Callable[[Query[_coconut_typevar_S_0, T.Any]], IO[T.Any]]  #21 (line in Coconut source)
        queryCold: _coconut.typing.Callable[[Tagged], IO[bytes]]  #21 (line in Coconut source)
        checkpoint: IO[Unit]  #21 (line in Coconut source)
        archive: IO[Unit]  #21 (line in Coconut source)
        close: IO[Unit]  #21 (line in Coconut source)
        acidSubState: T.Any  #21 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #21 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #21 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #21 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #21 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #21 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (scheduleWith, scheduleColdWith, queryWith, queryCold, checkpoint, archive, close, acidSubState,) = _coconut.data_field_getters(8)  #21 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #21 (line in Coconut source)

    def __repr__(self) -> str:  #37 (line in Coconut source)
        return f"<AcidState {self.acidSubState!r}>"  #37 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('scheduleWith', 'scheduleColdWith', 'queryWith', 'queryCold', 'checkpoint', 'archive', 'close', 'acidSubState'))  #37 (line in Coconut source)

@do  #40 (line in Coconut source)
@_coconut_lazy_annotated  #41 (line in Coconut source)
async def _waiting_for(schedule: _coconut.typing.Callable[[Outcome[T.Any]], IO[Unit]]) -> IO[T.Any]:  #41 (line in Coconut source)
    mvar: MVar[Either[BaseException, T.Any]] = await newEmptyMVar  #42 (line in Coconut source)
    await schedule(_coconut_partial(putMVar, mvar))  #43 (line in Coconut source)
    outcome = await takeMVar(mvar)  #44 (line in Coconut source)
    return either(throwIO, IO.__pure__, outcome)  #45 (line in Coconut source)



@do  #48 (line in Coconut source)
@_coconut_lazy_annotated  #49 (line in Coconut source)
async def _result_mvar(schedule: _coconut.typing.Callable[[Outcome[T.Any]], IO[Unit]]) -> IO[MVar[T.Any]]:  #49 (line in Coconut source)
    """An MVar that only gets a result; an error goes to this thread."""  #50 (line in Coconut source)
    mvar: MVar[T.Any] = await newEmptyMVar  #51 (line in Coconut source)
    me = await myThreadId  #52 (line in Coconut source)
    await schedule(_coconut_partial(either, _coconut_partial(throwTo, me), _coconut_partial(putMVar, mvar)))  #53 (line in Coconut source)
    return IO.__pure__(mvar)  #54 (line in Coconut source)



_coconut_typevar_S_1 = _coconut.typing.TypeVar("_coconut_typevar_S_1", infer_variance=True)  #57 (line in Coconut source)
_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #57 (line in Coconut source)

@_coconut_tco  #63 (line in Coconut source)
def scheduleUpdate(acid: AcidState[_coconut_typevar_S_1], event: Update[_coconut_typevar_S_1, _coconut_typevar_A_1]) -> IO[MVar[_coconut_typevar_A_1]]:  #57 (line in Coconut source)
    """
    scheduleUpdate :: UpdateEvent event => AcidState (EventState event) -> event -> IO (MVar (EventResult event))
    -- an update whose result comes later, in the MVar, once it's been written;
    --  until then, a query doesn't see what it did either. If it can't be
    --  written, the error is thrown to this thread.
    """  #63 (line in Coconut source)
    return _coconut_tail_call_of(_result_mvar)(_coconut_partial(acid.scheduleWith, event))  #64 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(scheduleUpdate)  #57 (line in Coconut source)


@_coconut_tco  #67 (line in Coconut source)
def scheduleColdUpdate(acid: AcidState[T.Any], tagged: Tagged) -> IO[MVar[bytes]]:  #67 (line in Coconut source)
    """
    scheduleColdUpdate :: AcidState st -> Tagged ByteString -> IO (MVar ByteString)
    -- an event that's bytes already, as is its result
    """  #71 (line in Coconut source)
    return _coconut_tail_call_of(_result_mvar)(_coconut_partial(acid.scheduleColdWith, tagged))  #72 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(scheduleColdUpdate)  #67 (line in Coconut source)


_coconut_typevar_S_2 = _coconut.typing.TypeVar("_coconut_typevar_S_2", infer_variance=True)  #75 (line in Coconut source)
_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #75 (line in Coconut source)

@_coconut_tco  #81 (line in Coconut source)
def update(acid: AcidState[_coconut_typevar_S_2], event: Update[_coconut_typevar_S_2, _coconut_typevar_A_2]) -> IO[_coconut_typevar_A_2]:  #75 (line in Coconut source)
    """
    update :: UpdateEvent event => AcidState (EventState event) -> event -> IO (EventResult event)
    -- does an event, and waits until it's written; that takes as long as the
    --  disk does, but many threads can do it at once. If the event fails
    --  with an exception, nothing has changed.
    """  #81 (line in Coconut source)
    return _coconut_tail_call_of(_waiting_for)(_coconut_partial(acid.scheduleWith, event))  #82 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(update)  #75 (line in Coconut source)


_coconut_typevar_S_3 = _coconut.typing.TypeVar("_coconut_typevar_S_3", infer_variance=True)  #85 (line in Coconut source)

@_coconut_tco  #88 (line in Coconut source)
def update_(acid: AcidState[_coconut_typevar_S_3], event: Update[_coconut_typevar_S_3, T.Any]) -> T.Any:  #85 (line in Coconut source)
    """
    update' :: (UpdateEvent event, MonadIO m) => AcidState (EventState event) -> event -> m (EventResult event)
    """  #88 (line in Coconut source)
    return _coconut_tail_call_of(liftIO)(update(acid, event))  #89 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(update_)  #85 (line in Coconut source)


_coconut_typevar_S_4 = _coconut.typing.TypeVar("_coconut_typevar_S_4", infer_variance=True)  #92 (line in Coconut source)

@_coconut_tco  #96 (line in Coconut source)
def groupUpdates(acid: AcidState[_coconut_typevar_S_4], events: _coconut.typing.Sequence[Update[_coconut_typevar_S_4, T.Any]]) -> IO[Unit]:  #92 (line in Coconut source)
    """
    groupUpdates :: UpdateEvent event => AcidState (EventState event) -> [event] -> IO ()
    -- many updates, which only waits for the last one to be written
    """  #96 (line in Coconut source)
    if not events:  #97 (line in Coconut source)
        return _coconut_tail_call_of(IO.__pure__)(())  #97 (line in Coconut source)
    return _coconut_tail_call_of(mapM_(lambda event: acid.scheduleWith(event, lambda _: IO.__pure__(())), events[:-1])  #98 (line in Coconut source)
        .__bind__(lambda _: update(acid, events[-1]))  #99 (line in Coconut source)
        .__fmap__)(const(()))  #100 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(groupUpdates)  #92 (line in Coconut source)


_coconut_typevar_S_5 = _coconut.typing.TypeVar("_coconut_typevar_S_5", infer_variance=True)  #104 (line in Coconut source)
_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #104 (line in Coconut source)

@_coconut_tco  #108 (line in Coconut source)
def query(acid: AcidState[_coconut_typevar_S_5], event: Query[_coconut_typevar_S_5, _coconut_typevar_A_3]) -> IO[_coconut_typevar_A_3]:  #104 (line in Coconut source)
    """
    query :: QueryEvent event => AcidState (EventState event) -> event -> IO (EventResult event)
    -- never waits for an update
    """  #108 (line in Coconut source)
    return _coconut_tail_call_of(acid.queryWith)(event)  #109 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(query)  #104 (line in Coconut source)


_coconut_typevar_S_6 = _coconut.typing.TypeVar("_coconut_typevar_S_6", infer_variance=True)  #112 (line in Coconut source)

@_coconut_tco  #115 (line in Coconut source)
def query_(acid: AcidState[_coconut_typevar_S_6], event: Query[_coconut_typevar_S_6, T.Any]) -> T.Any:  #112 (line in Coconut source)
    """
    query' :: (QueryEvent event, MonadIO m) => AcidState (EventState event) -> event -> m (EventResult event)
    """  #115 (line in Coconut source)
    return _coconut_tail_call_of(liftIO)(query(acid, event))  #116 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(query_)  #112 (line in Coconut source)


@_coconut_tco  #119 (line in Coconut source)
def queryCold(acid: AcidState[T.Any], tagged: Tagged) -> IO[bytes]:  #119 (line in Coconut source)
    """
    queryCold :: AcidState st -> Tagged ByteString -> IO ByteString
    """  #122 (line in Coconut source)
    return _coconut_tail_call_of(acid.queryCold)(tagged)  #123 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(queryCold)  #119 (line in Coconut source)


def createCheckpoint(acid: AcidState[T.Any]) -> IO[Unit]:  #126 (line in Coconut source)
    """
    createCheckpoint :: AcidState st -> IO ()
    -- writes the state itself, so that the events until now don't have to be
    --  done again when it's opened
    """  #131 (line in Coconut source)
    return acid.checkpoint  #132 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(createCheckpoint)  #126 (line in Coconut source)


def createArchive(acid: AcidState[T.Any]) -> IO[Unit]:  #135 (line in Coconut source)
    """
    createArchive :: AcidState st -> IO ()
    -- moves everything that isn't needed since the last checkpoint to a
    --  directory called Archive, which can be removed, or kept as a backup
    """  #140 (line in Coconut source)
    return acid.archive  #141 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(createArchive)  #135 (line in Coconut source)


def closeAcidState(acid: AcidState[T.Any]) -> IO[Unit]:  #144 (line in Coconut source)
    """
    closeAcidState :: AcidState st -> IO ()
    -- after this, nothing can be done to it. That it isn't called, because
    --  the program was killed, doesn't lose anything.
    """  #149 (line in Coconut source)
    return acid.close  #150 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(closeAcidState)  #144 (line in Coconut source)


__all__ = [  #153 (line in Coconut source)
    "Outcome",  #154 (line in Coconut source)
    "AcidState",  #155 (line in Coconut source)
    "scheduleUpdate",  #156 (line in Coconut source)
    "scheduleColdUpdate",  #157 (line in Coconut source)
    "update",  #158 (line in Coconut source)
    "update_",  #159 (line in Coconut source)
    "groupUpdates",  #160 (line in Coconut source)
    "query",  #161 (line in Coconut source)
    "query_",  #162 (line in Coconut source)
    "queryCold",  #163 (line in Coconut source)
    "createCheckpoint",  #164 (line in Coconut source)
    "createArchive",  #165 (line in Coconut source)
    "closeAcidState"]  #166 (line in Coconut source)
