#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x15783012

# Compiled with Coconut version 3.4.0-post_dev36
# This file was compiled from ../../prelude-source/Brick/Main.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Brick.Main: running an application.

    app = App(
        appDraw=state => [str_(f"{state} (+, -, or q)")],
        appHandleEvent=handle,
    )
    final = await defaultMain(app, 0)

An application is what to draw for each state, and what to do for each event,
which can change the state.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev36', '39', True)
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



if TYPE_CHECKING:  #14 (line in Coconut source)
    import typing as T  #14 (line in Coconut source)
else:  #14 (line in Coconut source)
    try:  #14 (line in Coconut source)
        T = _coconut.typing  #14 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #14 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #14 (line in Coconut source)

from prelude.base.classes import liftIO  #16 (line in Coconut source)
from prelude.base.classes import pure  #16 (line in Coconut source)
from prelude.base.do_notation import do  #17 (line in Coconut source)
from prelude.base.io import IO  #18 (line in Coconut source)
from prelude.base.types import Either  #19 (line in Coconut source)
from prelude.base.types import Just  #19 (line in Coconut source)
from prelude.base.types import Left  #19 (line in Coconut source)
from prelude.base.types import Maybe  #19 (line in Coconut source)
from prelude.base.types import Nothing  #19 (line in Coconut source)
from prelude.base.types import Right  #19 (line in Coconut source)
from prelude.base.types import Unit  #19 (line in Coconut source)
from prelude.base.types import nothing  #19 (line in Coconut source)
from prelude.Brick.AttrMap import AttrMap  #20 (line in Coconut source)
from prelude.Brick.AttrMap import attrMap  #20 (line in Coconut source)
from prelude.Brick.BChan import BChan  #21 (line in Coconut source)
from prelude.Brick.BChan import newBChan  #21 (line in Coconut source)
from prelude.Brick.BChan import readBChan  #21 (line in Coconut source)
from prelude.Brick.BChan import readBChan2  #21 (line in Coconut source)
from prelude.Brick.BChan import writeBChan  #21 (line in Coconut source)
from prelude.Brick.Types.Common import Location  #22 (line in Coconut source)
from prelude.Brick.Types.EventM import EventM  #23 (line in Coconut source)
from prelude.Brick.Types.EventM import asksEvent  #23 (line in Coconut source)
from prelude.Brick.Types.EventM import getVtyContext  #23 (line in Coconut source)
from prelude.Brick.Types.EventM import modifyEventState  #23 (line in Coconut source)
from prelude.Brick.Types.EventM import put  #23 (line in Coconut source)
from prelude.Brick.Types.EventM import runEventM  #23 (line in Coconut source)
from prelude.Brick.Types.Internal import AppEvent  #24 (line in Coconut source)
from prelude.Brick.Types.Internal import BrickEvent  #24 (line in Coconut source)
from prelude.Brick.Types.Internal import Continue  #24 (line in Coconut source)
from prelude.Brick.Types.Internal import ContinueWithoutRedraw  #24 (line in Coconut source)
from prelude.Brick.Types.Internal import CursorLocation  #24 (line in Coconut source)
from prelude.Brick.Types.Internal import Direction  #24 (line in Coconut source)
from prelude.Brick.Types.Internal import EventRO  #24 (line in Coconut source)
from prelude.Brick.Types.Internal import EventState  #24 (line in Coconut source)
from prelude.Brick.Types.Internal import Extent  #24 (line in Coconut source)
from prelude.Brick.Types.Internal import Halt  #24 (line in Coconut source)
from prelude.Brick.Types.Internal import HScrollBy  #24 (line in Coconut source)
from prelude.Brick.Types.Internal import HScrollPage  #24 (line in Coconut source)
from prelude.Brick.Types.Internal import HScrollToBeginning  #24 (line in Coconut source)
from prelude.Brick.Types.Internal import HScrollToEnd  #24 (line in Coconut source)
from prelude.Brick.Types.Internal import InvalidateEntire  #24 (line in Coconut source)
from prelude.Brick.Types.Internal import InvalidateSingle  #24 (line in Coconut source)
from prelude.Brick.Types.Internal import LayerExtents  #24 (line in Coconut source)
from prelude.Brick.Types.Internal import MouseDown  #24 (line in Coconut source)
from prelude.Brick.Types.Internal import MouseUp  #24 (line in Coconut source)
from prelude.Brick.Types.Internal import RenderState  #24 (line in Coconut source)
from prelude.Brick.Types.Internal import ScrollRequest  #24 (line in Coconut source)
from prelude.Brick.Types.Internal import SetLeft  #24 (line in Coconut source)
from prelude.Brick.Types.Internal import SetTop  #24 (line in Coconut source)
from prelude.Brick.Types.Internal import Viewport  #24 (line in Coconut source)
from prelude.Brick.Types.Internal import VScrollBy  #24 (line in Coconut source)
from prelude.Brick.Types.Internal import VScrollPage  #24 (line in Coconut source)
from prelude.Brick.Types.Internal import VScrollToBeginning  #24 (line in Coconut source)
from prelude.Brick.Types.Internal import VScrollToEnd  #24 (line in Coconut source)
from prelude.Brick.Types.Internal import VtyContext  #24 (line in Coconut source)
from prelude.Brick.Types.Internal import VtyEvent  #24 (line in Coconut source)
from prelude.Brick.Types.Internal import Widget  #24 (line in Coconut source)
from prelude.Brick.Widgets.Internal import renderFinal  # NOQA (re-exported)  #39 (line in Coconut source)
from prelude.Brick.Widgets.Internal import renderWidget  # NOQA (re-exported)  #39 (line in Coconut source)
from prelude.Control.Concurrent import forkIO  #40 (line in Coconut source)
from prelude.Control.Concurrent import killThread  #40 (line in Coconut source)
from prelude.Control.Exception import onException  #41 (line in Coconut source)
from prelude.Control.Monad import forever  #42 (line in Coconut source)
from prelude.Data.IORef import newIORef  #43 (line in Coconut source)
from prelude.Data.IORef import readIORef  #43 (line in Coconut source)
from prelude.Data.Maybe import fromMaybe  #44 (line in Coconut source)
from prelude.Graphics.Vty import Vty  #45 (line in Coconut source)
from prelude.Graphics.Vty.Attributes import defAttr  #46 (line in Coconut source)
from prelude.Graphics.Vty.Config import defaultConfig  #47 (line in Coconut source)
from prelude.Graphics.Vty.CrossPlatform import mkVty  #48 (line in Coconut source)
from prelude.Graphics.Vty.Input.Events import EvMouseDown  #49 (line in Coconut source)
from prelude.Graphics.Vty.Input.Events import EvMouseUp  #49 (line in Coconut source)
from prelude.Graphics.Vty.Input.Events import EvResize  #49 (line in Coconut source)
from prelude.Graphics.Vty.Input.Events import Event  #49 (line in Coconut source)
from prelude.Graphics.Vty.Output import Mode  #50 (line in Coconut source)
from prelude.Graphics.Vty.Output import Mouse  #50 (line in Coconut source)
from prelude.Graphics.Vty.Picture import AbsoluteCursor  #51 (line in Coconut source)
from prelude.Graphics.Vty.Picture import NoCursor  #51 (line in Coconut source)
from prelude.Graphics.Vty.Picture import PositionOnly  #51 (line in Coconut source)

if TYPE_CHECKING:  #53 (line in Coconut source)
    _Layers = _coconut.TypeAliasType("_Layers", 'T.Tuple[LayerExtents[T.Any], ...]')  # type: _coconut.typing.TypeAlias  #53 (line in Coconut source)
else:  #53 (line in Coconut source)
    _Layers = _coconut_type_alias('_Layers', 'T.Tuple[LayerExtents[T.Any], ...]', _coconut.globals())  #53 (line in Coconut source)



# What an application can choose:


def neverShowCursor(state: T.Any, cursors: _coconut.typing.Sequence[CursorLocation[T.Any]]) -> Maybe[CursorLocation[T.Any]]:  #59 (line in Coconut source)
    """neverShowCursor :: s -> [CursorLocation n] -> Maybe (CursorLocation n)"""  #60 (line in Coconut source)
    return nothing  #61 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(neverShowCursor)  #59 (line in Coconut source)


_coconut_typevar_N_0 = _coconut.typing.TypeVar("_coconut_typevar_N_0", infer_variance=True)  #64 (line in Coconut source)

@_coconut_tco  #64 (line in Coconut source)
def showFirstCursor(state: T.Any, cursors: _coconut.typing.Sequence[CursorLocation[_coconut_typevar_N_0]]) -> Maybe[CursorLocation[_coconut_typevar_N_0]]:  #64 (line in Coconut source)
    """showFirstCursor :: s -> [CursorLocation n] -> Maybe (CursorLocation n)"""  #65 (line in Coconut source)
    if cursors:  #66 (line in Coconut source)
        return _coconut_tail_call_of(Just)(cursors[0])  #66 (line in Coconut source)
    return nothing  #66 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(showFirstCursor)  #64 (line in Coconut source)


_coconut_typevar_N_1 = _coconut.typing.TypeVar("_coconut_typevar_N_1", infer_variance=True)  #69 (line in Coconut source)

def showCursorNamed(name: _coconut_typevar_N_1, cursors: _coconut.typing.Sequence[CursorLocation[_coconut_typevar_N_1]]) -> Maybe[CursorLocation[_coconut_typevar_N_1]]:  #69 (line in Coconut source)
    """showCursorNamed :: Eq n => n -> [CursorLocation n] -> Maybe (CursorLocation n)"""  #70 (line in Coconut source)
    return next((Just(cursor) for cursor in cursors if cursor.cursorLocationName == Just(name)), nothing)  #71 (line in Coconut source)


#: halt :: EventM n s () -- the application is finished, once this event has been handled
if not TYPE_CHECKING: _coconut_lazy_annotate_def(showCursorNamed)  #69 (line in Coconut source)


halt: EventM[T.Any, T.Any, Unit] = modifyEventState(lambda before: before._replace(nextAction=Halt()))  #75 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #75 (line in Coconut source)


#: continueWithoutRedraw :: EventM n s () -- when what's on the screen is still right
continueWithoutRedraw: EventM[T.Any, T.Any, Unit] = modifyEventState(  #79 (line in Coconut source)
    lambda before: before._replace(nextAction=ContinueWithoutRedraw()))  #80 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #79 (line in Coconut source)


@_coconut_tco  #84 (line in Coconut source)
def resizeOrQuit(event: BrickEvent[T.Any, T.Any]) -> EventM[T.Any, T.Any, Unit]:  #84 (line in Coconut source)
    """resizeOrQuit :: BrickEvent n e -> EventM n s () -- any event but a resize ends the application"""  #85 (line in Coconut source)
    if (isinstance)(event, VtyEvent) and (isinstance)(event.event, EvResize):  #86 (line in Coconut source)
        return _coconut_tail_call_of(pure)(())  #86 (line in Coconut source)
    return halt  #86 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(resizeOrQuit)  #84 (line in Coconut source)


_coconut_typevar_S_0 = _coconut.typing.TypeVar("_coconut_typevar_S_0", infer_variance=True)  #89 (line in Coconut source)
_coconut_typevar_E_0 = _coconut.typing.TypeVar("_coconut_typevar_E_0", infer_variance=True)  #89 (line in Coconut source)
_coconut_typevar_N_2 = _coconut.typing.TypeVar("_coconut_typevar_N_2", infer_variance=True)  #89 (line in Coconut source)
if TYPE_CHECKING:  #89 (line in Coconut source)
    class _coconut_data_fields_App(_coconut.typing.Tuple['_coconut.typing.Callable[[_coconut_typevar_S_0], _coconut.typing.Sequence[Widget[_coconut_typevar_N_2]]]', '_coconut.typing.Callable[[BrickEvent[_coconut_typevar_N_2, _coconut_typevar_E_0]], EventM[_coconut_typevar_N_2, _coconut_typevar_S_0, Unit]]', '_coconut.typing.Callable[[_coconut_typevar_S_0, T.List[CursorLocation[_coconut_typevar_N_2]]], Maybe[CursorLocation[_coconut_typevar_N_2]]]', 'EventM[_coconut_typevar_N_2, _coconut_typevar_S_0, Unit]', '_coconut.typing.Callable[[_coconut_typevar_S_0], AttrMap]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_S_0, _coconut_typevar_E_0, _coconut_typevar_N_2]):  #89 (line in Coconut source)
        __match_args__ = ('appDraw', 'appHandleEvent', 'appChooseCursor', 'appStartEvent', 'appAttrMap')  #89 (line in Coconut source)
        def __new__(cls,  #89 (line in Coconut source)
            appDraw: '_coconut.typing.Callable[[_coconut_typevar_S_0], _coconut.typing.Sequence[Widget[_coconut_typevar_N_2]]]',  #90 (line in Coconut source)
            appHandleEvent: '_coconut.typing.Callable[[BrickEvent[_coconut_typevar_N_2, _coconut_typevar_E_0]], EventM[_coconut_typevar_N_2, _coconut_typevar_S_0, Unit]]',  #91 (line in Coconut source)
            appChooseCursor: '_coconut.typing.Callable[[_coconut_typevar_S_0, T.List[CursorLocation[_coconut_typevar_N_2]]], Maybe[CursorLocation[_coconut_typevar_N_2]]]',  #92 (line in Coconut source)
            appStartEvent: 'EventM[_coconut_typevar_N_2, _coconut_typevar_S_0, Unit]',  #93 (line in Coconut source)
            appAttrMap: '_coconut.typing.Callable[[_coconut_typevar_S_0], AttrMap]'):  #94 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #89 (line in Coconut source)
        @_coconut.property  #89 (line in Coconut source)
        def appDraw(self) -> '_coconut.typing.Callable[[_coconut_typevar_S_0], _coconut.typing.Sequence[Widget[_coconut_typevar_N_2]]]':  #89 (line in Coconut source)
            raise _coconut.NotImplementedError()  #89 (line in Coconut source)
        @_coconut.property  #89 (line in Coconut source)
        def appHandleEvent(self) -> '_coconut.typing.Callable[[BrickEvent[_coconut_typevar_N_2, _coconut_typevar_E_0]], EventM[_coconut_typevar_N_2, _coconut_typevar_S_0, Unit]]':  #89 (line in Coconut source)
            raise _coconut.NotImplementedError()  #89 (line in Coconut source)
        @_coconut.property  #89 (line in Coconut source)
        def appChooseCursor(self) -> '_coconut.typing.Callable[[_coconut_typevar_S_0, T.List[CursorLocation[_coconut_typevar_N_2]]], Maybe[CursorLocation[_coconut_typevar_N_2]]]':  #89 (line in Coconut source)
            raise _coconut.NotImplementedError()  #89 (line in Coconut source)
        @_coconut.property  #89 (line in Coconut source)
        def appStartEvent(self) -> 'EventM[_coconut_typevar_N_2, _coconut_typevar_S_0, Unit]':  #89 (line in Coconut source)
            raise _coconut.NotImplementedError()  #89 (line in Coconut source)
        @_coconut.property  #89 (line in Coconut source)
        def appAttrMap(self) -> '_coconut.typing.Callable[[_coconut_typevar_S_0], AttrMap]':  #89 (line in Coconut source)
            raise _coconut.NotImplementedError()  #89 (line in Coconut source)
else:  #89 (line in Coconut source)
    class _coconut_data_fields_App(_coconut.typing.NamedTuple("App", [("appDraw", '_coconut.typing.Callable[[_coconut_typevar_S_0], _coconut.typing.Sequence[Widget[_coconut_typevar_N_2]]]'), ("appHandleEvent", '_coconut.typing.Callable[[BrickEvent[_coconut_typevar_N_2, _coconut_typevar_E_0]], EventM[_coconut_typevar_N_2, _coconut_typevar_S_0, Unit]]'), ("appChooseCursor", '_coconut.typing.Callable[[_coconut_typevar_S_0, T.List[CursorLocation[_coconut_typevar_N_2]]], Maybe[CursorLocation[_coconut_typevar_N_2]]]'), ("appStartEvent", 'EventM[_coconut_typevar_N_2, _coconut_typevar_S_0, Unit]'), ("appAttrMap", '_coconut.typing.Callable[[_coconut_typevar_S_0], AttrMap]')]), _coconut.typing.Generic[_coconut_typevar_S_0, _coconut_typevar_E_0, _coconut_typevar_N_2]):  #89 (line in Coconut source)
        __slots__ = ()  #89 (line in Coconut source)
class App(_coconut_data_fields_App[_coconut_typevar_S_0, _coconut_typevar_E_0, _coconut_typevar_N_2], _coconut.typing.Generic[_coconut_typevar_S_0, _coconut_typevar_E_0, _coconut_typevar_N_2]):  #89 (line in Coconut source)
    """
    data App s e n = App {appDraw :: s -> [Widget n],
        appChooseCursor :: s -> [CursorLocation n] -> Maybe (CursorLocation n),
        appHandleEvent :: BrickEvent n e -> EventM n s (), appStartEvent :: EventM n s (), appAttrMap :: s -> AttrMap}
    -- s is its state, e its own events (which come from a BChan), and n the
    --  names of its widgets; the first layer that's drawn is in front
    """  #102 (line in Coconut source)

    __slots__ = ()  #89 (line in Coconut source)
    _coconut_is_data = True  #89 (line in Coconut source)
    __match_args__ = ('appDraw', 'appHandleEvent', 'appChooseCursor', 'appStartEvent', 'appAttrMap')  #89 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #89 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #89 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #89 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #89 (line in Coconut source)
    def __eq__(self, other):  #89 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #89 (line in Coconut source)
    def __hash__(self):  #89 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #89 (line in Coconut source)
    if not TYPE_CHECKING:  #89 (line in Coconut source)
        appDraw: _coconut.typing.Callable[[_coconut_typevar_S_0], _coconut.typing.Sequence[Widget[_coconut_typevar_N_2]]]  #89 (line in Coconut source)
        appHandleEvent: _coconut.typing.Callable[[BrickEvent[_coconut_typevar_N_2, _coconut_typevar_E_0]], EventM[_coconut_typevar_N_2, _coconut_typevar_S_0, Unit]]  #89 (line in Coconut source)
        appChooseCursor: _coconut.typing.Callable[[_coconut_typevar_S_0, T.List[CursorLocation[_coconut_typevar_N_2]]], Maybe[CursorLocation[_coconut_typevar_N_2]]]  #89 (line in Coconut source)
        appStartEvent: EventM[_coconut_typevar_N_2, _coconut_typevar_S_0, Unit]  #89 (line in Coconut source)
        appAttrMap: _coconut.typing.Callable[[_coconut_typevar_S_0], AttrMap]  #89 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #89 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #89 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #89 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #89 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (appDraw, appHandleEvent, appChooseCursor, appStartEvent, appAttrMap,) = _coconut.data_field_getters(5)  #89 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #89 (line in Coconut source)
    def __new__(cls,  #89 (line in Coconut source)
        appDraw: _coconut.typing.Callable[[_coconut_typevar_S_0], _coconut.typing.Sequence[Widget[_coconut_typevar_N_2]]],  #90 (line in Coconut source)
        appHandleEvent: _coconut.typing.Callable[[BrickEvent[_coconut_typevar_N_2, _coconut_typevar_E_0]], EventM[_coconut_typevar_N_2, _coconut_typevar_S_0, Unit]]=resizeOrQuit,  #91 (line in Coconut source)
        appChooseCursor: _coconut.typing.Callable[[_coconut_typevar_S_0, T.List[CursorLocation[_coconut_typevar_N_2]]], Maybe[CursorLocation[_coconut_typevar_N_2]]]=neverShowCursor,  #92 (line in Coconut source)
        appStartEvent: EventM[_coconut_typevar_N_2, _coconut_typevar_S_0, Unit]=pure(()),  #93 (line in Coconut source)
        appAttrMap: _coconut.typing.Callable[[_coconut_typevar_S_0], AttrMap]=const(attrMap(defAttr, []))):  #94 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (appDraw, appHandleEvent, appChooseCursor, appStartEvent, appAttrMap))  #89 (line in Coconut source)
    if not TYPE_CHECKING:  #89 (line in Coconut source)
        _coconut_data_defaults = {1: __new__.__defaults__[0], 2: __new__.__defaults__[1], 3: __new__.__defaults__[2], 4: __new__.__defaults__[3]}  #89 (line in Coconut source)
        _field_defaults = {"appHandleEvent": __new__.__defaults__[0], "appChooseCursor": __new__.__defaults__[1], "appStartEvent": __new__.__defaults__[2], "appAttrMap": __new__.__defaults__[3]}  #89 (line in Coconut source)

    def __repr__(self) -> str:  #104 (line in Coconut source)
        return "<App>"  #104 (line in Coconut source)


# Running one:



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('appDraw', 'appHandleEvent', 'appChooseCursor', 'appStartEvent', 'appAttrMap'))  #104 (line in Coconut source)

def simpleApp(widget: Widget[T.Any]) -> App[T.Any, T.Any, T.Any]:  #110 (line in Coconut source)
    """simpleApp :: Widget n -> App s e n -- shows it until there's an event"""  #111 (line in Coconut source)
    return App(appDraw=const([widget,]))  #112 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(simpleApp)  #110 (line in Coconut source)


@_coconut_tco  #115 (line in Coconut source)
def simpleMain(widget: Widget[T.Any]) -> IO[Unit]:  #115 (line in Coconut source)
    """simpleMain :: Ord n => Widget n -> IO ()"""  #116 (line in Coconut source)
    return _coconut_tail_call_of(defaultMain)(simpleApp(widget), ())  #117 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(simpleMain)  #115 (line in Coconut source)


_coconut_typevar_S_1 = _coconut.typing.TypeVar("_coconut_typevar_S_1", infer_variance=True)  #120 (line in Coconut source)

@do  #120 (line in Coconut source)
async def defaultMain(app: App[_coconut_typevar_S_1, T.Any, T.Any], state: _coconut_typevar_S_1) -> IO[_coconut_typevar_S_1]:  #121 (line in Coconut source)
    """defaultMain :: Ord n => App s e n -> s -> IO s -- gives the state that it ended with"""  #122 (line in Coconut source)
    return customMain(nothing, nothing, app, state)  #123 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(defaultMain)  #120 (line in Coconut source)


_coconut_typevar_S_2 = _coconut.typing.TypeVar("_coconut_typevar_S_2", infer_variance=True)  #126 (line in Coconut source)
_coconut_typevar_E_1 = _coconut.typing.TypeVar("_coconut_typevar_E_1", infer_variance=True)  #126 (line in Coconut source)

@do  #126 (line in Coconut source)
async def customMain(  #127 (line in Coconut source)
    build: Maybe[IO[Vty]], events: Maybe[BChan[_coconut_typevar_E_1]], app: App[_coconut_typevar_S_2, _coconut_typevar_E_1, T.Any], state:  #128 (line in Coconut source)
    _coconut_typevar_S_2) -> IO[_coconut_typevar_S_2]:  #129 (line in Coconut source)
    """
    customMain :: Ord n => Maybe (IO Vty) -> Maybe (BChan e) -> App s e n -> s -> IO s
    -- with its own events, or something other than mkVty(defaultConfig)
    """  #133 (line in Coconut source)
    builder = fromMaybe(mkVty(defaultConfig), build)  #134 (line in Coconut source)
    vty = await builder  #135 (line in Coconut source)
    final, last_vty = await (  #136 (line in Coconut source)
        (onException)(customMainWithVty(vty, builder, events, app, state), vty.inputIface.restoreInputState))  #137 (line in Coconut source)
    await last_vty.shutdown  #139 (line in Coconut source)
    return pure(final)  #140 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(customMain)  #126 (line in Coconut source)


_coconut_typevar_S_3 = _coconut.typing.TypeVar("_coconut_typevar_S_3", infer_variance=True)  #143 (line in Coconut source)
_coconut_typevar_E_2 = _coconut.typing.TypeVar("_coconut_typevar_E_2", infer_variance=True)  #143 (line in Coconut source)

@_coconut_tco  #143 (line in Coconut source)
def customMainWithDefaultVty(  #143 (line in Coconut source)
    events: Maybe[BChan[_coconut_typevar_E_2]], app: App[_coconut_typevar_S_3, _coconut_typevar_E_2, T.Any], state:  #144 (line in Coconut source)
    _coconut_typevar_S_3) -> IO[(_coconut.typing.Tuple[_coconut_typevar_S_3, Vty])]:  #145 (line in Coconut source)
    """customMainWithDefaultVty :: Ord n => Maybe (BChan e) -> App s e n -> s -> IO (s, Vty)"""  #146 (line in Coconut source)
    _coconut_where_builder_0 = mkVty(defaultConfig)  #148 (line in Coconut source)


    return _coconut_tail_call_of(_coconut_where_builder_0.__bind__)(lambda vty: customMainWithVty(vty, _coconut_where_builder_0, events, app, state))  #147 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(customMainWithDefaultVty)  #143 (line in Coconut source)


_coconut_typevar_S_4 = _coconut.typing.TypeVar("_coconut_typevar_S_4", infer_variance=True)  #151 (line in Coconut source)
_coconut_typevar_E_3 = _coconut.typing.TypeVar("_coconut_typevar_E_3", infer_variance=True)  #151 (line in Coconut source)

@do  #151 (line in Coconut source)
async def customMainWithVty(  #152 (line in Coconut source)
    vty: Vty, builder: IO[Vty], events: Maybe[BChan[_coconut_typevar_E_3]], app: App[_coconut_typevar_S_4, _coconut_typevar_E_3, T.Any], state:  #153 (line in Coconut source)
    _coconut_typevar_S_4) -> IO[(_coconut.typing.Tuple[_coconut_typevar_S_4, Vty])]:  #154 (line in Coconut source)
    """
    customMainWithVty :: Ord n => Vty -> IO Vty -> Maybe (BChan e) -> App s e n -> s -> IO (s, Vty)
    -- the Vty that it ends with (which is another one after
    --  suspendAndResume) isn't shut down
    """  #159 (line in Coconut source)
    own_events: BChan[BrickEvent[T.Any, _coconut_typevar_E_3]] = await newBChan(20)  #160 (line in Coconut source)
    context = await _new_context(builder, vty, lambda event: writeBChan(own_events, VtyEvent(event)))  #161 (line in Coconut source)
    _coconut_case_match_to_0 = events  #162 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #163 (line in Coconut source)
    if TYPE_CHECKING:  #163 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #163 (line in Coconut source)
        _coconut_match_set_name_channel = _coconut_sentinel  #163 (line in Coconut source)
        channel = _coconut_sentinel  #163 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, Just):  #163 (line in Coconut source)
        _coconut_match_temp_0 = _coconut_match_fields(_coconut_case_match_to_0, Just, 'Just', 1)  # type: _coconut_matched_fields  #163 (line in Coconut source)
        if _coconut_match_temp_0 is not None:  #163 (line in Coconut source)
            _coconut_match_set_name_channel = _coconut_match_temp_0[0]  #163 (line in Coconut source)
            _coconut_case_match_check_0 = True  #163 (line in Coconut source)
    if _coconut_case_match_check_0:  #163 (line in Coconut source)
        channel = _coconut_match_set_name_channel  #163 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #163 (line in Coconut source)
        if TYPE_CHECKING:  #163 (line in Coconut source)
            try: assert _coconut.isinstance(events, Just)  #163 (line in Coconut source)
            finally: pass  #163 (line in Coconut source)
        read_event = readBChan2(own_events, channel).__fmap__(_either_event)  #163 (line in Coconut source)
    else:  #164 (line in Coconut source)
        if TYPE_CHECKING:  #164 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #164 (line in Coconut source)
            try: assert not _coconut.isinstance(events, _coconut.unhandled_data_type(Just, 1)[0] or Just)  #164 (line in Coconut source)
            finally: pass  #164 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Nothing):  #164 (line in Coconut source)
            _coconut_match_temp_1 = _coconut_match_fields(_coconut_case_match_to_0, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #164 (line in Coconut source)
            if _coconut_match_temp_1 is not None:  #164 (line in Coconut source)
                _coconut_case_match_check_0 = True  #164 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #164 (line in Coconut source)
            if TYPE_CHECKING:  #164 (line in Coconut source)
                try: assert _coconut.isinstance(events, Nothing)  #164 (line in Coconut source)
                finally: pass  #164 (line in Coconut source)
            read_event = readBChan(own_events)  #164 (line in Coconut source)
        else:  #162 (line in Coconut source)
            if TYPE_CHECKING:  #162 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #162 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Just, 1)[0] or Just) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #162 (line in Coconut source)
                    _coconut.match_already_handled()  #162 (line in Coconut source)
                else:  #162 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_case_match_to_0)  #162 (line in Coconut source)
                    _coconut.match_unhandled(_coconut_case_match_to_0)  #162 (line in Coconut source)

            if _coconut_case_match_check_0 is False:  #162 (line in Coconut source)
                raise _coconut_MatchError('read_event = match events:', _coconut_case_match_to_0)  #162 (line in Coconut source)

    return (onException)(_run_from_start(app, read_event, context, state), _shut_down(context))  #165 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(customMainWithVty)  #151 (line in Coconut source)


@_coconut_tco  #168 (line in Coconut source)
def _either_event(event: Either[T.Any, T.Any]) -> BrickEvent[T.Any, T.Any]:  #168 (line in Coconut source)
    _coconut_case_match_to_1 = event  #169 (line in Coconut source)
    _coconut_case_match_check_1 = False  # type: _coconut.bool  #170 (line in Coconut source)
    if TYPE_CHECKING:  #170 (line in Coconut source)
        _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #170 (line in Coconut source)
        _coconut_match_set_name_own = _coconut_sentinel  #170 (line in Coconut source)
        own = _coconut_sentinel  #170 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_1, Left):  #170 (line in Coconut source)
        _coconut_match_temp_2 = _coconut_match_fields(_coconut_case_match_to_1, Left, 'Left', 1)  # type: _coconut_matched_fields  #170 (line in Coconut source)
        if _coconut_match_temp_2 is not None:  #170 (line in Coconut source)
            _coconut_match_set_name_own = _coconut_match_temp_2[0]  #170 (line in Coconut source)
            _coconut_case_match_check_1 = True  #170 (line in Coconut source)
    if _coconut_case_match_check_1:  #170 (line in Coconut source)
        own = _coconut_match_set_name_own  #170 (line in Coconut source)
    if _coconut_case_match_check_1 is True:  #170 (line in Coconut source)
        return own  #170 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #171 (line in Coconut source)
        if TYPE_CHECKING:  #171 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #171 (line in Coconut source)
            _coconut_match_set_name_from_app = _coconut_sentinel  #171 (line in Coconut source)
            from_app = _coconut_sentinel  #171 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, Right):  #171 (line in Coconut source)
            _coconut_match_temp_3 = _coconut_match_fields(_coconut_case_match_to_1, Right, 'Right', 1)  # type: _coconut_matched_fields  #171 (line in Coconut source)
            if _coconut_match_temp_3 is not None:  #171 (line in Coconut source)
                _coconut_match_set_name_from_app = _coconut_match_temp_3[0]  #171 (line in Coconut source)
                _coconut_case_match_check_1 = True  #171 (line in Coconut source)
        if _coconut_case_match_check_1:  #171 (line in Coconut source)
            from_app = _coconut_match_set_name_from_app  #171 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #171 (line in Coconut source)
            return _coconut_tail_call_of(AppEvent)(from_app)  #171 (line in Coconut source)


    if _coconut_case_match_check_1 is False:  #169 (line in Coconut source)
        if TYPE_CHECKING:  #169 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #169 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_1, _coconut.unhandled_data_type(Left, 1)[0] or Left) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.unhandled_data_type(Right, 1)[0] or Right):  #169 (line in Coconut source)
                _coconut.match_already_handled()  #169 (line in Coconut source)
            else:  #169 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_1)  #169 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_1)  #169 (line in Coconut source)

    raise _coconut_MatchError('match event:', _coconut_case_match_to_1)  #169 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_either_event)  #168 (line in Coconut source)


_coconut_typevar_S_5 = _coconut.typing.TypeVar("_coconut_typevar_S_5", infer_variance=True)  #174 (line in Coconut source)

@do  #174 (line in Coconut source)
async def _run_from_start(  #175 (line in Coconut source)
    app: App[_coconut_typevar_S_5, T.Any, T.Any], read_event: IO[BrickEvent[T.Any, T.Any]], context: VtyContext, state:  #176 (line in Coconut source)
    _coconut_typevar_S_5) -> IO[(_coconut.typing.Tuple[_coconut_typevar_S_5, Vty])]:  #177 (line in Coconut source)
    nothing_drawn: RenderState[T.Any] = RenderState()  #178 (line in Coconut source)
    started, asked = await _handle(app.appStartEvent, context, nothing_drawn, (), state)  #179 (line in Coconut source)
    final, last_context = await _loop(  #180 (line in Coconut source)
        app, read_event, _carried_on(asked, nothing_drawn), (), True, asked.vtyContext, started)  #181 (line in Coconut source)
    await killThread(last_context.vtyContextThread)  #183 (line in Coconut source)
    return pure((final, last_context.vtyContextHandle))  #184 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_run_from_start)  #174 (line in Coconut source)


_coconut_typevar_S_6 = _coconut.typing.TypeVar("_coconut_typevar_S_6", infer_variance=True)  #187 (line in Coconut source)

@do  #187 (line in Coconut source)
async def _loop(  #188 (line in Coconut source)
    app: App[_coconut_typevar_S_6, T.Any, T.Any],  #189 (line in Coconut source)
    read_event: IO[BrickEvent[T.Any, T.Any]],  #190 (line in Coconut source)
    drawn: RenderState[T.Any],  #191 (line in Coconut source)
    layers: _Layers,  #192 (line in Coconut source)
    redraw: bool,  #193 (line in Coconut source)
    context: VtyContext,  #194 (line in Coconut source)
    state: _coconut_typevar_S_6,  #195 (line in Coconut source)
    ) -> IO[(_coconut.typing.Tuple[_coconut_typevar_S_6, VtyContext])]:  #196 (line in Coconut source)
    """Draws, and handles an event, until one ends it."""  #197 (line in Coconut source)
    first, first_layers = (await _draw(context, app, state, drawn)) if redraw else (drawn, layers)  #198 (line in Coconut source)
    event: BrickEvent[T.Any, T.Any] = await read_event  #199 (line in Coconut source)
# (what's on the screen has to be right for the event to be handled)
    now, now_layers = (await _draw(context, app, state, first)) if (  #201 (line in Coconut source)
        (isinstance)(event, VtyEvent) and (isinstance)(event.event, EvResize)  #202 (line in Coconut source)
        ) else (first, first_layers)  #203 (line in Coconut source)
    after, asked = await _handle(  #204 (line in Coconut source)
        app.appHandleEvent(_clicked(now, now_layers, event)), context, now, now_layers, state)  #205 (line in Coconut source)
    if asked.nextAction == Halt():  #207 (line in Coconut source)
        return pure((after, asked.vtyContext))  #208 (line in Coconut source)
    return _loop(  #209 (line in Coconut source)
        app,  #210 (line in Coconut source)
        read_event,  #211 (line in Coconut source)
        _carried_on(asked, now),  #212 (line in Coconut source)
        now_layers,  #213 (line in Coconut source)
        asked.nextAction == Continue(),  #214 (line in Coconut source)
        asked.vtyContext,  #215 (line in Coconut source)
        after)  #216 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_loop)  #187 (line in Coconut source)


_coconut_typevar_S_7 = _coconut.typing.TypeVar("_coconut_typevar_S_7", infer_variance=True)  #220 (line in Coconut source)

@do  #220 (line in Coconut source)
async def _handle(  #221 (line in Coconut source)
    action: EventM[T.Any, _coconut_typevar_S_7, Unit], context: VtyContext, drawn: RenderState[T.Any], layers: _Layers, state:  #222 (line in Coconut source)
    _coconut_typevar_S_7) -> IO[(_coconut.typing.Tuple[_coconut_typevar_S_7, EventState[T.Any]])]:  #223 (line in Coconut source)
    """The state after an event, and what else it asked for."""  #224 (line in Coconut source)
    asked = await newIORef(EventState(context))  #225 (line in Coconut source)
    _, after = await runEventM(action, EventRO(drawn.viewportMap, layers, drawn, asked), state)  #226 (line in Coconut source)
    return readIORef(asked).__fmap__(lambda final: (after, final))  #227 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_handle)  #220 (line in Coconut source)


@_coconut_tco  #230 (line in Coconut source)
def _carried_on(asked: EventState[T.Any], drawn: RenderState[T.Any]) -> RenderState[T.Any]:  #230 (line in Coconut source)
    """What the next frame needs, from an event and the frame before it."""  #231 (line in Coconut source)
    return _coconut_tail_call_of(drawn._replace)(  #232 (line in Coconut source)
        rsScrollRequests=asked.esScrollRequests,  #233 (line in Coconut source)
        requestedVisibleNames=asked.requestedVisibleNames,  #234 (line in Coconut source)
        renderCache=frozendict() if InvalidateEntire() in asked.cacheInvalidateRequests else frozendict(  #235 (line in Coconut source)
            ((name, entry)  #236 (line in Coconut source)
            for name, entry in drawn.renderCache.items()  #237 (line in Coconut source)
            if InvalidateSingle(name) not in asked.cacheInvalidateRequests))  #238 (line in Coconut source)
        if asked.cacheInvalidateRequests else drawn.renderCache)  #239 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_carried_on)  #230 (line in Coconut source)


_coconut_typevar_S_8 = _coconut.typing.TypeVar("_coconut_typevar_S_8", infer_variance=True)  #243 (line in Coconut source)

@do  #243 (line in Coconut source)
async def _draw(  #244 (line in Coconut source)
    context: VtyContext, app: App[_coconut_typevar_S_8, T.Any, T.Any], state: _coconut_typevar_S_8, drawn: RenderState[T.Any]  #245 (line in Coconut source)
    ) -> IO[(_coconut.typing.Tuple[RenderState[T.Any], _Layers])]:  #246 (line in Coconut source)
    vty = context.vtyContextHandle  #247 (line in Coconut source)
    region = await vty.outputIface.displayBounds  #248 (line in Coconut source)
    after, picture, cursor, layers = renderFinal(  #249 (line in Coconut source)
        app.appAttrMap(state), app.appDraw(state), region, _coconut_partial(app.appChooseCursor, state), drawn)  #250 (line in Coconut source)
    _coconut_case_match_to_2 = cursor  #252 (line in Coconut source)
    _coconut_case_match_check_2 = False  # type: _coconut.bool  #253 (line in Coconut source)
    if TYPE_CHECKING:  #253 (line in Coconut source)
        _coconut_case_match_to_2_orig = _coconut_case_match_to_2  #253 (line in Coconut source)
        _coconut_match_set_name_column = _coconut_sentinel  #253 (line in Coconut source)
        _coconut_match_set_name_row = _coconut_sentinel  #253 (line in Coconut source)
        column = _coconut_sentinel  #253 (line in Coconut source)
        row = _coconut_sentinel  #253 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_2, Just):  #253 (line in Coconut source)
        _coconut_match_temp_4 = _coconut_match_fields(_coconut_case_match_to_2, Just, 'Just', 1)  # type: _coconut_matched_fields  #253 (line in Coconut source)
        if _coconut_match_temp_4 is not None:  #253 (line in Coconut source)
            _coconut_match_temp_5 = _coconut_match_temp_4[0]  #253 (line in Coconut source)
            if _coconut.isinstance(_coconut_match_temp_5, CursorLocation):  #253 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_fields(_coconut_match_temp_5, CursorLocation, 'CursorLocation', 3)  # type: _coconut_matched_fields  #253 (line in Coconut source)
                if (_coconut_match_temp_6 is not None) and (_coconut_match_temp_6[2] is True):  #253 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_temp_6[0]  #253 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_7, Location):  #253 (line in Coconut source)
                        _coconut_match_temp_8 = _coconut_match_fields(_coconut_match_temp_7, Location, 'Location', 2)  # type: _coconut_matched_fields  #253 (line in Coconut source)
                        if _coconut_match_temp_8 is not None:  #253 (line in Coconut source)
                            _coconut_match_set_name_column = _coconut_match_temp_8[0]  #253 (line in Coconut source)
                            _coconut_match_set_name_row = _coconut_match_temp_8[1]  #253 (line in Coconut source)
                            _coconut_case_match_check_2 = True  #253 (line in Coconut source)
    if _coconut_case_match_check_2:  #253 (line in Coconut source)
        column = _coconut_match_set_name_column  #253 (line in Coconut source)
        row = _coconut_match_set_name_row  #253 (line in Coconut source)
    if _coconut_case_match_check_2 is True:  #253 (line in Coconut source)
        if TYPE_CHECKING:  #253 (line in Coconut source)
            try: assert _coconut.isinstance(cursor, Just)  #253 (line in Coconut source)
            finally: pass  #253 (line in Coconut source)
        shown = AbsoluteCursor(column, row)  #253 (line in Coconut source)
    else:  #254 (line in Coconut source)
        if TYPE_CHECKING:  #254 (line in Coconut source)
            _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #254 (line in Coconut source)
            _coconut_match_set_name_column = _coconut_sentinel  #254 (line in Coconut source)
            _coconut_match_set_name_row = _coconut_sentinel  #254 (line in Coconut source)
            column = _coconut_sentinel  #254 (line in Coconut source)
            row = _coconut_sentinel  #254 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_2, Just):  #254 (line in Coconut source)
            _coconut_match_temp_9 = _coconut_match_fields(_coconut_case_match_to_2, Just, 'Just', 1)  # type: _coconut_matched_fields  #254 (line in Coconut source)
            if _coconut_match_temp_9 is not None:  #254 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_temp_9[0]  #254 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_10, CursorLocation):  #254 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut_match_fields(_coconut_match_temp_10, CursorLocation, 'CursorLocation', 3)  # type: _coconut_matched_fields  #254 (line in Coconut source)
                    if _coconut_match_temp_11 is not None:  #254 (line in Coconut source)
                        _coconut_match_temp_12 = _coconut_match_temp_11[0]  #254 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_12, Location):  #254 (line in Coconut source)
                            _coconut_match_temp_13 = _coconut_match_fields(_coconut_match_temp_12, Location, 'Location', 2)  # type: _coconut_matched_fields  #254 (line in Coconut source)
                            if _coconut_match_temp_13 is not None:  #254 (line in Coconut source)
                                _coconut_match_set_name_column = _coconut_match_temp_13[0]  #254 (line in Coconut source)
                                _coconut_match_set_name_row = _coconut_match_temp_13[1]  #254 (line in Coconut source)
                                _coconut_case_match_check_2 = True  #254 (line in Coconut source)
        if _coconut_case_match_check_2:  #254 (line in Coconut source)
            column = _coconut_match_set_name_column  #254 (line in Coconut source)
            row = _coconut_match_set_name_row  #254 (line in Coconut source)
        if _coconut_case_match_check_2 is True:  #254 (line in Coconut source)
            if TYPE_CHECKING:  #254 (line in Coconut source)
                try: assert _coconut.isinstance(cursor, Just)  #254 (line in Coconut source)
                finally: pass  #254 (line in Coconut source)
            shown = PositionOnly(True, column, row)  #254 (line in Coconut source)
        else:  #255 (line in Coconut source)
            if TYPE_CHECKING:  #255 (line in Coconut source)
                _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #255 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_2, Nothing):  #255 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_fields(_coconut_case_match_to_2, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #255 (line in Coconut source)
                if _coconut_match_temp_14 is not None:  #255 (line in Coconut source)
                    _coconut_case_match_check_2 = True  #255 (line in Coconut source)
            if _coconut_case_match_check_2 is True:  #255 (line in Coconut source)
                if TYPE_CHECKING:  #255 (line in Coconut source)
                    try: assert _coconut.isinstance(cursor, Nothing)  #255 (line in Coconut source)
                    finally: pass  #255 (line in Coconut source)
                shown = NoCursor()  #255 (line in Coconut source)
            else:  #252 (line in Coconut source)
                if TYPE_CHECKING:  #252 (line in Coconut source)
                    _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #252 (line in Coconut source)
                    if _coconut.isinstance(_coconut_case_match_to_2, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #252 (line in Coconut source)
                        _coconut.match_already_handled()  #252 (line in Coconut source)
                    elif _coconut.isinstance(_coconut_case_match_to_2, _coconut.unhandled_data_type(Just, 1)[0] or Just):  #252 (line in Coconut source)
                        _coconut.match_unhandled(_coconut_case_match_to_2)  #252 (line in Coconut source)
                        _coconut_exhaustiveness_field_0 = _coconut.fields_of(Just)(_coconut_case_match_to_2)[0]  #252 (line in Coconut source)
                        if _coconut.isinstance(_coconut_exhaustiveness_field_0, _coconut.unhandled_data_type(CursorLocation, 3)[0] or CursorLocation):  #252 (line in Coconut source)
                            _coconut_exhaustiveness_field_1 = _coconut.fields_of(CursorLocation)(_coconut_exhaustiveness_field_0)[0]  #252 (line in Coconut source)
                            _coconut_exhaustiveness_field_2 = _coconut.fields_of(CursorLocation)(_coconut_exhaustiveness_field_0)[2]  #252 (line in Coconut source)
                            if _coconut.isinstance(_coconut_exhaustiveness_field_1, _coconut.unhandled_data_type(Location, 2)[0] or Location):  #252 (line in Coconut source)
                                _coconut.match_already_handled()  #252 (line in Coconut source)
                            else:  #252 (line in Coconut source)
                                _coconut.match_must_be_total(_coconut_exhaustiveness_field_1)  #252 (line in Coconut source)
                                _coconut.match_unhandled(_coconut_exhaustiveness_field_1)  #252 (line in Coconut source)
                        else:  #252 (line in Coconut source)
                            _coconut.match_must_be_total(_coconut_exhaustiveness_field_0)  #252 (line in Coconut source)
                            _coconut.match_unhandled(_coconut_exhaustiveness_field_0)  #252 (line in Coconut source)
                    else:  #252 (line in Coconut source)
                        _coconut.match_must_be_total(_coconut_case_match_to_2)  #252 (line in Coconut source)
                        _coconut.match_unhandled(_coconut_case_match_to_2)  #252 (line in Coconut source)

                if _coconut_case_match_check_2 is False:  #252 (line in Coconut source)
                    raise _coconut_MatchError('shown = match cursor:', _coconut_case_match_to_2)  #252 (line in Coconut source)

    await vty.update(picture._replace(picCursor=shown))  #256 (line in Coconut source)
# (they've been done now)
    return pure((after._replace(rsScrollRequests=(), requestedVisibleNames=frozenset()), layers))  #258 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_draw)  #243 (line in Coconut source)


@_coconut_tco  #261 (line in Coconut source)
def _clicked(drawn: RenderState[T.Any], layers: _Layers, event: BrickEvent[T.Any, T.Any]) -> BrickEvent[T.Any, T.Any]:  #261 (line in Coconut source)
    """If it's a click on something that's clickable, says so."""  #262 (line in Coconut source)
    _coconut_case_match_to_3 = event  #263 (line in Coconut source)
    _coconut_case_match_check_3 = False  # type: _coconut.bool  #264 (line in Coconut source)
    if TYPE_CHECKING:  #264 (line in Coconut source)
        _coconut_case_match_to_3_orig = _coconut_case_match_to_3  #264 (line in Coconut source)
        _coconut_match_set_name_column = _coconut_sentinel  #264 (line in Coconut source)
        _coconut_match_set_name_row = _coconut_sentinel  #264 (line in Coconut source)
        _coconut_match_set_name_button = _coconut_sentinel  #264 (line in Coconut source)
        _coconut_match_set_name_modifiers = _coconut_sentinel  #264 (line in Coconut source)
        column = _coconut_sentinel  #264 (line in Coconut source)
        row = _coconut_sentinel  #264 (line in Coconut source)
        button = _coconut_sentinel  #264 (line in Coconut source)
        modifiers = _coconut_sentinel  #264 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_3, VtyEvent):  #264 (line in Coconut source)
        _coconut_match_temp_15 = _coconut_match_fields(_coconut_case_match_to_3, VtyEvent, 'VtyEvent', 1)  # type: _coconut_matched_fields  #264 (line in Coconut source)
        if _coconut_match_temp_15 is not None:  #264 (line in Coconut source)
            _coconut_match_temp_16 = _coconut_match_temp_15[0]  #264 (line in Coconut source)
            if _coconut.isinstance(_coconut_match_temp_16, EvMouseDown):  #264 (line in Coconut source)
                _coconut_match_temp_17 = _coconut_match_fields(_coconut_match_temp_16, EvMouseDown, 'EvMouseDown', 4)  # type: _coconut_matched_fields  #264 (line in Coconut source)
                if _coconut_match_temp_17 is not None:  #264 (line in Coconut source)
                    _coconut_match_set_name_column = _coconut_match_temp_17[0]  #264 (line in Coconut source)
                    _coconut_match_set_name_row = _coconut_match_temp_17[1]  #264 (line in Coconut source)
                    _coconut_match_set_name_button = _coconut_match_temp_17[2]  #264 (line in Coconut source)
                    _coconut_match_set_name_modifiers = _coconut_match_temp_17[3]  #264 (line in Coconut source)
                    _coconut_case_match_check_3 = True  #264 (line in Coconut source)
    if _coconut_case_match_check_3:  #264 (line in Coconut source)
        column = _coconut_match_set_name_column  #264 (line in Coconut source)
        row = _coconut_match_set_name_row  #264 (line in Coconut source)
        button = _coconut_match_set_name_button  #264 (line in Coconut source)
        modifiers = _coconut_match_set_name_modifiers  #264 (line in Coconut source)
    if _coconut_case_match_check_3 is True:  #264 (line in Coconut source)
        if TYPE_CHECKING:  #264 (line in Coconut source)
            try: assert _coconut.isinstance(event, VtyEvent)  #264 (line in Coconut source)
            finally: pass  #264 (line in Coconut source)
        return _coconut_tail_call_of(_on_name)(  #264 (line in Coconut source)
            drawn, layers, (column, row), lambda name, at: MouseDown(name, button, modifiers, at), event)  #265 (line in Coconut source)
    if _coconut_case_match_check_3 is False:  #267 (line in Coconut source)
        if TYPE_CHECKING:  #267 (line in Coconut source)
            _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #267 (line in Coconut source)
            _coconut_match_set_name_column = _coconut_sentinel  #267 (line in Coconut source)
            _coconut_match_set_name_row = _coconut_sentinel  #267 (line in Coconut source)
            _coconut_match_set_name_button = _coconut_sentinel  #267 (line in Coconut source)
            column = _coconut_sentinel  #267 (line in Coconut source)
            row = _coconut_sentinel  #267 (line in Coconut source)
            button = _coconut_sentinel  #267 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_3, VtyEvent):  #267 (line in Coconut source)
            _coconut_match_temp_18 = _coconut_match_fields(_coconut_case_match_to_3, VtyEvent, 'VtyEvent', 1)  # type: _coconut_matched_fields  #267 (line in Coconut source)
            if _coconut_match_temp_18 is not None:  #267 (line in Coconut source)
                _coconut_match_temp_19 = _coconut_match_temp_18[0]  #267 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_19, EvMouseUp):  #267 (line in Coconut source)
                    _coconut_match_temp_20 = _coconut_match_fields(_coconut_match_temp_19, EvMouseUp, 'EvMouseUp', 3)  # type: _coconut_matched_fields  #267 (line in Coconut source)
                    if _coconut_match_temp_20 is not None:  #267 (line in Coconut source)
                        _coconut_match_set_name_column = _coconut_match_temp_20[0]  #267 (line in Coconut source)
                        _coconut_match_set_name_row = _coconut_match_temp_20[1]  #267 (line in Coconut source)
                        _coconut_match_set_name_button = _coconut_match_temp_20[2]  #267 (line in Coconut source)
                        _coconut_case_match_check_3 = True  #267 (line in Coconut source)
        if _coconut_case_match_check_3:  #267 (line in Coconut source)
            column = _coconut_match_set_name_column  #267 (line in Coconut source)
            row = _coconut_match_set_name_row  #267 (line in Coconut source)
            button = _coconut_match_set_name_button  #267 (line in Coconut source)
        if _coconut_case_match_check_3 is True:  #267 (line in Coconut source)
            if TYPE_CHECKING:  #267 (line in Coconut source)
                try: assert _coconut.isinstance(event, VtyEvent)  #267 (line in Coconut source)
                finally: pass  #267 (line in Coconut source)
            return _coconut_tail_call_of(_on_name)(  #267 (line in Coconut source)
                drawn, layers, (column, row), lambda name, at: MouseUp(name, button, at), event)  #268 (line in Coconut source)
    return event  #270 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_clicked)  #261 (line in Coconut source)


@_coconut_tco  #273 (line in Coconut source)
def _on_name(  #273 (line in Coconut source)
    drawn: RenderState[T.Any], layers: _Layers, at: (_coconut.typing.Tuple[int, int]), make: T.Any, event: BrickEvent[T.Any, T.Any]  #274 (line in Coconut source)
    ) -> BrickEvent[T.Any, T.Any]:  #275 (line in Coconut source)
    _coconut_case_match_to_4 = _clicked_extents(at, layers)  #276 (line in Coconut source)
    _coconut_case_match_check_4 = False  # type: _coconut.bool  #277 (line in Coconut source)
    if TYPE_CHECKING:  #277 (line in Coconut source)
        _coconut_match_set_name_name = _coconut_sentinel  #277 (line in Coconut source)
        _coconut_match_set_name_corner = _coconut_sentinel  #277 (line in Coconut source)
        name = _coconut_sentinel  #277 (line in Coconut source)
        corner = _coconut_sentinel  #277 (line in Coconut source)
    if ((_coconut.isinstance(_coconut_case_match_to_4, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_4, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_4, _coconut.abc.Sequence))) and (_coconut.len(_coconut_case_match_to_4) >= 1):  #277 (line in Coconut source)
        _coconut_match_temp_21 = _coconut_case_match_to_4[0]  #277 (line in Coconut source)
        if _coconut.isinstance(_coconut_match_temp_21, Extent):  #277 (line in Coconut source)
            _coconut_match_temp_22 = _coconut_match_fields(_coconut_match_temp_21, Extent, 'Extent', 3)  # type: _coconut_matched_fields  #277 (line in Coconut source)
            if _coconut_match_temp_22 is not None:  #277 (line in Coconut source)
                _coconut_match_set_name_name = _coconut_match_temp_22[0]  #277 (line in Coconut source)
                _coconut_match_set_name_corner = _coconut_match_temp_22[1]  #277 (line in Coconut source)
                _coconut_case_match_check_4 = True  #277 (line in Coconut source)
    if _coconut_case_match_check_4:  #277 (line in Coconut source)
        name = _coconut_match_set_name_name  #277 (line in Coconut source)
        corner = _coconut_match_set_name_corner  #277 (line in Coconut source)
    if _coconut_case_match_check_4 and not (name in drawn.clickableNames):  #277 (line in Coconut source)
        _coconut_case_match_check_4 = False  #277 (line in Coconut source)
    if _coconut_case_match_check_4 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_4, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_4, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_4, _coconut.str_like_types)):  #277 (line in Coconut source)
        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case [Extent(name, corner, _)] + _ if name in drawn.clickableNames:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #277 (line in Coconut source)
    if _coconut_case_match_check_4 is True:  #277 (line in Coconut source)
        if TYPE_CHECKING:  #277 (line in Coconut source)
            assert name in drawn.clickableNames  #277 (line in Coconut source)
        vp = drawn.viewportMap.get(name, None)  #278 (line in Coconut source)
        scrolled = Location(vp.vpLeft, vp.vpTop) if vp is not None else Location(0, 0)  #279 (line in Coconut source)
        return _coconut_tail_call_of(make)(name, Location(  #280 (line in Coconut source)
            at[0] - corner.column + scrolled.column, at[1] - corner.row + scrolled.row))  #281 (line in Coconut source)
    if _coconut_case_match_check_4 is False:  #283 (line in Coconut source)
        return event  #284 (line in Coconut source)


# The terminal:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_on_name)  #273 (line in Coconut source)


@do  #290 (line in Coconut source)
async def _new_context(builder: IO[Vty], vty: Vty, put_event: _coconut.typing.Callable[[Event], IO[Unit]]) -> IO[VtyContext]:  #291 (line in Coconut source)
    """With a thread that reads its events."""  #292 (line in Coconut source)
    thread = await forkIO(forever(vty.nextEvent.__bind__(put_event)))  #293 (line in Coconut source)
    return pure(VtyContext(builder, vty, thread, put_event))  #294 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_new_context)  #290 (line in Coconut source)


@do  #297 (line in Coconut source)
async def _shut_down(context: VtyContext) -> IO[Unit]:  #298 (line in Coconut source)
    await killThread(context.vtyContextThread)  #299 (line in Coconut source)
    return context.vtyContextHandle.shutdown  #300 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_shut_down)  #297 (line in Coconut source)


_coconut_typevar_S_9 = _coconut.typing.TypeVar("_coconut_typevar_S_9", infer_variance=True)  #303 (line in Coconut source)

@do  #303 (line in Coconut source)
async def suspendAndResume(action: IO[_coconut_typevar_S_9]) -> EventM[T.Any, _coconut_typevar_S_9, Unit]:  #304 (line in Coconut source)
    """
    suspendAndResume :: Ord n => IO s -> EventM n s ()
    -- gives the terminal back while something else runs, such as an editor,
    --  which gives the new state
    """  #309 (line in Coconut source)
    return put(await suspendAndResume_(action))  #310 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(suspendAndResume)  #303 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #313 (line in Coconut source)

@do  #313 (line in Coconut source)
async def suspendAndResume_(action: IO[_coconut_typevar_A_0]) -> EventM[T.Any, T.Any, _coconut_typevar_A_0]:  #314 (line in Coconut source)
    """suspendAndResume' :: Ord n => IO a -> EventM n s a"""  #315 (line in Coconut source)
    context = await getVtyContext  #316 (line in Coconut source)
    await liftIO(_shut_down(context))  #317 (line in Coconut source)
    result: _coconut_typevar_A_0 = await liftIO(action)  #318 (line in Coconut source)
    vty: Vty = await liftIO(context.vtyContextBuilder)  #319 (line in Coconut source)
    fresh: VtyContext = await liftIO(_new_context(context.vtyContextBuilder, vty, context.vtyContextPutEvent))  #320 (line in Coconut source)
    await modifyEventState(lambda before: before._replace(vtyContext=fresh))  #321 (line in Coconut source)
    await invalidateCache  #322 (line in Coconut source)
    return pure(result)  #323 (line in Coconut source)


#: getVtyHandle :: EventM n s Vty

if not TYPE_CHECKING: _coconut_lazy_annotate_def(suspendAndResume_)  #313 (line in Coconut source)


getVtyHandle: EventM[T.Any, T.Any, Vty] = getVtyContext.__fmap__(((lambda _coconut_obj: _coconut_obj.vtyContextHandle) if TYPE_CHECKING else _coconut.operator.attrgetter("vtyContextHandle")))  #327 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #327 (line in Coconut source)


@do  #330 (line in Coconut source)
async def setVtyMode(mode: Mode, on: bool) -> EventM[T.Any, T.Any, Unit]:  #331 (line in Coconut source)
    """setVtyMode :: Mode -> Bool -> EventM n s ()"""  #332 (line in Coconut source)
    vty = await getVtyHandle  #333 (line in Coconut source)
    return liftIO(vty.outputIface.setMode(mode, on))  #334 (line in Coconut source)


#: enableMouseEvents :: EventM n s ()

if not TYPE_CHECKING: _coconut_lazy_annotate_def(setVtyMode)  #330 (line in Coconut source)


enableMouseEvents: EventM[T.Any, T.Any, Unit] = setVtyMode(Mouse(), True)  #338 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #338 (line in Coconut source)


#: disableMouseEvents :: EventM n s ()
disableMouseEvents: EventM[T.Any, T.Any, Unit] = setVtyMode(Mouse(), False)  #342 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #342 (line in Coconut source)


# What's on the screen:


_coconut_typevar_N_3 = _coconut.typing.TypeVar("_coconut_typevar_N_3", infer_variance=True)  #348 (line in Coconut source)

@_coconut_tco  #348 (line in Coconut source)
def lookupViewport(name: _coconut_typevar_N_3) -> EventM[_coconut_typevar_N_3, T.Any, Maybe[Viewport]]:  #348 (line in Coconut source)
    """lookupViewport :: Ord n => n -> EventM n s (Maybe Viewport)"""  #349 (line in Coconut source)
    return _coconut_tail_call_of(asksEvent)(lambda environment: (  #350 (line in Coconut source)
        Just(environment.eventViewportMap[name]) if name in environment.eventViewportMap else nothing))  #351 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lookupViewport)  #348 (line in Coconut source)


_coconut_typevar_N_4 = _coconut.typing.TypeVar("_coconut_typevar_N_4", infer_variance=True)  #355 (line in Coconut source)

@_coconut_tco  #355 (line in Coconut source)
def lookupExtent(name: _coconut_typevar_N_4) -> EventM[_coconut_typevar_N_4, T.Any, Maybe[Extent[_coconut_typevar_N_4]]]:  #355 (line in Coconut source)
    """lookupExtent :: Eq n => n -> EventM n s (Maybe (Extent n))"""  #356 (line in Coconut source)
    return _coconut_tail_call_of(asksEvent)(lambda environment: next((  #357 (line in Coconut source)
        Just(extent)  #358 (line in Coconut source)
        for layer in environment.latestExtents  #359 (line in Coconut source)
        for extent in layer.layerAppExtents  #360 (line in Coconut source)
        if extent.extentName == name)  #361 (line in Coconut source)
        , nothing))  #362 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lookupExtent)  #355 (line in Coconut source)


@_coconut_tco  #365 (line in Coconut source)
def findClickedExtents(at: (_coconut.typing.Tuple[int, int])) -> EventM[T.Any, T.Any, T.List[Extent[T.Any]]]:  #365 (line in Coconut source)
    """findClickedExtents :: (Int, Int) -> EventM n s [Extent n] -- the innermost first"""  #366 (line in Coconut source)
    return _coconut_tail_call_of(asksEvent)(lambda environment: _clicked_extents(at, environment.latestExtents))  #367 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(findClickedExtents)  #365 (line in Coconut source)


def _clicked_extents(at: (_coconut.typing.Tuple[int, int]), layers: _Layers) -> T.List[Extent[T.Any]]:  #370 (line in Coconut source)
    """In the first layer that has something there."""  #371 (line in Coconut source)
    return next((  #372 (line in Coconut source)
        found  #373 (line in Coconut source)
        for layer in layers  #374 (line in Coconut source)
        for found in [[extent for extent in reversed(layer.layerAppExtents) if clickedExtent(at, extent)],]  #375 (line in Coconut source)
        if found or _in_region(at, layer.layerExtentUpperLeft, layer.layerExtentSize)), [])  #376 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_clicked_extents)  #370 (line in Coconut source)


@_coconut_tco  #380 (line in Coconut source)
def clickedExtent(at: (_coconut.typing.Tuple[int, int]), extent: Extent[T.Any]) -> bool:  #380 (line in Coconut source)
    """clickedExtent :: (Int, Int) -> Extent n -> Bool"""  #381 (line in Coconut source)
    return _coconut_tail_call_of(_in_region)(at, extent.extentUpperLeft, extent.extentSize)  #382 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(clickedExtent)  #380 (line in Coconut source)


def _in_region(at: (_coconut.typing.Tuple[int, int]), corner: Location, size: (_coconut.typing.Tuple[int, int])) -> bool:  #385 (line in Coconut source)
    return 0 <= at[0] - corner.column < size[0] and 0 <= at[1] - corner.row < size[1]  #386 (line in Coconut source)


#: getRenderState :: EventM n s (RenderState n)
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_in_region)  #385 (line in Coconut source)


getRenderState: EventM[T.Any, T.Any, RenderState[T.Any]] = asksEvent(((lambda _coconut_obj: _coconut_obj.oldState) if TYPE_CHECKING else _coconut.operator.attrgetter("oldState")))  #390 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #390 (line in Coconut source)


_coconut_typevar_N_5 = _coconut.typing.TypeVar("_coconut_typevar_N_5", infer_variance=True)  #393 (line in Coconut source)

@_coconut_tco  #393 (line in Coconut source)
def invalidateCacheEntry(name: _coconut_typevar_N_5) -> EventM[_coconut_typevar_N_5, T.Any, Unit]:  #393 (line in Coconut source)
    """invalidateCacheEntry :: Ord n => n -> EventM n s () -- it's drawn again (see cached)"""  #394 (line in Coconut source)
    return _coconut_tail_call_of(modifyEventState)(lambda before: before._replace(  #395 (line in Coconut source)
        cacheInvalidateRequests=before.cacheInvalidateRequests | {InvalidateSingle(name)}))  #396 (line in Coconut source)


#: invalidateCache :: Ord n => EventM n s ()
if not TYPE_CHECKING: _coconut_lazy_annotate_def(invalidateCacheEntry)  #393 (line in Coconut source)


invalidateCache: EventM[T.Any, T.Any, Unit] = modifyEventState(lambda before: before._replace(  #401 (line in Coconut source)
    cacheInvalidateRequests=before.cacheInvalidateRequests | {InvalidateEntire()}))  #402 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #401 (line in Coconut source)


_coconut_typevar_N_6 = _coconut.typing.TypeVar("_coconut_typevar_N_6", infer_variance=True)  #406 (line in Coconut source)

@_coconut_tco  #406 (line in Coconut source)
def makeVisible(name: _coconut_typevar_N_6) -> EventM[_coconut_typevar_N_6, T.Any, Unit]:  #406 (line in Coconut source)
    """makeVisible :: Ord n => n -> EventM n s () -- scrolls to something that's clickable, or has an extent"""  #407 (line in Coconut source)
    return _coconut_tail_call_of(modifyEventState)(lambda before: before._replace(requestedVisibleNames=before.requestedVisibleNames | {name}))  #408 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(makeVisible)  #406 (line in Coconut source)


_coconut_typevar_N_7 = _coconut.typing.TypeVar("_coconut_typevar_N_7", infer_variance=True)  #411 (line in Coconut source)
if TYPE_CHECKING:  #411 (line in Coconut source)
    class _coconut_data_fields_ViewportScroll(_coconut.typing.Tuple['_coconut_typevar_N_7'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_N_7]):  #411 (line in Coconut source)
        __match_args__ = ('viewportName',)  #411 (line in Coconut source)
        def __new__(cls, viewportName: '_coconut_typevar_N_7'):  #411 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #411 (line in Coconut source)
        @_coconut.property  #411 (line in Coconut source)
        def viewportName(self) -> '_coconut_typevar_N_7':  #411 (line in Coconut source)
            raise _coconut.NotImplementedError()  #411 (line in Coconut source)
else:  #411 (line in Coconut source)
    class _coconut_data_fields_ViewportScroll(_coconut.typing.NamedTuple("ViewportScroll", [("viewportName", '_coconut_typevar_N_7')]), _coconut.typing.Generic[_coconut_typevar_N_7]):  #411 (line in Coconut source)
        __slots__ = ()  #411 (line in Coconut source)
class ViewportScroll(_coconut_data_fields_ViewportScroll[_coconut_typevar_N_7], _coconut.typing.Generic[_coconut_typevar_N_7]):  #411 (line in Coconut source)
    """
    data ViewportScroll n = ViewportScroll {viewportName :: n, hScrollPage, vScrollPage :: Direction -> EventM n s (),
        hScrollBy, vScrollBy, setTop, setLeft :: Int -> EventM n s (),
        hScrollToBeginning, hScrollToEnd, vScrollToBeginning, vScrollToEnd :: EventM n s ()}
    """  #416 (line in Coconut source)

    __slots__ = ()  #411 (line in Coconut source)
    _coconut_is_data = True  #411 (line in Coconut source)
    __match_args__ = ('viewportName',)  #411 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #411 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #411 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #411 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #411 (line in Coconut source)
    def __eq__(self, other):  #411 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #411 (line in Coconut source)
    def __hash__(self):  #411 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #411 (line in Coconut source)
    if not TYPE_CHECKING:  #411 (line in Coconut source)
        viewportName: _coconut_typevar_N_7  #411 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #411 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #411 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #411 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #411 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #411 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (viewportName,) = _coconut.data_field_getters(1)  #411 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #411 (line in Coconut source)

    @_coconut_tco  #418 (line in Coconut source)
    def _ask(self, request: ScrollRequest) -> EventM[_coconut_typevar_N_7, T.Any, Unit]:  #418 (line in Coconut source)
        return _coconut_tail_call_of(modifyEventState)(lambda before: before._replace(  #418 (line in Coconut source)
            esScrollRequests=((self.viewportName, request), *before.esScrollRequests)))  #419 (line in Coconut source)


    @_coconut_tco  #422 (line in Coconut source)
    def hScrollPage(self, way: Direction) -> EventM[_coconut_typevar_N_7, T.Any, Unit]:  #422 (line in Coconut source)
        return _coconut_tail_call_of(self._ask)(HScrollPage(way))  #422 (line in Coconut source)


    @_coconut_tco  #424 (line in Coconut source)
    def hScrollBy(self, columns: int) -> EventM[_coconut_typevar_N_7, T.Any, Unit]:  #424 (line in Coconut source)
        return _coconut_tail_call_of(self._ask)(HScrollBy(columns))  #424 (line in Coconut source)


    @_coconut_tco  #426 (line in Coconut source)
    def hScrollToBeginning(self) -> EventM[_coconut_typevar_N_7, T.Any, Unit]:  #426 (line in Coconut source)
        return _coconut_tail_call_of(self._ask)(HScrollToBeginning())  #426 (line in Coconut source)


    @_coconut_tco  #428 (line in Coconut source)
    def hScrollToEnd(self) -> EventM[_coconut_typevar_N_7, T.Any, Unit]:  #428 (line in Coconut source)
        return _coconut_tail_call_of(self._ask)(HScrollToEnd())  #428 (line in Coconut source)


    @_coconut_tco  #430 (line in Coconut source)
    def vScrollPage(self, way: Direction) -> EventM[_coconut_typevar_N_7, T.Any, Unit]:  #430 (line in Coconut source)
        return _coconut_tail_call_of(self._ask)(VScrollPage(way))  #430 (line in Coconut source)


    @_coconut_tco  #432 (line in Coconut source)
    def vScrollBy(self, rows: int) -> EventM[_coconut_typevar_N_7, T.Any, Unit]:  #432 (line in Coconut source)
        return _coconut_tail_call_of(self._ask)(VScrollBy(rows))  #432 (line in Coconut source)


    @_coconut_tco  #434 (line in Coconut source)
    def vScrollToBeginning(self) -> EventM[_coconut_typevar_N_7, T.Any, Unit]:  #434 (line in Coconut source)
        return _coconut_tail_call_of(self._ask)(VScrollToBeginning())  #434 (line in Coconut source)


    @_coconut_tco  #436 (line in Coconut source)
    def vScrollToEnd(self) -> EventM[_coconut_typevar_N_7, T.Any, Unit]:  #436 (line in Coconut source)
        return _coconut_tail_call_of(self._ask)(VScrollToEnd())  #436 (line in Coconut source)


    @_coconut_tco  #438 (line in Coconut source)
    def setTop(self, row: int) -> EventM[_coconut_typevar_N_7, T.Any, Unit]:  #438 (line in Coconut source)
        return _coconut_tail_call_of(self._ask)(SetTop(row))  #438 (line in Coconut source)


    @_coconut_tco  #440 (line in Coconut source)
    def setLeft(self, column: int) -> EventM[_coconut_typevar_N_7, T.Any, Unit]:  #440 (line in Coconut source)
        return _coconut_tail_call_of(self._ask)(SetLeft(column))  #440 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('viewportName',))  #440 (line in Coconut source)

_coconut_typevar_N_8 = _coconut.typing.TypeVar("_coconut_typevar_N_8", infer_variance=True)  #443 (line in Coconut source)

def viewportScroll(name: _coconut_typevar_N_8) -> ViewportScroll[_coconut_typevar_N_8]:  #443 (line in Coconut source)
    """viewportScroll :: n -> ViewportScroll n -- viewportScroll(name).vScrollBy(1)"""  #444 (line in Coconut source)
    return ViewportScroll(name)  #445 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(viewportScroll)  #443 (line in Coconut source)


__all__ = [  #448 (line in Coconut source)
    "renderFinal",  #449 (line in Coconut source)
    "renderWidget",  #450 (line in Coconut source)
    "neverShowCursor",  #451 (line in Coconut source)
    "showFirstCursor",  #452 (line in Coconut source)
    "showCursorNamed",  #453 (line in Coconut source)
    "halt",  #454 (line in Coconut source)
    "continueWithoutRedraw",  #455 (line in Coconut source)
    "resizeOrQuit",  #456 (line in Coconut source)
    "App",  #457 (line in Coconut source)
    "simpleApp",  #458 (line in Coconut source)
    "simpleMain",  #459 (line in Coconut source)
    "defaultMain",  #460 (line in Coconut source)
    "customMain",  #461 (line in Coconut source)
    "customMainWithDefaultVty",  #462 (line in Coconut source)
    "customMainWithVty",  #463 (line in Coconut source)
    "suspendAndResume",  #464 (line in Coconut source)
    "suspendAndResume_",  #465 (line in Coconut source)
    "getVtyHandle",  #466 (line in Coconut source)
    "setVtyMode",  #467 (line in Coconut source)
    "enableMouseEvents",  #468 (line in Coconut source)
    "disableMouseEvents",  #469 (line in Coconut source)
    "lookupViewport",  #470 (line in Coconut source)
    "lookupExtent",  #471 (line in Coconut source)
    "findClickedExtents",  #472 (line in Coconut source)
    "clickedExtent",  #473 (line in Coconut source)
    "getRenderState",  #474 (line in Coconut source)
    "invalidateCacheEntry",  #475 (line in Coconut source)
    "invalidateCache",  #476 (line in Coconut source)
    "makeVisible",  #477 (line in Coconut source)
    "ViewportScroll",  #478 (line in Coconut source)
    "viewportScroll"]  #479 (line in Coconut source)
