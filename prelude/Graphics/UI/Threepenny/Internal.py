#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x1a586006

# Compiled with Coconut version 3.4.0-post_dev141
# This file was compiled from ../../../../prelude-source/Graphics/UI/Threepenny/Internal.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Graphics.UI.Threepenny.Internal (the threepenny-gui package): the UI monad, and
elements of a page in a browser.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev141', '39', True)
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



if TYPE_CHECKING:  #6 (line in Coconut source)
    import typing as T  #6 (line in Coconut source)
else:  #6 (line in Coconut source)
    try:  #6 (line in Coconut source)
        T = _coconut.typing  #6 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #6 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #6 (line in Coconut source)

import prelude.Foreign.JavaScript as _JS  #8 (line in Coconut source)
import prelude.Foreign.RemotePtr as _Foreign  #9 (line in Coconut source)
from prelude.base.classes import ByType  #10 (line in Coconut source)
from prelude.base.instances import defines  #11 (line in Coconut source)
from prelude.base.instances import method  #11 (line in Coconut source)
from prelude.base.do_notation import do  #12 (line in Coconut source)
from prelude.base.io import IO  #13 (line in Coconut source)
from prelude.base.io import unIO  #13 (line in Coconut source)
from prelude.base.types import Just  #14 (line in Coconut source)
from prelude.base.types import Maybe  #14 (line in Coconut source)
from prelude.base.types import Unit  #14 (line in Coconut source)
from prelude.base.types import nothing  #14 (line in Coconut source)
from prelude.Control.Monad.Fix import mfix  #15 (line in Coconut source)
from prelude.Control.Monad.Newtype import MonadNewtype  #16 (line in Coconut source)
from prelude.Control.Monad.Reader import ReaderT  #17 (line in Coconut source)
from prelude.Control.Monad.Reader import runReaderT  #17 (line in Coconut source)
from prelude.Data.Aeson import fromJSON  #18 (line in Coconut source)
from prelude.Data.Aeson import Success  #18 (line in Coconut source)
from prelude.Data.Aeson import toJSON  #18 (line in Coconut source)
from prelude.Data.IORef import IORef  #19 (line in Coconut source)
from prelude.Data.IORef import modifyIORef  #19 (line in Coconut source)
from prelude.Data.IORef import newIORef  #19 (line in Coconut source)
from prelude.Data.IORef import readIORef  #19 (line in Coconut source)
from prelude.Foreign.JavaScript import CallBufferMode  #20 (line in Coconut source)
from prelude.Foreign.JavaScript import Config  #20 (line in Coconut source)
from prelude.Foreign.JavaScript import ffi  #20 (line in Coconut source)
from prelude.Foreign.JavaScript import JSFunction  #20 (line in Coconut source)
from prelude.Foreign.JavaScript import JSObject  #20 (line in Coconut source)
from prelude.Foreign.RemotePtr import RemotePtr  #21 (line in Coconut source)
from prelude.Foreign.RemotePtr import Vendor  #21 (line in Coconut source)
from prelude.Network.Wai import Application  #22 (line in Coconut source)
from prelude.Reactive.Threepenny import Event  #23 (line in Coconut source)
from prelude.Reactive.Threepenny import newEvent  #23 (line in Coconut source)
from prelude.Reactive.Threepenny import newEventsNamed  #23 (line in Coconut source)
from prelude.typevars import TypeForm  #24 (line in Coconut source)


#: type EventData = Value
#: -- what a browser says about an event, whose shape depends on the event's name
if TYPE_CHECKING:  #29 (line in Coconut source)
    EventData = _coconut.TypeAliasType("EventData", 'T.Any')  # type: _coconut.typing.TypeAlias  #29 (line in Coconut source)
else:  #29 (line in Coconut source)
    EventData = _coconut_type_alias('EventData', 'T.Any', _coconut.globals())  #29 (line in Coconut source)



class Window(_coconut.NamedTuple("Window", [("jsWindow", '_JS.Window'), ("eDisconnect", 'Event[Unit]'), ("wEvents", 'Vendor[_coconut.typing.Callable[[str], Event[EventData]]]'), ("wChildren", 'Vendor[Unit]')])):  #32 (line in Coconut source)
    """
    data Window
    -- a browser's window that shows this program's page
    """  #41 (line in Coconut source)
    __slots__ = ()  #32 (line in Coconut source)
    _coconut_is_data = True  #32 (line in Coconut source)
    __match_args__ = ('jsWindow', 'eDisconnect', 'wEvents', 'wChildren')  #32 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #32 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #32 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #32 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #32 (line in Coconut source)
    def __eq__(self, other):  #32 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #32 (line in Coconut source)
    def __hash__(self):  #32 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #32 (line in Coconut source)
    if not TYPE_CHECKING:  #32 (line in Coconut source)
        jsWindow: _JS.Window  #32 (line in Coconut source)
        eDisconnect: Event[Unit]  #32 (line in Coconut source)
        wEvents: Vendor[_coconut.typing.Callable[[str], Event[EventData]]]  #32 (line in Coconut source)
        wChildren: Vendor[Unit]  #32 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #32 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #32 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #32 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #32 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (jsWindow, eDisconnect, wEvents, wChildren,) = _coconut.data_field_getters(4)  #32 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #32 (line in Coconut source)

    def __repr__(self) -> str:  #42 (line in Coconut source)
        return "<Window>"  #42 (line in Coconut source)


    # (what an action can use: the window, and what it wants to be done after it)

    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('jsWindow', 'eDisconnect', 'wEvents', 'wChildren'))  #42 (line in Coconut source)

class _Env(_coconut.NamedTuple("_Env", [("window", 'Window'), ("later", 'IORef[T.List[IO[T.Any]]]')])):  #46 (line in Coconut source)
    __slots__ = ()  #46 (line in Coconut source)
    _coconut_is_data = True  #46 (line in Coconut source)
    __match_args__ = ('window', 'later')  #46 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #46 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #46 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #46 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #46 (line in Coconut source)
    def __eq__(self, other):  #46 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #46 (line in Coconut source)
    def __hash__(self):  #46 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #46 (line in Coconut source)
    if not TYPE_CHECKING:  #46 (line in Coconut source)
        window: Window  #46 (line in Coconut source)
        later: IORef[T.List[IO[T.Any]]]  #46 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #46 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #46 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #46 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #46 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #46 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (window, later,) = _coconut.data_field_getters(2)  #46 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #46 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('window', 'later'))  #46 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #49 (line in Coconut source)
if TYPE_CHECKING:  #49 (line in Coconut source)
    class _coconut_data_fields_UI(_coconut.typing.Tuple['ReaderT[_Env, IO, _coconut_typevar_A_0]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #49 (line in Coconut source)
        __match_args__ = ('unUI',)  #49 (line in Coconut source)
        def __new__(cls, unUI: 'ReaderT[_Env, IO, _coconut_typevar_A_0]'):  #49 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #49 (line in Coconut source)
        @_coconut.property  #49 (line in Coconut source)
        def unUI(self) -> 'ReaderT[_Env, IO, _coconut_typevar_A_0]':  #49 (line in Coconut source)
            raise _coconut.NotImplementedError()  #49 (line in Coconut source)
else:  #49 (line in Coconut source)
    class _coconut_data_fields_UI(_coconut.NamedTuple("UI", [("unUI", 'ReaderT[_Env, IO, _coconut_typevar_A_0]')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #49 (line in Coconut source)
        __slots__ = ()  #49 (line in Coconut source)
class UI(_coconut_data_fields_UI[_coconut_typevar_A_0], MonadNewtype[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_A_0]):  #49 (line in Coconut source)
    """
    newtype UI a
    -- something to do with a window: IO, and what only makes sense in one
    """  #53 (line in Coconut source)

    __slots__ = ()  #49 (line in Coconut source)
    _coconut_is_data = True  #49 (line in Coconut source)
    __match_args__ = ('unUI',)  #49 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #49 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #49 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #49 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #49 (line in Coconut source)
    def __eq__(self, other):  #49 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #49 (line in Coconut source)
    def __hash__(self):  #49 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #49 (line in Coconut source)
    if not TYPE_CHECKING:  #49 (line in Coconut source)
        unUI: ReaderT[_Env, IO, _coconut_typevar_A_0]  #49 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #49 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #49 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #49 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #49 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #49 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (unUI,) = _coconut.data_field_getters(1)  #49 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #49 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #49 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #49 (line in Coconut source)
        __iter_getitem__ = None  #49 (line in Coconut source)

    @staticmethod  #55 (line in Coconut source)
    @_coconut_tco  #56 (line in Coconut source)
    def __mfix__(func: _coconut.typing.Callable[[_coconut.typing.Callable[[], T.Any]], T.Any]) -> UI[T.Any]:  #56 (line in Coconut source)
        return _coconut_tail_call_of(_with_env)(  #56 (line in Coconut source)
            lambda env: mfix(lambda again: _run(func(again), env)))  #57 (line in Coconut source)


    def __repr__(self) -> str:  #60 (line in Coconut source)
        return "<UI>"  #60 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('unUI',))  #60 (line in Coconut source)

_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #63 (line in Coconut source)

def _with_env(func: _coconut.typing.Callable[[_Env], IO[_coconut_typevar_A_1]]) -> UI[_coconut_typevar_A_1]:  #63 (line in Coconut source)
    return UI(ReaderT(func))  #63 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_with_env)  #63 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #66 (line in Coconut source)

@_coconut_tco  #66 (line in Coconut source)
def _run(m: UI[_coconut_typevar_A_2], env: _Env) -> IO[_coconut_typevar_A_2]:  #66 (line in Coconut source)
    return _coconut_tail_call_of(runReaderT)(UI.resolve(m).unUI, env)  #66 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_run)  #66 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #69 (line in Coconut source)

@_coconut_tco  #73 (line in Coconut source)
def liftUI(m: UI[_coconut_typevar_A_3]) -> T.Any:  #69 (line in Coconut source)
    """
    liftUI :: MonadUI m => UI a -> m a
    -- in UI, or in a type of yours that has a static __liftUI__ method
    """  #73 (line in Coconut source)
    return _coconut_tail_call_of(ByType)("MonadUI", _coconut_partial(_lift_ui, m))  #74 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(liftUI)  #69 (line in Coconut source)


@_coconut_tco  #77 (line in Coconut source)
def _lift_ui(m: UI[T.Any], example: T.Any) -> T.Any:  #77 (line in Coconut source)
    if (defines)(example, "__liftUI__"):  #78 (line in Coconut source)
        return _coconut_tail_call_of(method(example, "__liftUI__"))(m)  #78 (line in Coconut source)
    return m  #78 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_lift_ui)  #77 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #82 (line in Coconut source)

@do  #81 (line in Coconut source)
@_coconut_lazy_annotated  #82 (line in Coconut source)
async def runUI(window: Window, m: UI[_coconut_typevar_A_4]) -> IO[_coconut_typevar_A_4]:  #82 (line in Coconut source)
    """
    runUI :: Window -> UI a -> IO a
    """  #85 (line in Coconut source)
    later: IORef[T.List[IO[T.Any]]] = await newIORef([])  #86 (line in Coconut source)
    result = await _run(m, _Env(window, later))  #87 (line in Coconut source)
    for_later = await readIORef(later)  #88 (line in Coconut source)
    return IO(lambda: consume(map(unIO, for_later))).__fmap__(const(result))  #89 (line in Coconut source)


#: askWindow :: UI Window

askWindow: UI[Window] = _with_env(lambda env: IO.__pure__(env.window))  #93 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #93 (line in Coconut source)


@_coconut_tco  #96 (line in Coconut source)
def liftIOLater(action: IO[T.Any]) -> UI[Unit]:  #96 (line in Coconut source)
    """
    liftIOLater :: IO () -> UI ()
    -- do something once everything else that runUI is doing is done
    """  #100 (line in Coconut source)
    return _coconut_tail_call_of(_with_env)(lambda env: modifyIORef(env.later, (_coconut_complex_partial(_coconut.operator.add, {1: [action,]}, 2, ()))))  #101 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(liftIOLater)  #96 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #104 (line in Coconut source)

@_coconut_tco  #107 (line in Coconut source)
def liftJSWindow(func: _coconut.typing.Callable[[_JS.Window], IO[_coconut_typevar_A_5]]) -> UI[_coconut_typevar_A_5]:  #104 (line in Coconut source)
    """
    liftJSWindow :: (Foreign.JavaScript.Window -> IO a) -> UI a
    """  #107 (line in Coconut source)
    return _coconut_tail_call_of(_with_env)(lambda env: func(env.window.jsWindow))  #108 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(liftJSWindow)  #104 (line in Coconut source)


@_coconut_tco  #111 (line in Coconut source)
def startGUI(config: Config, initialize: _coconut.typing.Callable[[Window], UI[T.Any]]) -> IO[T.Any]:  #111 (line in Coconut source)
    """
    startGUI :: Config -> (Window -> UI ()) -> IO ()
    -- run a server for a user interface, which does initialize for each window
    --  that opens its page
    """  #116 (line in Coconut source)
    return _coconut_tail_call_of(_JS.serve)(config, _coconut_partial(_starting, initialize))  #117 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(startGUI)  #111 (line in Coconut source)


@_coconut_tco  #120 (line in Coconut source)
def guiApplication(config: Config, initialize: _coconut.typing.Callable[[Window], UI[T.Any]]) -> IO[Application]:  #120 (line in Coconut source)
    """
    What startGUI serves, as an Application of Network.Wai, to put it into a
    server of your own.
    """  #124 (line in Coconut source)
    return _coconut_tail_call_of(_JS.application)(config, _coconut_partial(_starting, initialize))  #125 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(guiApplication)  #120 (line in Coconut source)


@do  #128 (line in Coconut source)
@_coconut_lazy_annotated  #129 (line in Coconut source)
async def _starting(initialize: _coconut.typing.Callable[[Window], UI[T.Any]], js_window: _JS.Window) -> IO[T.Any]:  #129 (line in Coconut source)
    disconnected, disconnecting = await newEvent  #130 (line in Coconut source)
    await _JS.onDisconnect(js_window, disconnecting(()))  #131 (line in Coconut source)
    events = await _Foreign.newVendor  #132 (line in Coconut source)
    children = await _Foreign.newVendor  #133 (line in Coconut source)
    window = Window(js_window, disconnected, events, children)  #134 (line in Coconut source)
    return runUI(window, initialize(window))  #135 (line in Coconut source)



def disconnect(window: Window) -> Event[Unit]:  #138 (line in Coconut source)
    """
    disconnect :: Window -> Event ()
    -- happens when the window is closed
    """  #142 (line in Coconut source)
    return window.eDisconnect  #143 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(disconnect)  #138 (line in Coconut source)


@_coconut_tco  #146 (line in Coconut source)
def loadFile(mime: str, path: str) -> UI[str]:  #146 (line in Coconut source)
    """
    loadFile :: String -> FilePath -> UI String
    -- serve a file, given its MIME type, and return the URI that it's at
    """  #150 (line in Coconut source)
    return _coconut_tail_call_of(liftJSWindow)(lambda w: _JS.loadFile(_JS.getServer(w), mime, path))  #151 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(loadFile)  #146 (line in Coconut source)


@_coconut_tco  #154 (line in Coconut source)
def loadDirectory(path: str) -> UI[str]:  #154 (line in Coconut source)
    """
    loadDirectory :: FilePath -> UI String
    """  #157 (line in Coconut source)
    return _coconut_tail_call_of(liftJSWindow)(lambda w: _JS.loadDirectory(_JS.getServer(w), path))  #158 (line in Coconut source)


# Elements:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(loadDirectory)  #154 (line in Coconut source)


class Element(_coconut.NamedTuple("Element", [("toJSObject", 'JSObject'), ("elEvents", '_coconut.typing.Callable[[str], Event[EventData]]'), ("elChildren", 'RemotePtr[Unit]'), ("elWindow", 'Window')])):  #164 (line in Coconut source)
    """
    data Element
    -- an element of a page. It's a Widget, and can be an argument of ffi
    """  #173 (line in Coconut source)

    __slots__ = ()  #164 (line in Coconut source)
    _coconut_is_data = True  #164 (line in Coconut source)
    __match_args__ = ('toJSObject', 'elEvents', 'elChildren', 'elWindow')  #164 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #164 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #164 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #164 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #164 (line in Coconut source)
    if not TYPE_CHECKING:  #164 (line in Coconut source)
        toJSObject: JSObject  #164 (line in Coconut source)
        elEvents: _coconut.typing.Callable[[str], Event[EventData]]  #164 (line in Coconut source)
        elChildren: RemotePtr[Unit]  #164 (line in Coconut source)
        elWindow: Window  #164 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #164 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #164 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #164 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #164 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (toJSObject, elEvents, elChildren, elWindow,) = _coconut.data_field_getters(4)  #164 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #164 (line in Coconut source)

    @_coconut_tco  #175 (line in Coconut source)
    def __toJS__(self) -> str:  #175 (line in Coconut source)
        return _coconut_tail_call_of(_JS.render)(self.toJSObject)  #175 (line in Coconut source)


    def __element__(self) -> Element:  #177 (line in Coconut source)
        return self  #177 (line in Coconut source)


    def __eq__(self, other: T.Any) -> bool:  #179 (line in Coconut source)
        return (_coconut.isinstance)(other, Element) and self.toJSObject is other.toJSObject  #180 (line in Coconut source)


    def __hash__(self) -> int:  #182 (line in Coconut source)
        return hash(self.toJSObject)  #182 (line in Coconut source)


    def __repr__(self) -> str:  #184 (line in Coconut source)
        return f"<Element {self.toJSObject.coupon}>"  #184 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('toJSObject', 'elEvents', 'elChildren', 'elWindow'))  #184 (line in Coconut source)

@_coconut_tco  #187 (line in Coconut source)
def getWindow(el: Element) -> IO[Window]:  #187 (line in Coconut source)
    """
    getWindow :: Element -> IO Window
    """  #190 (line in Coconut source)
    return _coconut_tail_call_of(IO.__pure__)(el.elWindow)  #191 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getWindow)  #187 (line in Coconut source)


_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #194 (line in Coconut source)

def _known_or(  #194 (line in Coconut source)
    vendor: Vendor[_coconut_typevar_A_6],  #195 (line in Coconut source)
    el: JSObject,  #196 (line in Coconut source)
    make: _coconut.typing.Callable[[], _coconut_typevar_A_6]  #197 (line in Coconut source)
    ) -> RemotePtr[_coconut_typevar_A_6]:  #198 (line in Coconut source)
    """What a vendor has for an element, which is made if there's nothing yet, and lasts as long as the element."""  #199 (line in Coconut source)
    known = vendor.coupons.get(el.coupon)  #200 (line in Coconut source)
    if known is not None:  #201 (line in Coconut source)
        return known  #202 (line in Coconut source)
    made = RemotePtr(el.coupon, make(), vendor)  #203 (line in Coconut source)
    unIO(_Foreign.addReachable(el, made))  #204 (line in Coconut source)
    return made  #205 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_known_or)  #194 (line in Coconut source)


def _element(el: JSObject, window: Window) -> Element:  #208 (line in Coconut source)
    return Element(  #208 (line in Coconut source)
        el,  #209 (line in Coconut source)
        _known_or(window.wEvents, el, lambda: _new_events(el, window.jsWindow)).value,  #210 (line in Coconut source)
        _known_or(window.wChildren, el, const(())),  #211 (line in Coconut source)
        window)  #212 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_element)  #208 (line in Coconut source)


@_coconut_tco  #216 (line in Coconut source)
def _new_events(el: JSObject, window: _JS.Window) -> _coconut.typing.Callable[[str], Event[EventData]]:  #216 (line in Coconut source)
    """The events of an element, which it only listens to once something wants them."""  #217 (line in Coconut source)
    # (the element keeps these, so they can't keep it, or it would never be let go of)
    coupon = el.coupon  #219 (line in Coconut source)

    @do  #221 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"T": lambda: not TYPE_CHECKING and T, "IO": lambda: not TYPE_CHECKING and IO})  #222 (line in Coconut source)
    async def listen(named: T.Any) -> IO[T.Any]:  #222 (line in Coconut source)
        name, _, handler = named  #223 (line in Coconut source)
        found = await _Foreign.lookup(coupon, window.wJSObjects)  #224 (line in Coconut source)
        el_here = _present(found)  #225 (line in Coconut source)
        exported = await _JS.exportHandler(window, handler, T.Any)  #226 (line in Coconut source)
        await _Foreign.addReachable(el_here, exported)  #227 (line in Coconut source)
        return _JS.runFunction(  #228 (line in Coconut source)
            window, ffi("Haskell.on(%1,%2,%3)", el_here, name, exported))  #229 (line in Coconut source)


    return _coconut_tail_call_of(unIO)(newEventsNamed(listen))  #232 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_new_events)  #216 (line in Coconut source)


if TYPE_CHECKING:  #235 (line in Coconut source)
    def _present(found: Maybe[T.Any]) -> T.Any:  #235 (line in Coconut source)

        _coconut_case_fields_0 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #237 (line in Coconut source)
        if _coconut.isinstance(found, Just):  #237 (line in Coconut source)
            x = _coconut.data_fields_tuple(_coconut.fields_of(Just)(found))[0]  #237 (line in Coconut source)
            return x  #237 (line in Coconut source)
        raise LookupError(  #239 (line in Coconut source)
            "Graphics.UI.Threepenny: an event of an element that was deleted")  #240 (line in Coconut source)


else:  #235 (line in Coconut source)
    @_coconut_match_params('1 found', {"found": 'Maybe[T.Any]', "return": 'T.Any'})  #235 (line in Coconut source)
    def _present(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #235 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #235 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #235 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #235 (line in Coconut source)
        if not _coconut_match_check_0:  #237 (line in Coconut source)
            if _coconut_match_args_len == 1:  #237 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #237 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #237 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_fields(_coconut_match_temp_0, Just, 'Just', 1)  # type: _coconut_matched_fields  #237 (line in Coconut source)
                    if _coconut_match_temp_1 is not None:  #237 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_1[0]  #237 (line in Coconut source)
                        if not _coconut_match_kwargs:  #237 (line in Coconut source)
                            _coconut_match_check_0 = True  #237 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_1 is None:  #237 (line in Coconut source)
                        _coconut_match_check_0 = None  #237 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_0, Just, 'Just', 1, ())  #237 (line in Coconut source)
            if _coconut_match_check_0:  #237 (line in Coconut source)
                x = _coconut_match_set_name_x  #237 (line in Coconut source)

                return x  #237 (line in Coconut source)

        if not _coconut_match_check_0:  #238 (line in Coconut source)
            if _coconut_match_args_len == 1:  #238 (line in Coconut source)
                if not _coconut_match_kwargs:  #238 (line in Coconut source)
                    _coconut_match_check_0 = True  #238 (line in Coconut source)
            if _coconut_match_check_0:  #238 (line in Coconut source)

                raise LookupError(  #239 (line in Coconut source)
                    "Graphics.UI.Threepenny: an event of an element that was deleted")  #240 (line in Coconut source)



        if not _coconut_match_check_0:  #235 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _present', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #235 (line in Coconut source)




@_coconut_tco  #244 (line in Coconut source)
def fromJSObject(el: JSObject) -> UI[Element]:  #244 (line in Coconut source)
    """
    fromJSObject :: JSObject -> UI Element
    -- for something that's on the page already. It lasts as long as the window
    """  #248 (line in Coconut source)
    return _coconut_tail_call_of(_with_env)(lambda env: (  #249 (line in Coconut source)
        _Foreign.addReachable(_JS.root(env.window.jsWindow), el)  #250 (line in Coconut source)
        .__fmap__(lambda _: _element(el, env.window))))  #251 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromJSObject)  #244 (line in Coconut source)


@_coconut_tco  #255 (line in Coconut source)
def domEvent(name: str, el: Element) -> Event[EventData]:  #255 (line in Coconut source)
    """
    domEvent :: String -> Element -> Event EventData
    -- an event by the name that browsers have for it, such as "click"
    """  #259 (line in Coconut source)
    return _coconut_tail_call_of(el.elEvents)(name)  #260 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(domEvent)  #255 (line in Coconut source)


_coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #263 (line in Coconut source)

def unsafeFromJSON(tp: TypeForm[_coconut_typevar_A_7], x: EventData) -> _coconut_typevar_A_7:  #263 (line in Coconut source)
    """
    unsafeFromJSON :: FromJSON a => EventData -> a
    -- x as a value of type tp, which it has to be
    """  #267 (line in Coconut source)
    found = fromJSON(tp, toJSON(x))  #268 (line in Coconut source)
    if (isinstance)(found, Success):  #269 (line in Coconut source)
        return T.cast(T.Any, found).x  #270 (line in Coconut source)
    raise ValueError(f"Graphics.UI.Threepenny.unsafeFromJSON: {found}")  #271 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unsafeFromJSON)  #263 (line in Coconut source)


@_coconut_tco  #274 (line in Coconut source)
def mkElement(tag: str) -> UI[Element]:  #274 (line in Coconut source)
    """
    mkElement :: String -> UI Element
    -- a new element with some tag, which isn't on the page yet
    """  #278 (line in Coconut source)
    return _coconut_tail_call_of(mkElementNamespace)(nothing, tag)  #279 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mkElement)  #274 (line in Coconut source)


@_coconut_tco  #282 (line in Coconut source)
def mkElementNamespace(namespace: Maybe[str], tag: str) -> UI[Element]:  #282 (line in Coconut source)
    """
    mkElementNamespace :: Maybe String -> String -> UI Element
    """  #285 (line in Coconut source)
    return _coconut_tail_call_of(_with_env)(lambda env: (  #286 (line in Coconut source)
        _JS.unsafeCreateJSObject(env.window.jsWindow, _creating(namespace, tag))  #287 (line in Coconut source)
        .__fmap__(_coconut_complex_partial(_element, {1: env.window}, 2, ()))))  #288 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mkElementNamespace)  #282 (line in Coconut source)


if TYPE_CHECKING:  #292 (line in Coconut source)
    @_coconut_tco  #292 (line in Coconut source)
    def _creating(namespace: Maybe[str], tag: str) -> JSFunction:  #292 (line in Coconut source)

        _coconut_case_fields_1 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #294 (line in Coconut source)
        if _coconut.isinstance(namespace, Just):  #294 (line in Coconut source)
            ns = _coconut.data_fields_tuple(_coconut.fields_of(Just)(namespace))[0]  #294 (line in Coconut source)
            return ffi("document.createElementNS(%1,%2)", ns, tag)  #294 (line in Coconut source)
        return ffi("document.createElement(%1)", tag)  #295 (line in Coconut source)


else:  #292 (line in Coconut source)
    @_coconut_tco  #292 (line in Coconut source)
    @_coconut_match_params('1 namespace, tag', {"namespace": 'Maybe[str]', "tag": 'str', "return": 'JSFunction'})  #292 (line in Coconut source)
    def _creating(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #292 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #292 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #292 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #292 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #292 (line in Coconut source)
        if not _coconut_match_check_1:  #294 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #294 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("tag" in _coconut_match_kwargs)):  #294 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0]  #294 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("tag")  #294 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_2, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #294 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_fields(_coconut_match_temp_2, Just, 'Just', 1)  # type: _coconut_matched_fields  #294 (line in Coconut source)
                    _coconut_match_set_name_tag = _coconut_match_temp_3  #294 (line in Coconut source)
                    if _coconut_match_temp_4 is not None:  #294 (line in Coconut source)
                        _coconut_match_set_name_ns = _coconut_match_temp_4[0]  #294 (line in Coconut source)
                        if not _coconut_match_kwargs:  #294 (line in Coconut source)
                            _coconut_match_check_1 = True  #294 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_4 is None:  #294 (line in Coconut source)
                        _coconut_match_check_1 = None  #294 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_2, Just, 'Just', 1, ())  #294 (line in Coconut source)
            if _coconut_match_check_1:  #294 (line in Coconut source)
                ns = _coconut_match_set_name_ns  #294 (line in Coconut source)
                tag = _coconut_match_set_name_tag  #294 (line in Coconut source)

                return _coconut_tail_call_of(ffi)("document.createElementNS(%1,%2)", ns, tag)  #294 (line in Coconut source)

        if not _coconut_match_check_1:  #295 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #295 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("tag" in _coconut_match_kwargs)):  #295 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("tag")  #295 (line in Coconut source)
                _coconut_match_set_name_tag = _coconut_match_temp_5  #295 (line in Coconut source)
                if not _coconut_match_kwargs:  #295 (line in Coconut source)
                    _coconut_match_check_1 = True  #295 (line in Coconut source)
            if _coconut_match_check_1:  #295 (line in Coconut source)
                tag = _coconut_match_set_name_tag  #295 (line in Coconut source)

                return _coconut_tail_call_of(ffi)("document.createElement(%1)", tag)  #295 (line in Coconut source)



        if not _coconut_match_check_1:  #292 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _creating', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_1 is None and _coconut_match_left_out_1)  #292 (line in Coconut source)




@_coconut_tco  #298 (line in Coconut source)
def delete(el: Element) -> UI[Unit]:  #298 (line in Coconut source)
    """
    delete :: Element -> UI ()
    -- take an element off the page. It can't be used after this
    """  #302 (line in Coconut source)
    return _coconut_tail_call_of(runFunction(ffi("$(%1).detach()", el)).__bind__)(  #303 (line in Coconut source)
        lambda _: _io(_Foreign.destroy(el.toJSObject)))  #304 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(delete)  #298 (line in Coconut source)


_coconut_typevar_A_8 = _coconut.typing.TypeVar("_coconut_typevar_A_8", infer_variance=True)  #308 (line in Coconut source)

@_coconut_tco  #308 (line in Coconut source)
def _io(io: IO[_coconut_typevar_A_8]) -> UI[_coconut_typevar_A_8]:  #308 (line in Coconut source)
    return _coconut_tail_call_of(_with_env)(const(io))  #308 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_io)  #308 (line in Coconut source)


@_coconut_tco  #311 (line in Coconut source)
def clearChildren(el: Element) -> UI[Unit]:  #311 (line in Coconut source)
    """
    clearChildren :: Element -> UI ()
    -- take everything out of an element
    """  #315 (line in Coconut source)
    return _coconut_tail_call_of(runFunction(ffi("$(%1).contents().detach()", el)).__bind__)(  #316 (line in Coconut source)
        lambda _: _io(_Foreign.clearReachable(el.elChildren)))  #317 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(clearChildren)  #311 (line in Coconut source)


@_coconut_tco  #321 (line in Coconut source)
def appendChild(parent: Element, child: Element) -> UI[Unit]:  #321 (line in Coconut source)
    """
    appendChild :: Element -> Element -> UI ()
    """  #324 (line in Coconut source)
    return _coconut_tail_call_of(_io(_Foreign.addReachable(parent.elChildren, child.toJSObject)).__bind__)(  #325 (line in Coconut source)
        lambda _: runFunction(ffi("$(%1).append($(%2))", parent, child)))  #326 (line in Coconut source)


# JavaScript:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(appendChild)  #321 (line in Coconut source)


@_coconut_tco  #333 (line in Coconut source)
def runFunction(func: JSFunction) -> UI[Unit]:  #333 (line in Coconut source)
    """
    runFunction :: JSFunction () -> UI ()
    -- without waiting for it
    """  #337 (line in Coconut source)
    return _coconut_tail_call_of(liftJSWindow)(_coconut_complex_partial(_JS.runFunction, {1: func}, 2, ()))  #338 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runFunction)  #333 (line in Coconut source)


_coconut_typevar_A_9 = _coconut.typing.TypeVar("_coconut_typevar_A_9", infer_variance=True)  #341 (line in Coconut source)

@_coconut_tco  #345 (line in Coconut source)
def callFunction(tp: TypeForm[_coconut_typevar_A_9], func: JSFunction) -> UI[_coconut_typevar_A_9]:  #341 (line in Coconut source)
    """
    callFunction :: JSFunction a -> UI a
    -- wait for the result, which is of type tp
    """  #345 (line in Coconut source)
    return _coconut_tail_call_of(liftJSWindow)(_coconut_complex_partial(_JS.callFunction, {1: tp, 2: func}, 3, ()))  #346 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(callFunction)  #341 (line in Coconut source)


@_coconut_tco  #349 (line in Coconut source)
def setCallBufferMode(mode: CallBufferMode) -> UI[Unit]:  #349 (line in Coconut source)
    """
    setCallBufferMode :: CallBufferMode -> UI ()
    """  #352 (line in Coconut source)
    return _coconut_tail_call_of(liftJSWindow)(_coconut_complex_partial(_JS.setCallBufferMode, {1: mode}, 2, ()))  #353 (line in Coconut source)


#: flushCallBuffer :: UI ()
#: -- send what runFunction was given to the browser now
if not TYPE_CHECKING: _coconut_lazy_annotate_def(setCallBufferMode)  #349 (line in Coconut source)


flushCallBuffer: UI[Unit] = liftJSWindow(_JS.flushCallBuffer)  #358 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #358 (line in Coconut source)


@_coconut_tco  #361 (line in Coconut source)
def ffiExport(func: T.Any, *types: T.Any) -> UI[JSObject]:  #361 (line in Coconut source)
    """
    ffiExport :: IsHandler a => a -> UI JSObject
    -- a JavaScript function that runs func here, whose arguments are of the
    --  types that are given (it can also just be an action, if there aren't
    --  any). It lasts as long as the window
    """  #367 (line in Coconut source)
    return _coconut_tail_call_of(liftJSWindow)(lambda w: _JS.exportHandler(w, func, *types).__bind__(lambda exported: (  #368 (line in Coconut source)
        _Foreign.addReachable(_JS.root(w), exported).__fmap__(const(exported)))))  #369 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(ffiExport)  #361 (line in Coconut source)


@_coconut_tco  #373 (line in Coconut source)
def debug(msg: str) -> UI[Unit]:  #373 (line in Coconut source)
    """
    debug :: String -> UI ()
    -- put a message into the browser's console, if Haskell.log.enable(true) was called there
    """  #377 (line in Coconut source)
    return _coconut_tail_call_of(liftJSWindow)(_coconut_complex_partial(_JS.debug, {1: msg}, 2, ()))  #378 (line in Coconut source)


#: timestamp :: UI ()
if not TYPE_CHECKING: _coconut_lazy_annotate_def(debug)  #373 (line in Coconut source)


timestamp: UI[Unit] = liftJSWindow(_JS.timestamp)  #382 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #382 (line in Coconut source)


__all__ = [  #385 (line in Coconut source)
    "EventData",  #386 (line in Coconut source)
    "Window",  #387 (line in Coconut source)
    "UI",  #388 (line in Coconut source)
    "liftUI",  #389 (line in Coconut source)
    "runUI",  #390 (line in Coconut source)
    "askWindow",  #391 (line in Coconut source)
    "liftIOLater",  #392 (line in Coconut source)
    "liftJSWindow",  #393 (line in Coconut source)
    "startGUI",  #394 (line in Coconut source)
    "guiApplication",  #395 (line in Coconut source)
    "disconnect",  #396 (line in Coconut source)
    "loadFile",  #397 (line in Coconut source)
    "loadDirectory",  #398 (line in Coconut source)
    "Element",  #399 (line in Coconut source)
    "getWindow",  #400 (line in Coconut source)
    "fromJSObject",  #401 (line in Coconut source)
    "domEvent",  #402 (line in Coconut source)
    "unsafeFromJSON",  #403 (line in Coconut source)
    "mkElement",  #404 (line in Coconut source)
    "mkElementNamespace",  #405 (line in Coconut source)
    "delete",  #406 (line in Coconut source)
    "clearChildren",  #407 (line in Coconut source)
    "appendChild",  #408 (line in Coconut source)
    "runFunction",  #409 (line in Coconut source)
    "callFunction",  #410 (line in Coconut source)
    "setCallBufferMode",  #411 (line in Coconut source)
    "flushCallBuffer",  #412 (line in Coconut source)
    "ffiExport",  #413 (line in Coconut source)
    "debug",  #414 (line in Coconut source)
    "timestamp"]  #415 (line in Coconut source)
