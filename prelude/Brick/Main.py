#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xb623b5da

# Compiled with Coconut version 3.4.0-post_dev38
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
    _coconut_header_info = ('3.4.0-post_dev38', '39', True)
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
from prelude.Brick.Types.Internal import AppEvent  #31 (line in Coconut source)
from prelude.Brick.Types.Internal import BrickEvent  #31 (line in Coconut source)
from prelude.Brick.Types.Internal import Continue  #31 (line in Coconut source)
from prelude.Brick.Types.Internal import ContinueWithoutRedraw  #31 (line in Coconut source)
from prelude.Brick.Types.Internal import CursorLocation  #31 (line in Coconut source)
from prelude.Brick.Types.Internal import Direction  #31 (line in Coconut source)
from prelude.Brick.Types.Internal import EventRO  #31 (line in Coconut source)
from prelude.Brick.Types.Internal import EventState  #31 (line in Coconut source)
from prelude.Brick.Types.Internal import Extent  #31 (line in Coconut source)
from prelude.Brick.Types.Internal import Halt  #31 (line in Coconut source)
from prelude.Brick.Types.Internal import HScrollBy  #31 (line in Coconut source)
from prelude.Brick.Types.Internal import HScrollPage  #31 (line in Coconut source)
from prelude.Brick.Types.Internal import HScrollToBeginning  #31 (line in Coconut source)
from prelude.Brick.Types.Internal import HScrollToEnd  #31 (line in Coconut source)
from prelude.Brick.Types.Internal import InvalidateEntire  #31 (line in Coconut source)
from prelude.Brick.Types.Internal import InvalidateSingle  #31 (line in Coconut source)
from prelude.Brick.Types.Internal import LayerExtents  #31 (line in Coconut source)
from prelude.Brick.Types.Internal import MouseDown  #31 (line in Coconut source)
from prelude.Brick.Types.Internal import MouseUp  #31 (line in Coconut source)
from prelude.Brick.Types.Internal import RenderState  #31 (line in Coconut source)
from prelude.Brick.Types.Internal import ScrollRequest  #31 (line in Coconut source)
from prelude.Brick.Types.Internal import SetLeft  #31 (line in Coconut source)
from prelude.Brick.Types.Internal import SetTop  #31 (line in Coconut source)
from prelude.Brick.Types.Internal import Viewport  #31 (line in Coconut source)
from prelude.Brick.Types.Internal import VScrollBy  #31 (line in Coconut source)
from prelude.Brick.Types.Internal import VScrollPage  #31 (line in Coconut source)
from prelude.Brick.Types.Internal import VScrollToBeginning  #31 (line in Coconut source)
from prelude.Brick.Types.Internal import VScrollToEnd  #31 (line in Coconut source)
from prelude.Brick.Types.Internal import VtyContext  #31 (line in Coconut source)
from prelude.Brick.Types.Internal import VtyEvent  #31 (line in Coconut source)
from prelude.Brick.Types.Internal import Widget  #31 (line in Coconut source)
from prelude.Brick.Widgets.Internal import renderFinal  # NOQA (re-exported)  #60 (line in Coconut source)
from prelude.Brick.Widgets.Internal import renderWidget  # NOQA (re-exported)  #60 (line in Coconut source)
from prelude.Control.Concurrent import forkIO  #61 (line in Coconut source)
from prelude.Control.Concurrent import killThread  #61 (line in Coconut source)
from prelude.Control.Exception import onException  #62 (line in Coconut source)
from prelude.Control.Monad import forever  #63 (line in Coconut source)
from prelude.Data.IORef import newIORef  #64 (line in Coconut source)
from prelude.Data.IORef import readIORef  #64 (line in Coconut source)
from prelude.Data.Maybe import fromMaybe  #65 (line in Coconut source)
from prelude.Graphics.Vty import Vty  #66 (line in Coconut source)
from prelude.Graphics.Vty.Attributes import defAttr  #67 (line in Coconut source)
from prelude.Graphics.Vty.Config import defaultConfig  #68 (line in Coconut source)
from prelude.Graphics.Vty.CrossPlatform import mkVty  #69 (line in Coconut source)
from prelude.Graphics.Vty.Input.Events import EvMouseDown  #70 (line in Coconut source)
from prelude.Graphics.Vty.Input.Events import EvMouseUp  #70 (line in Coconut source)
from prelude.Graphics.Vty.Input.Events import EvResize  #70 (line in Coconut source)
from prelude.Graphics.Vty.Input.Events import Event  #70 (line in Coconut source)
from prelude.Graphics.Vty.Output import Mode  #71 (line in Coconut source)
from prelude.Graphics.Vty.Output import Mouse  #71 (line in Coconut source)
from prelude.Graphics.Vty.Picture import AbsoluteCursor  #72 (line in Coconut source)
from prelude.Graphics.Vty.Picture import NoCursor  #72 (line in Coconut source)
from prelude.Graphics.Vty.Picture import PositionOnly  #72 (line in Coconut source)

if TYPE_CHECKING:  #74 (line in Coconut source)
    _Layers = _coconut.TypeAliasType("_Layers", 'T.Tuple[LayerExtents[T.Any], ...]')  # type: _coconut.typing.TypeAlias  #74 (line in Coconut source)
else:  #74 (line in Coconut source)
    _Layers = _coconut_type_alias('_Layers', 'T.Tuple[LayerExtents[T.Any], ...]', _coconut.globals())  #74 (line in Coconut source)



# What an application can choose:


def neverShowCursor(  #80 (line in Coconut source)
    state: T.Any,  #81 (line in Coconut source)
    cursors: _coconut.typing.Sequence[CursorLocation[T.Any]]  #82 (line in Coconut source)
    ) -> Maybe[CursorLocation[T.Any]]:  #83 (line in Coconut source)
    """neverShowCursor :: s -> [CursorLocation n] -> Maybe (CursorLocation n)"""  #84 (line in Coconut source)
    return nothing  #85 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(neverShowCursor)  #80 (line in Coconut source)


_coconut_typevar_N_0 = _coconut.typing.TypeVar("_coconut_typevar_N_0", infer_variance=True)  #88 (line in Coconut source)

@_coconut_tco  #88 (line in Coconut source)
def showFirstCursor(  #88 (line in Coconut source)
    state: T.Any,  #89 (line in Coconut source)
    cursors: _coconut.typing.Sequence[CursorLocation[_coconut_typevar_N_0]]  #90 (line in Coconut source)
    ) -> Maybe[CursorLocation[_coconut_typevar_N_0]]:  #91 (line in Coconut source)
    """showFirstCursor :: s -> [CursorLocation n] -> Maybe (CursorLocation n)"""  #92 (line in Coconut source)
    if cursors:  #93 (line in Coconut source)
        return _coconut_tail_call_of(Just)(cursors[0])  #93 (line in Coconut source)
    return nothing  #93 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(showFirstCursor)  #88 (line in Coconut source)


_coconut_typevar_N_1 = _coconut.typing.TypeVar("_coconut_typevar_N_1", infer_variance=True)  #96 (line in Coconut source)

def showCursorNamed(  #96 (line in Coconut source)
    name: _coconut_typevar_N_1,  #97 (line in Coconut source)
    cursors: _coconut.typing.Sequence[CursorLocation[_coconut_typevar_N_1]]  #98 (line in Coconut source)
    ) -> Maybe[CursorLocation[_coconut_typevar_N_1]]:  #99 (line in Coconut source)
    """showCursorNamed :: Eq n => n -> [CursorLocation n] -> Maybe (CursorLocation n)"""  #100 (line in Coconut source)
    return next(  #101 (line in Coconut source)
        (Just(cursor) for cursor in cursors if cursor.cursorLocationName == Just(name)),  #102 (line in Coconut source)
        nothing)  #103 (line in Coconut source)


#: halt :: EventM n s () -- the application is finished, once this event has been handled
if not TYPE_CHECKING: _coconut_lazy_annotate_def(showCursorNamed)  #96 (line in Coconut source)


halt: EventM[T.Any, T.Any, Unit] = modifyEventState(  #108 (line in Coconut source)
    lambda before: before._replace(nextAction=Halt()))  #109 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #108 (line in Coconut source)


#: continueWithoutRedraw :: EventM n s () -- when what's on the screen is still right
continueWithoutRedraw: EventM[T.Any, T.Any, Unit] = modifyEventState(  #114 (line in Coconut source)
    lambda before: before._replace(nextAction=ContinueWithoutRedraw()))  #115 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #114 (line in Coconut source)


@_coconut_tco  #119 (line in Coconut source)
def resizeOrQuit(event: BrickEvent[T.Any, T.Any]) -> EventM[T.Any, T.Any, Unit]:  #119 (line in Coconut source)
    """resizeOrQuit :: BrickEvent n e -> EventM n s () -- any event but a resize ends the application"""  #120 (line in Coconut source)
    if (isinstance)(event, VtyEvent) and (isinstance)(event.event, EvResize):  #123 (line in Coconut source)
        return _coconut_tail_call_of(pure)(())  #122 (line in Coconut source)
    return halt  #124 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(resizeOrQuit)  #119 (line in Coconut source)


_coconut_typevar_S_0 = _coconut.typing.TypeVar("_coconut_typevar_S_0", infer_variance=True)  #128 (line in Coconut source)
_coconut_typevar_E_0 = _coconut.typing.TypeVar("_coconut_typevar_E_0", infer_variance=True)  #128 (line in Coconut source)
_coconut_typevar_N_2 = _coconut.typing.TypeVar("_coconut_typevar_N_2", infer_variance=True)  #128 (line in Coconut source)
if TYPE_CHECKING:  #128 (line in Coconut source)
    class _coconut_data_fields_App(_coconut.typing.Tuple['_coconut.typing.Callable[[_coconut_typevar_S_0], _coconut.typing.Sequence[Widget[_coconut_typevar_N_2]]]', '_coconut.typing.Callable[[BrickEvent[_coconut_typevar_N_2, _coconut_typevar_E_0]], EventM[_coconut_typevar_N_2, _coconut_typevar_S_0, Unit]]', '_coconut.typing.Callable[[_coconut_typevar_S_0, T.List[CursorLocation[_coconut_typevar_N_2]]], Maybe[CursorLocation[_coconut_typevar_N_2]]]', 'EventM[_coconut_typevar_N_2, _coconut_typevar_S_0, Unit]', '_coconut.typing.Callable[[_coconut_typevar_S_0], AttrMap]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_S_0, _coconut_typevar_E_0, _coconut_typevar_N_2]):  #128 (line in Coconut source)
        __match_args__ = ('appDraw', 'appHandleEvent', 'appChooseCursor', 'appStartEvent', 'appAttrMap')  #128 (line in Coconut source)
        def __new__(cls,  #128 (line in Coconut source)
            appDraw: '_coconut.typing.Callable[[_coconut_typevar_S_0], _coconut.typing.Sequence[Widget[_coconut_typevar_N_2]]]',  #129 (line in Coconut source)
            appHandleEvent: '_coconut.typing.Callable[[BrickEvent[_coconut_typevar_N_2, _coconut_typevar_E_0]], EventM[_coconut_typevar_N_2, _coconut_typevar_S_0, Unit]]',  #130 (line in Coconut source)
            appChooseCursor: '_coconut.typing.Callable[[_coconut_typevar_S_0, T.List[CursorLocation[_coconut_typevar_N_2]]], Maybe[CursorLocation[_coconut_typevar_N_2]]]',  #131 (line in Coconut source)
            appStartEvent: 'EventM[_coconut_typevar_N_2, _coconut_typevar_S_0, Unit]',  #134 (line in Coconut source)
            appAttrMap: '_coconut.typing.Callable[[_coconut_typevar_S_0], AttrMap]'):  #135 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #128 (line in Coconut source)
        @_coconut.property  #128 (line in Coconut source)
        def appDraw(self) -> '_coconut.typing.Callable[[_coconut_typevar_S_0], _coconut.typing.Sequence[Widget[_coconut_typevar_N_2]]]':  #128 (line in Coconut source)
            raise _coconut.NotImplementedError()  #128 (line in Coconut source)
        @_coconut.property  #128 (line in Coconut source)
        def appHandleEvent(self) -> '_coconut.typing.Callable[[BrickEvent[_coconut_typevar_N_2, _coconut_typevar_E_0]], EventM[_coconut_typevar_N_2, _coconut_typevar_S_0, Unit]]':  #128 (line in Coconut source)
            raise _coconut.NotImplementedError()  #128 (line in Coconut source)
        @_coconut.property  #128 (line in Coconut source)
        def appChooseCursor(self) -> '_coconut.typing.Callable[[_coconut_typevar_S_0, T.List[CursorLocation[_coconut_typevar_N_2]]], Maybe[CursorLocation[_coconut_typevar_N_2]]]':  #128 (line in Coconut source)
            raise _coconut.NotImplementedError()  #128 (line in Coconut source)
        @_coconut.property  #128 (line in Coconut source)
        def appStartEvent(self) -> 'EventM[_coconut_typevar_N_2, _coconut_typevar_S_0, Unit]':  #128 (line in Coconut source)
            raise _coconut.NotImplementedError()  #128 (line in Coconut source)
        @_coconut.property  #128 (line in Coconut source)
        def appAttrMap(self) -> '_coconut.typing.Callable[[_coconut_typevar_S_0], AttrMap]':  #128 (line in Coconut source)
            raise _coconut.NotImplementedError()  #128 (line in Coconut source)
else:  #128 (line in Coconut source)
    class _coconut_data_fields_App(_coconut.typing.NamedTuple("App", [("appDraw", '_coconut.typing.Callable[[_coconut_typevar_S_0], _coconut.typing.Sequence[Widget[_coconut_typevar_N_2]]]'), ("appHandleEvent", '_coconut.typing.Callable[[BrickEvent[_coconut_typevar_N_2, _coconut_typevar_E_0]], EventM[_coconut_typevar_N_2, _coconut_typevar_S_0, Unit]]'), ("appChooseCursor", '_coconut.typing.Callable[[_coconut_typevar_S_0, T.List[CursorLocation[_coconut_typevar_N_2]]], Maybe[CursorLocation[_coconut_typevar_N_2]]]'), ("appStartEvent", 'EventM[_coconut_typevar_N_2, _coconut_typevar_S_0, Unit]'), ("appAttrMap", '_coconut.typing.Callable[[_coconut_typevar_S_0], AttrMap]')]), _coconut.typing.Generic[_coconut_typevar_S_0, _coconut_typevar_E_0, _coconut_typevar_N_2]):  #128 (line in Coconut source)
        __slots__ = ()  #128 (line in Coconut source)
class App(_coconut_data_fields_App[_coconut_typevar_S_0, _coconut_typevar_E_0, _coconut_typevar_N_2], _coconut.typing.Generic[_coconut_typevar_S_0, _coconut_typevar_E_0, _coconut_typevar_N_2]):  #128 (line in Coconut source)
    """
    data App s e n = App {appDraw :: s -> [Widget n],
        appChooseCursor :: s -> [CursorLocation n] -> Maybe (CursorLocation n),
        appHandleEvent :: BrickEvent n e -> EventM n s (), appStartEvent :: EventM n s (), appAttrMap :: s -> AttrMap}
    -- s is its state, e its own events (which come from a BChan), and n the
    --  names of its widgets; the first layer that's drawn is in front
    """  #143 (line in Coconut source)

    __slots__ = ()  #128 (line in Coconut source)
    _coconut_is_data = True  #128 (line in Coconut source)
    __match_args__ = ('appDraw', 'appHandleEvent', 'appChooseCursor', 'appStartEvent', 'appAttrMap')  #128 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #128 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #128 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #128 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #128 (line in Coconut source)
    def __eq__(self, other):  #128 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #128 (line in Coconut source)
    def __hash__(self):  #128 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #128 (line in Coconut source)
    if not TYPE_CHECKING:  #128 (line in Coconut source)
        appDraw: _coconut.typing.Callable[[_coconut_typevar_S_0], _coconut.typing.Sequence[Widget[_coconut_typevar_N_2]]]  #128 (line in Coconut source)
        appHandleEvent: _coconut.typing.Callable[[BrickEvent[_coconut_typevar_N_2, _coconut_typevar_E_0]], EventM[_coconut_typevar_N_2, _coconut_typevar_S_0, Unit]]  #128 (line in Coconut source)
        appChooseCursor: _coconut.typing.Callable[[_coconut_typevar_S_0, T.List[CursorLocation[_coconut_typevar_N_2]]], Maybe[CursorLocation[_coconut_typevar_N_2]]]  #128 (line in Coconut source)
        appStartEvent: EventM[_coconut_typevar_N_2, _coconut_typevar_S_0, Unit]  #128 (line in Coconut source)
        appAttrMap: _coconut.typing.Callable[[_coconut_typevar_S_0], AttrMap]  #128 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #128 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #128 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #128 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #128 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (appDraw, appHandleEvent, appChooseCursor, appStartEvent, appAttrMap,) = _coconut.data_field_getters(5)  #128 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #128 (line in Coconut source)
    def __new__(cls,  #128 (line in Coconut source)
        appDraw: _coconut.typing.Callable[[_coconut_typevar_S_0], _coconut.typing.Sequence[Widget[_coconut_typevar_N_2]]],  #129 (line in Coconut source)
        appHandleEvent: _coconut.typing.Callable[[BrickEvent[_coconut_typevar_N_2, _coconut_typevar_E_0]], EventM[_coconut_typevar_N_2, _coconut_typevar_S_0, Unit]]=resizeOrQuit,  #130 (line in Coconut source)
        appChooseCursor: _coconut.typing.Callable[[_coconut_typevar_S_0, T.List[CursorLocation[_coconut_typevar_N_2]]], Maybe[  #131 (line in Coconut source)
            CursorLocation[_coconut_typevar_N_2]]  #132 (line in Coconut source)
        ]=neverShowCursor,  #133 (line in Coconut source)
        appStartEvent: EventM[_coconut_typevar_N_2, _coconut_typevar_S_0, Unit]=pure(()),  #134 (line in Coconut source)
        appAttrMap: _coconut.typing.Callable[[_coconut_typevar_S_0], AttrMap]=const(attrMap(defAttr, []))):  #135 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (appDraw, appHandleEvent, appChooseCursor, appStartEvent, appAttrMap))  #128 (line in Coconut source)
    if not TYPE_CHECKING:  #128 (line in Coconut source)
        _coconut_data_defaults = {1: __new__.__defaults__[0], 2: __new__.__defaults__[1], 3: __new__.__defaults__[2], 4: __new__.__defaults__[3]}  #128 (line in Coconut source)
        _field_defaults = {"appHandleEvent": __new__.__defaults__[0], "appChooseCursor": __new__.__defaults__[1], "appStartEvent": __new__.__defaults__[2], "appAttrMap": __new__.__defaults__[3]}  #128 (line in Coconut source)

    def __repr__(self) -> str:  #145 (line in Coconut source)
        return "<App>"  #145 (line in Coconut source)


# Running one:



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('appDraw', 'appHandleEvent', 'appChooseCursor', 'appStartEvent', 'appAttrMap'))  #145 (line in Coconut source)

def simpleApp(widget: Widget[T.Any]) -> App[T.Any, T.Any, T.Any]:  #151 (line in Coconut source)
    """simpleApp :: Widget n -> App s e n -- shows it until there's an event"""  #152 (line in Coconut source)
    return App(appDraw=const([widget,]))  #153 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(simpleApp)  #151 (line in Coconut source)


@_coconut_tco  #156 (line in Coconut source)
def simpleMain(widget: Widget[T.Any]) -> IO[Unit]:  #156 (line in Coconut source)
    """simpleMain :: Ord n => Widget n -> IO ()"""  #157 (line in Coconut source)
    return _coconut_tail_call_of(defaultMain)(simpleApp(widget), ())  #158 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(simpleMain)  #156 (line in Coconut source)


_coconut_typevar_S_1 = _coconut.typing.TypeVar("_coconut_typevar_S_1", infer_variance=True)  #161 (line in Coconut source)

@do  #161 (line in Coconut source)
async def defaultMain(app: App[_coconut_typevar_S_1, T.Any, T.Any], state: _coconut_typevar_S_1) -> IO[_coconut_typevar_S_1]:  #162 (line in Coconut source)
    """defaultMain :: Ord n => App s e n -> s -> IO s -- gives the state that it ended with"""  #163 (line in Coconut source)
    return customMain(nothing, nothing, app, state)  #164 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(defaultMain)  #161 (line in Coconut source)


_coconut_typevar_S_2 = _coconut.typing.TypeVar("_coconut_typevar_S_2", infer_variance=True)  #167 (line in Coconut source)
_coconut_typevar_E_1 = _coconut.typing.TypeVar("_coconut_typevar_E_1", infer_variance=True)  #167 (line in Coconut source)

@do  #167 (line in Coconut source)
async def customMain(  #168 (line in Coconut source)
    build: Maybe[IO[Vty]],  #169 (line in Coconut source)
    events: Maybe[BChan[_coconut_typevar_E_1]],  #170 (line in Coconut source)
    app: App[_coconut_typevar_S_2, _coconut_typevar_E_1, T.Any],  #171 (line in Coconut source)
    state:  #172 (line in Coconut source)
    _coconut_typevar_S_2) -> IO[_coconut_typevar_S_2]:  #173 (line in Coconut source)
    """
    customMain :: Ord n => Maybe (IO Vty) -> Maybe (BChan e) -> App s e n -> s -> IO s
    -- with its own events, or something other than mkVty(defaultConfig)
    """  #177 (line in Coconut source)
    builder = fromMaybe(mkVty(defaultConfig), build)  #178 (line in Coconut source)
    vty = await builder  #179 (line in Coconut source)
    final, last_vty = await (  #180 (line in Coconut source)
        (onException)(  #182 (line in Coconut source)
        customMainWithVty(vty, builder, events, app, state),  #181 (line in Coconut source)
        vty.inputIface.restoreInputState))  #182 (line in Coconut source)
    await last_vty.shutdown  #184 (line in Coconut source)
    return pure(final)  #185 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(customMain)  #167 (line in Coconut source)


_coconut_typevar_S_3 = _coconut.typing.TypeVar("_coconut_typevar_S_3", infer_variance=True)  #188 (line in Coconut source)
_coconut_typevar_E_2 = _coconut.typing.TypeVar("_coconut_typevar_E_2", infer_variance=True)  #188 (line in Coconut source)

@_coconut_tco  #188 (line in Coconut source)
def customMainWithDefaultVty(  #188 (line in Coconut source)
    events: Maybe[BChan[_coconut_typevar_E_2]], app: App[_coconut_typevar_S_3, _coconut_typevar_E_2, T.Any], state:  #189 (line in Coconut source)
    _coconut_typevar_S_3) -> IO[(_coconut.typing.Tuple[_coconut_typevar_S_3, Vty])]:  #190 (line in Coconut source)
    """customMainWithDefaultVty :: Ord n => Maybe (BChan e) -> App s e n -> s -> IO (s, Vty)"""  #191 (line in Coconut source)
    _coconut_where_builder_0 = mkVty(defaultConfig)  #193 (line in Coconut source)


    return _coconut_tail_call_of(_coconut_where_builder_0.__bind__)(lambda vty: customMainWithVty(vty, _coconut_where_builder_0, events, app, state))  #192 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(customMainWithDefaultVty)  #188 (line in Coconut source)


_coconut_typevar_S_4 = _coconut.typing.TypeVar("_coconut_typevar_S_4", infer_variance=True)  #196 (line in Coconut source)
_coconut_typevar_E_3 = _coconut.typing.TypeVar("_coconut_typevar_E_3", infer_variance=True)  #196 (line in Coconut source)

@do  #196 (line in Coconut source)
async def customMainWithVty(  #197 (line in Coconut source)
    vty: Vty, builder: IO[Vty], events: Maybe[BChan[_coconut_typevar_E_3]], app: App[_coconut_typevar_S_4, _coconut_typevar_E_3, T.Any], state:  #198 (line in Coconut source)
    _coconut_typevar_S_4) -> IO[(_coconut.typing.Tuple[_coconut_typevar_S_4, Vty])]:  #199 (line in Coconut source)
    """
    customMainWithVty :: Ord n => Vty -> IO Vty -> Maybe (BChan e) -> App s e n -> s -> IO (s, Vty)
    -- the Vty that it ends with (which is another one after
    --  suspendAndResume) isn't shut down
    """  #204 (line in Coconut source)
    own_events: BChan[BrickEvent[T.Any, _coconut_typevar_E_3]] = await newBChan(20)  #205 (line in Coconut source)
    context = await _new_context(  #206 (line in Coconut source)
        builder, vty, lambda event: writeBChan(own_events, VtyEvent(event)))  #207 (line in Coconut source)
    _coconut_case_match_to_0 = events  #209 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #210 (line in Coconut source)
    if TYPE_CHECKING:  #210 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #210 (line in Coconut source)
        _coconut_match_set_name_channel = _coconut_sentinel  #210 (line in Coconut source)
        channel = _coconut_sentinel  #210 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, Just):  #210 (line in Coconut source)
        _coconut_match_temp_0 = _coconut_match_fields(_coconut_case_match_to_0, Just, 'Just', 1)  # type: _coconut_matched_fields  #210 (line in Coconut source)
        if _coconut_match_temp_0 is not None:  #210 (line in Coconut source)
            _coconut_match_set_name_channel = _coconut_match_temp_0[0]  #210 (line in Coconut source)
            _coconut_case_match_check_0 = True  #210 (line in Coconut source)
    if _coconut_case_match_check_0:  #210 (line in Coconut source)
        channel = _coconut_match_set_name_channel  #210 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #210 (line in Coconut source)
        if TYPE_CHECKING:  #210 (line in Coconut source)
            try: assert _coconut.isinstance(events, Just)  #210 (line in Coconut source)
            finally: pass  #210 (line in Coconut source)
        read_event = readBChan2(own_events, channel).__fmap__(_either_event)  #210 (line in Coconut source)
    else:  #211 (line in Coconut source)
        if TYPE_CHECKING:  #211 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #211 (line in Coconut source)
            try: assert not _coconut.isinstance(events, _coconut.unhandled_data_type(Just, 1)[0] or Just)  #211 (line in Coconut source)
            finally: pass  #211 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Nothing):  #211 (line in Coconut source)
            _coconut_match_temp_1 = _coconut_match_fields(_coconut_case_match_to_0, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #211 (line in Coconut source)
            if _coconut_match_temp_1 is not None:  #211 (line in Coconut source)
                _coconut_case_match_check_0 = True  #211 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #211 (line in Coconut source)
            if TYPE_CHECKING:  #211 (line in Coconut source)
                try: assert _coconut.isinstance(events, Nothing)  #211 (line in Coconut source)
                finally: pass  #211 (line in Coconut source)
            read_event = readBChan(own_events)  #211 (line in Coconut source)
        else:  #209 (line in Coconut source)
            if TYPE_CHECKING:  #209 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #209 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Just, 1)[0] or Just) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #209 (line in Coconut source)
                    _coconut.match_already_handled()  #209 (line in Coconut source)
                else:  #209 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_case_match_to_0)  #209 (line in Coconut source)
                    _coconut.match_unhandled(_coconut_case_match_to_0)  #209 (line in Coconut source)

            if _coconut_case_match_check_0 is False:  #209 (line in Coconut source)
                raise _coconut_MatchError('read_event = match events:', _coconut_case_match_to_0)  #209 (line in Coconut source)

    return (onException)(_run_from_start(app, read_event, context, state), _shut_down(  #212 (line in Coconut source)
        context))  #213 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(customMainWithVty)  #196 (line in Coconut source)


@_coconut_tco  #217 (line in Coconut source)
def _either_event(event: Either[T.Any, T.Any]) -> BrickEvent[T.Any, T.Any]:  #217 (line in Coconut source)
    _coconut_case_match_to_1 = event  #218 (line in Coconut source)
    _coconut_case_match_check_1 = False  # type: _coconut.bool  #219 (line in Coconut source)
    if TYPE_CHECKING:  #219 (line in Coconut source)
        _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #219 (line in Coconut source)
        _coconut_match_set_name_own = _coconut_sentinel  #219 (line in Coconut source)
        own = _coconut_sentinel  #219 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_1, Left):  #219 (line in Coconut source)
        _coconut_match_temp_2 = _coconut_match_fields(_coconut_case_match_to_1, Left, 'Left', 1)  # type: _coconut_matched_fields  #219 (line in Coconut source)
        if _coconut_match_temp_2 is not None:  #219 (line in Coconut source)
            _coconut_match_set_name_own = _coconut_match_temp_2[0]  #219 (line in Coconut source)
            _coconut_case_match_check_1 = True  #219 (line in Coconut source)
    if _coconut_case_match_check_1:  #219 (line in Coconut source)
        own = _coconut_match_set_name_own  #219 (line in Coconut source)
    if _coconut_case_match_check_1 is True:  #219 (line in Coconut source)
        return own  #219 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #220 (line in Coconut source)
        if TYPE_CHECKING:  #220 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #220 (line in Coconut source)
            _coconut_match_set_name_from_app = _coconut_sentinel  #220 (line in Coconut source)
            from_app = _coconut_sentinel  #220 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, Right):  #220 (line in Coconut source)
            _coconut_match_temp_3 = _coconut_match_fields(_coconut_case_match_to_1, Right, 'Right', 1)  # type: _coconut_matched_fields  #220 (line in Coconut source)
            if _coconut_match_temp_3 is not None:  #220 (line in Coconut source)
                _coconut_match_set_name_from_app = _coconut_match_temp_3[0]  #220 (line in Coconut source)
                _coconut_case_match_check_1 = True  #220 (line in Coconut source)
        if _coconut_case_match_check_1:  #220 (line in Coconut source)
            from_app = _coconut_match_set_name_from_app  #220 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #220 (line in Coconut source)
            return _coconut_tail_call_of(AppEvent)(from_app)  #220 (line in Coconut source)


    if _coconut_case_match_check_1 is False:  #218 (line in Coconut source)
        if TYPE_CHECKING:  #218 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #218 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_1, _coconut.unhandled_data_type(Left, 1)[0] or Left) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.unhandled_data_type(Right, 1)[0] or Right):  #218 (line in Coconut source)
                _coconut.match_already_handled()  #218 (line in Coconut source)
            else:  #218 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_1)  #218 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_1)  #218 (line in Coconut source)

    raise _coconut_MatchError('match event:', _coconut_case_match_to_1)  #218 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_either_event)  #217 (line in Coconut source)


_coconut_typevar_S_5 = _coconut.typing.TypeVar("_coconut_typevar_S_5", infer_variance=True)  #223 (line in Coconut source)

@do  #223 (line in Coconut source)
async def _run_from_start(  #224 (line in Coconut source)
    app: App[_coconut_typevar_S_5, T.Any, T.Any], read_event: IO[BrickEvent[T.Any, T.Any]], context: VtyContext, state:  #225 (line in Coconut source)
    _coconut_typevar_S_5) -> IO[(_coconut.typing.Tuple[_coconut_typevar_S_5, Vty])]:  #226 (line in Coconut source)
    nothing_drawn: RenderState[T.Any] = RenderState()  #227 (line in Coconut source)
    started, asked = await _handle(app.appStartEvent, context, nothing_drawn, (), state)  #228 (line in Coconut source)
    final, last_context = await _loop(  #229 (line in Coconut source)
        app,  #230 (line in Coconut source)
        read_event,  #231 (line in Coconut source)
        _carried_on(asked, nothing_drawn), (),  #232 (line in Coconut source)
        True,  #234 (line in Coconut source)
        asked.vtyContext,  #235 (line in Coconut source)
        started)  #236 (line in Coconut source)
    await killThread(last_context.vtyContextThread)  #238 (line in Coconut source)
    return pure((final, last_context.vtyContextHandle))  #239 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_run_from_start)  #223 (line in Coconut source)


_coconut_typevar_S_6 = _coconut.typing.TypeVar("_coconut_typevar_S_6", infer_variance=True)  #242 (line in Coconut source)

@do  #242 (line in Coconut source)
async def _loop(  #243 (line in Coconut source)
    app: App[_coconut_typevar_S_6, T.Any, T.Any],  #244 (line in Coconut source)
    read_event: IO[BrickEvent[T.Any, T.Any]],  #245 (line in Coconut source)
    drawn: RenderState[T.Any],  #246 (line in Coconut source)
    layers: _Layers,  #247 (line in Coconut source)
    redraw: bool,  #248 (line in Coconut source)
    context: VtyContext,  #249 (line in Coconut source)
    state:  #250 (line in Coconut source)
    _coconut_typevar_S_6) -> IO[(_coconut.typing.Tuple[_coconut_typevar_S_6, VtyContext])]:  #251 (line in Coconut source)
    """Draws, and handles an event, until one ends it."""  #252 (line in Coconut source)
    first, first_layers = (  #253 (line in Coconut source)
        (await _draw(context, app, state, drawn)) if redraw else (drawn, layers))  #254 (line in Coconut source)
    event: BrickEvent[T.Any, T.Any] = await read_event  #256 (line in Coconut source)
# (what's on the screen has to be right for the event to be handled)
    now, now_layers = (await _draw(context, app, state, first)) if (  #258 (line in Coconut source)
        (isinstance)(event, VtyEvent) and (isinstance)(event.event, EvResize)  #259 (line in Coconut source)
        ) else (first, first_layers)  #260 (line in Coconut source)
    after, asked = await _handle(  #261 (line in Coconut source)
        app.appHandleEvent(_clicked(now, now_layers, event)),  #262 (line in Coconut source)
        context,  #263 (line in Coconut source)
        now,  #264 (line in Coconut source)
        now_layers,  #265 (line in Coconut source)
        state)  #266 (line in Coconut source)
    if asked.nextAction == Halt():  #268 (line in Coconut source)
        return pure((after, asked.vtyContext))  #269 (line in Coconut source)
    return _loop(  #270 (line in Coconut source)
        app,  #271 (line in Coconut source)
        read_event,  #272 (line in Coconut source)
        _carried_on(asked, now),  #273 (line in Coconut source)
        now_layers,  #274 (line in Coconut source)
        asked.nextAction == Continue(),  #275 (line in Coconut source)
        asked.vtyContext,  #276 (line in Coconut source)
        after)  #277 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_loop)  #242 (line in Coconut source)


_coconut_typevar_S_7 = _coconut.typing.TypeVar("_coconut_typevar_S_7", infer_variance=True)  #281 (line in Coconut source)

@do  #281 (line in Coconut source)
async def _handle(  #282 (line in Coconut source)
    action: EventM[T.Any, _coconut_typevar_S_7, Unit], context: VtyContext, drawn: RenderState[T.Any], layers: _Layers, state:  #283 (line in Coconut source)
    _coconut_typevar_S_7) -> IO[(_coconut.typing.Tuple[_coconut_typevar_S_7, EventState[T.Any]])]:  #284 (line in Coconut source)
    """The state after an event, and what else it asked for."""  #285 (line in Coconut source)
    asked = await newIORef(EventState(context))  #286 (line in Coconut source)
    _, after = await runEventM(  #287 (line in Coconut source)
        action, EventRO(drawn.viewportMap, layers, drawn, asked), state)  #288 (line in Coconut source)
    return readIORef(asked).__fmap__(lambda final: (after, final))  #290 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_handle)  #281 (line in Coconut source)


@_coconut_tco  #293 (line in Coconut source)
def _carried_on(  #293 (line in Coconut source)
    asked: EventState[T.Any],  #294 (line in Coconut source)
    drawn: RenderState[T.Any]  #295 (line in Coconut source)
    ) -> RenderState[T.Any]:  #296 (line in Coconut source)
    """What the next frame needs, from an event and the frame before it."""  #297 (line in Coconut source)
    return _coconut_tail_call_of(drawn._replace)(  #298 (line in Coconut source)
        rsScrollRequests=asked.esScrollRequests,  #299 (line in Coconut source)
        requestedVisibleNames=asked.requestedVisibleNames,  #300 (line in Coconut source)
        renderCache=frozendict() if InvalidateEntire() in asked.cacheInvalidateRequests else frozendict(  #301 (line in Coconut source)
            ((name, entry)  #302 (line in Coconut source)
            for name, entry in drawn.renderCache.items()  #303 (line in Coconut source)
            if InvalidateSingle(name) not in asked.cacheInvalidateRequests))  #304 (line in Coconut source)
        if asked.cacheInvalidateRequests else drawn.renderCache)  #305 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_carried_on)  #293 (line in Coconut source)


_coconut_typevar_S_8 = _coconut.typing.TypeVar("_coconut_typevar_S_8", infer_variance=True)  #309 (line in Coconut source)

@do  #309 (line in Coconut source)
async def _draw(  #310 (line in Coconut source)
    context: VtyContext, app: App[_coconut_typevar_S_8, T.Any, T.Any], state: _coconut_typevar_S_8, drawn: RenderState[T.Any]  #311 (line in Coconut source)
    ) -> IO[(_coconut.typing.Tuple[RenderState[T.Any], _Layers])]:  #312 (line in Coconut source)
    vty = context.vtyContextHandle  #313 (line in Coconut source)
    region = await vty.outputIface.displayBounds  #314 (line in Coconut source)
    after, picture, cursor, layers = renderFinal(  #315 (line in Coconut source)
        app.appAttrMap(state),  #316 (line in Coconut source)
        app.appDraw(state),  #317 (line in Coconut source)
        region,  #318 (line in Coconut source)
        _coconut_partial(app.appChooseCursor, state),  #319 (line in Coconut source)
        drawn)  #320 (line in Coconut source)
    _coconut_case_match_to_2 = cursor  #322 (line in Coconut source)
    _coconut_case_match_check_2 = False  # type: _coconut.bool  #323 (line in Coconut source)
    if TYPE_CHECKING:  #323 (line in Coconut source)
        _coconut_case_match_to_2_orig = _coconut_case_match_to_2  #323 (line in Coconut source)
        _coconut_match_set_name_column = _coconut_sentinel  #323 (line in Coconut source)
        _coconut_match_set_name_row = _coconut_sentinel  #323 (line in Coconut source)
        column = _coconut_sentinel  #323 (line in Coconut source)
        row = _coconut_sentinel  #323 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_2, Just):  #323 (line in Coconut source)
        _coconut_match_temp_4 = _coconut_match_fields(_coconut_case_match_to_2, Just, 'Just', 1)  # type: _coconut_matched_fields  #323 (line in Coconut source)
        if _coconut_match_temp_4 is not None:  #323 (line in Coconut source)
            _coconut_match_temp_5 = _coconut_match_temp_4[0]  #323 (line in Coconut source)
            if _coconut.isinstance(_coconut_match_temp_5, CursorLocation):  #323 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_fields(_coconut_match_temp_5, CursorLocation, 'CursorLocation', 3)  # type: _coconut_matched_fields  #323 (line in Coconut source)
                if (_coconut_match_temp_6 is not None) and (_coconut_match_temp_6[2] is True):  #323 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_temp_6[0]  #323 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_7, Location):  #323 (line in Coconut source)
                        _coconut_match_temp_8 = _coconut_match_fields(_coconut_match_temp_7, Location, 'Location', 2)  # type: _coconut_matched_fields  #323 (line in Coconut source)
                        if _coconut_match_temp_8 is not None:  #323 (line in Coconut source)
                            _coconut_match_set_name_column = _coconut_match_temp_8[0]  #323 (line in Coconut source)
                            _coconut_match_set_name_row = _coconut_match_temp_8[1]  #323 (line in Coconut source)
                            _coconut_case_match_check_2 = True  #323 (line in Coconut source)
    if _coconut_case_match_check_2:  #323 (line in Coconut source)
        column = _coconut_match_set_name_column  #323 (line in Coconut source)
        row = _coconut_match_set_name_row  #323 (line in Coconut source)
    if _coconut_case_match_check_2 is True:  #323 (line in Coconut source)
        if TYPE_CHECKING:  #323 (line in Coconut source)
            try: assert _coconut.isinstance(cursor, Just)  #323 (line in Coconut source)
            finally: pass  #323 (line in Coconut source)
        shown = AbsoluteCursor(column, row)  #323 (line in Coconut source)
    else:  #324 (line in Coconut source)
        if TYPE_CHECKING:  #324 (line in Coconut source)
            _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #324 (line in Coconut source)
            _coconut_match_set_name_column = _coconut_sentinel  #324 (line in Coconut source)
            _coconut_match_set_name_row = _coconut_sentinel  #324 (line in Coconut source)
            column = _coconut_sentinel  #324 (line in Coconut source)
            row = _coconut_sentinel  #324 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_2, Just):  #324 (line in Coconut source)
            _coconut_match_temp_9 = _coconut_match_fields(_coconut_case_match_to_2, Just, 'Just', 1)  # type: _coconut_matched_fields  #324 (line in Coconut source)
            if _coconut_match_temp_9 is not None:  #324 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_temp_9[0]  #324 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_10, CursorLocation):  #324 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut_match_fields(_coconut_match_temp_10, CursorLocation, 'CursorLocation', 3)  # type: _coconut_matched_fields  #324 (line in Coconut source)
                    if _coconut_match_temp_11 is not None:  #324 (line in Coconut source)
                        _coconut_match_temp_12 = _coconut_match_temp_11[0]  #324 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_12, Location):  #324 (line in Coconut source)
                            _coconut_match_temp_13 = _coconut_match_fields(_coconut_match_temp_12, Location, 'Location', 2)  # type: _coconut_matched_fields  #324 (line in Coconut source)
                            if _coconut_match_temp_13 is not None:  #324 (line in Coconut source)
                                _coconut_match_set_name_column = _coconut_match_temp_13[0]  #324 (line in Coconut source)
                                _coconut_match_set_name_row = _coconut_match_temp_13[1]  #324 (line in Coconut source)
                                _coconut_case_match_check_2 = True  #324 (line in Coconut source)
        if _coconut_case_match_check_2:  #324 (line in Coconut source)
            column = _coconut_match_set_name_column  #324 (line in Coconut source)
            row = _coconut_match_set_name_row  #324 (line in Coconut source)
        if _coconut_case_match_check_2 is True:  #324 (line in Coconut source)
            if TYPE_CHECKING:  #324 (line in Coconut source)
                try: assert _coconut.isinstance(cursor, Just)  #324 (line in Coconut source)
                finally: pass  #324 (line in Coconut source)
            shown = PositionOnly(True, column, row)  #324 (line in Coconut source)
        else:  #325 (line in Coconut source)
            if TYPE_CHECKING:  #325 (line in Coconut source)
                _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #325 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_2, Nothing):  #325 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_fields(_coconut_case_match_to_2, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #325 (line in Coconut source)
                if _coconut_match_temp_14 is not None:  #325 (line in Coconut source)
                    _coconut_case_match_check_2 = True  #325 (line in Coconut source)
            if _coconut_case_match_check_2 is True:  #325 (line in Coconut source)
                if TYPE_CHECKING:  #325 (line in Coconut source)
                    try: assert _coconut.isinstance(cursor, Nothing)  #325 (line in Coconut source)
                    finally: pass  #325 (line in Coconut source)
                shown = NoCursor()  #325 (line in Coconut source)
            else:  #322 (line in Coconut source)
                if TYPE_CHECKING:  #322 (line in Coconut source)
                    _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #322 (line in Coconut source)
                    if _coconut.isinstance(_coconut_case_match_to_2, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #322 (line in Coconut source)
                        _coconut.match_already_handled()  #322 (line in Coconut source)
                    elif _coconut.isinstance(_coconut_case_match_to_2, _coconut.unhandled_data_type(Just, 1)[0] or Just):  #322 (line in Coconut source)
                        _coconut.match_unhandled(_coconut_case_match_to_2)  #322 (line in Coconut source)
                        _coconut_exhaustiveness_field_0 = _coconut.fields_of(Just)(_coconut_case_match_to_2)[0]  #322 (line in Coconut source)
                        if _coconut.isinstance(_coconut_exhaustiveness_field_0, _coconut.unhandled_data_type(CursorLocation, 3)[0] or CursorLocation):  #322 (line in Coconut source)
                            _coconut_exhaustiveness_field_1 = _coconut.fields_of(CursorLocation)(_coconut_exhaustiveness_field_0)[0]  #322 (line in Coconut source)
                            _coconut_exhaustiveness_field_2 = _coconut.fields_of(CursorLocation)(_coconut_exhaustiveness_field_0)[2]  #322 (line in Coconut source)
                            if _coconut.isinstance(_coconut_exhaustiveness_field_1, _coconut.unhandled_data_type(Location, 2)[0] or Location):  #322 (line in Coconut source)
                                _coconut.match_already_handled()  #322 (line in Coconut source)
                            else:  #322 (line in Coconut source)
                                _coconut.match_must_be_total(_coconut_exhaustiveness_field_1)  #322 (line in Coconut source)
                                _coconut.match_unhandled(_coconut_exhaustiveness_field_1)  #322 (line in Coconut source)
                        else:  #322 (line in Coconut source)
                            _coconut.match_must_be_total(_coconut_exhaustiveness_field_0)  #322 (line in Coconut source)
                            _coconut.match_unhandled(_coconut_exhaustiveness_field_0)  #322 (line in Coconut source)
                    else:  #322 (line in Coconut source)
                        _coconut.match_must_be_total(_coconut_case_match_to_2)  #322 (line in Coconut source)
                        _coconut.match_unhandled(_coconut_case_match_to_2)  #322 (line in Coconut source)

                if _coconut_case_match_check_2 is False:  #322 (line in Coconut source)
                    raise _coconut_MatchError('shown = match cursor:', _coconut_case_match_to_2)  #322 (line in Coconut source)

    await vty.update(picture._replace(picCursor=shown))  #326 (line in Coconut source)
# (they've been done now)
    return pure(  #328 (line in Coconut source)
        (after._replace(rsScrollRequests=(), requestedVisibleNames=frozenset()), layers))  #329 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_draw)  #309 (line in Coconut source)


@_coconut_tco  #333 (line in Coconut source)
def _clicked(  #333 (line in Coconut source)
    drawn: RenderState[T.Any],  #334 (line in Coconut source)
    layers: _Layers,  #335 (line in Coconut source)
    event: BrickEvent[T.Any, T.Any]  #336 (line in Coconut source)
    ) -> BrickEvent[T.Any, T.Any]:  #337 (line in Coconut source)
    """If it's a click on something that's clickable, says so."""  #338 (line in Coconut source)
    _coconut_case_match_to_3 = event  #339 (line in Coconut source)
    _coconut_case_match_check_3 = False  # type: _coconut.bool  #340 (line in Coconut source)
    if TYPE_CHECKING:  #340 (line in Coconut source)
        _coconut_case_match_to_3_orig = _coconut_case_match_to_3  #340 (line in Coconut source)
        _coconut_match_set_name_column = _coconut_sentinel  #340 (line in Coconut source)
        _coconut_match_set_name_row = _coconut_sentinel  #340 (line in Coconut source)
        _coconut_match_set_name_button = _coconut_sentinel  #340 (line in Coconut source)
        _coconut_match_set_name_modifiers = _coconut_sentinel  #340 (line in Coconut source)
        column = _coconut_sentinel  #340 (line in Coconut source)
        row = _coconut_sentinel  #340 (line in Coconut source)
        button = _coconut_sentinel  #340 (line in Coconut source)
        modifiers = _coconut_sentinel  #340 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_3, VtyEvent):  #340 (line in Coconut source)
        _coconut_match_temp_15 = _coconut_match_fields(_coconut_case_match_to_3, VtyEvent, 'VtyEvent', 1)  # type: _coconut_matched_fields  #340 (line in Coconut source)
        if _coconut_match_temp_15 is not None:  #340 (line in Coconut source)
            _coconut_match_temp_16 = _coconut_match_temp_15[0]  #340 (line in Coconut source)
            if _coconut.isinstance(_coconut_match_temp_16, EvMouseDown):  #340 (line in Coconut source)
                _coconut_match_temp_17 = _coconut_match_fields(_coconut_match_temp_16, EvMouseDown, 'EvMouseDown', 4)  # type: _coconut_matched_fields  #340 (line in Coconut source)
                if _coconut_match_temp_17 is not None:  #340 (line in Coconut source)
                    _coconut_match_set_name_column = _coconut_match_temp_17[0]  #340 (line in Coconut source)
                    _coconut_match_set_name_row = _coconut_match_temp_17[1]  #340 (line in Coconut source)
                    _coconut_match_set_name_button = _coconut_match_temp_17[2]  #340 (line in Coconut source)
                    _coconut_match_set_name_modifiers = _coconut_match_temp_17[3]  #340 (line in Coconut source)
                    _coconut_case_match_check_3 = True  #340 (line in Coconut source)
    if _coconut_case_match_check_3:  #340 (line in Coconut source)
        column = _coconut_match_set_name_column  #340 (line in Coconut source)
        row = _coconut_match_set_name_row  #340 (line in Coconut source)
        button = _coconut_match_set_name_button  #340 (line in Coconut source)
        modifiers = _coconut_match_set_name_modifiers  #340 (line in Coconut source)
    if _coconut_case_match_check_3 is True:  #340 (line in Coconut source)
        if TYPE_CHECKING:  #340 (line in Coconut source)
            try: assert _coconut.isinstance(event, VtyEvent)  #340 (line in Coconut source)
            finally: pass  #340 (line in Coconut source)
        return _coconut_tail_call_of(_on_name)(  #340 (line in Coconut source)
            drawn, layers, (column, row), lambda name, at: MouseDown(name, button, modifiers, at), event)  #341 (line in Coconut source)
    if _coconut_case_match_check_3 is False:  #343 (line in Coconut source)
        if TYPE_CHECKING:  #343 (line in Coconut source)
            _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #343 (line in Coconut source)
            _coconut_match_set_name_column = _coconut_sentinel  #343 (line in Coconut source)
            _coconut_match_set_name_row = _coconut_sentinel  #343 (line in Coconut source)
            _coconut_match_set_name_button = _coconut_sentinel  #343 (line in Coconut source)
            column = _coconut_sentinel  #343 (line in Coconut source)
            row = _coconut_sentinel  #343 (line in Coconut source)
            button = _coconut_sentinel  #343 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_3, VtyEvent):  #343 (line in Coconut source)
            _coconut_match_temp_18 = _coconut_match_fields(_coconut_case_match_to_3, VtyEvent, 'VtyEvent', 1)  # type: _coconut_matched_fields  #343 (line in Coconut source)
            if _coconut_match_temp_18 is not None:  #343 (line in Coconut source)
                _coconut_match_temp_19 = _coconut_match_temp_18[0]  #343 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_19, EvMouseUp):  #343 (line in Coconut source)
                    _coconut_match_temp_20 = _coconut_match_fields(_coconut_match_temp_19, EvMouseUp, 'EvMouseUp', 3)  # type: _coconut_matched_fields  #343 (line in Coconut source)
                    if _coconut_match_temp_20 is not None:  #343 (line in Coconut source)
                        _coconut_match_set_name_column = _coconut_match_temp_20[0]  #343 (line in Coconut source)
                        _coconut_match_set_name_row = _coconut_match_temp_20[1]  #343 (line in Coconut source)
                        _coconut_match_set_name_button = _coconut_match_temp_20[2]  #343 (line in Coconut source)
                        _coconut_case_match_check_3 = True  #343 (line in Coconut source)
        if _coconut_case_match_check_3:  #343 (line in Coconut source)
            column = _coconut_match_set_name_column  #343 (line in Coconut source)
            row = _coconut_match_set_name_row  #343 (line in Coconut source)
            button = _coconut_match_set_name_button  #343 (line in Coconut source)
        if _coconut_case_match_check_3 is True:  #343 (line in Coconut source)
            if TYPE_CHECKING:  #343 (line in Coconut source)
                try: assert _coconut.isinstance(event, VtyEvent)  #343 (line in Coconut source)
                finally: pass  #343 (line in Coconut source)
            return _coconut_tail_call_of(_on_name)(  #343 (line in Coconut source)
                drawn, layers, (column, row), lambda name, at: MouseUp(name, button, at), event)  #344 (line in Coconut source)
    return event  #346 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_clicked)  #333 (line in Coconut source)


@_coconut_tco  #349 (line in Coconut source)
def _on_name(  #349 (line in Coconut source)
    drawn: RenderState[T.Any], layers: _Layers, at: (_coconut.typing.Tuple[int, int]), make: T.Any, event: BrickEvent[T.Any, T.Any]  #350 (line in Coconut source)
    ) -> BrickEvent[T.Any, T.Any]:  #351 (line in Coconut source)
    _coconut_case_match_to_4 = _clicked_extents(at, layers)  #352 (line in Coconut source)
    _coconut_case_match_check_4 = False  # type: _coconut.bool  #353 (line in Coconut source)
    if TYPE_CHECKING:  #353 (line in Coconut source)
        _coconut_match_set_name_name = _coconut_sentinel  #353 (line in Coconut source)
        _coconut_match_set_name_corner = _coconut_sentinel  #353 (line in Coconut source)
        name = _coconut_sentinel  #353 (line in Coconut source)
        corner = _coconut_sentinel  #353 (line in Coconut source)
    if ((_coconut.isinstance(_coconut_case_match_to_4, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_4, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_4, _coconut.abc.Sequence))) and (_coconut.len(_coconut_case_match_to_4) >= 1):  #353 (line in Coconut source)
        _coconut_match_temp_21 = _coconut_case_match_to_4[0]  #353 (line in Coconut source)
        if _coconut.isinstance(_coconut_match_temp_21, Extent):  #353 (line in Coconut source)
            _coconut_match_temp_22 = _coconut_match_fields(_coconut_match_temp_21, Extent, 'Extent', 3)  # type: _coconut_matched_fields  #353 (line in Coconut source)
            if _coconut_match_temp_22 is not None:  #353 (line in Coconut source)
                _coconut_match_set_name_name = _coconut_match_temp_22[0]  #353 (line in Coconut source)
                _coconut_match_set_name_corner = _coconut_match_temp_22[1]  #353 (line in Coconut source)
                _coconut_case_match_check_4 = True  #353 (line in Coconut source)
    if _coconut_case_match_check_4:  #353 (line in Coconut source)
        name = _coconut_match_set_name_name  #353 (line in Coconut source)
        corner = _coconut_match_set_name_corner  #353 (line in Coconut source)
    if _coconut_case_match_check_4 and not (name in drawn.clickableNames):  #353 (line in Coconut source)
        _coconut_case_match_check_4 = False  #353 (line in Coconut source)
    if _coconut_case_match_check_4 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_4, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_4, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_4, _coconut.str_like_types)):  #353 (line in Coconut source)
        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case [Extent(name, corner, _)] + _ if name in drawn.clickableNames:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #353 (line in Coconut source)
    if _coconut_case_match_check_4 is True:  #353 (line in Coconut source)
        if TYPE_CHECKING:  #353 (line in Coconut source)
            assert name in drawn.clickableNames  #353 (line in Coconut source)
        vp = drawn.viewportMap.get(name, None)  #354 (line in Coconut source)
        scrolled = (  #355 (line in Coconut source)
            Location(vp.vpLeft, vp.vpTop) if vp is not None else Location(0, 0))  #356 (line in Coconut source)
        return _coconut_tail_call_of(make)(name, Location(  #358 (line in Coconut source)
            at[0] - corner.column + scrolled.column,  #359 (line in Coconut source)
            at[1] - corner.row + scrolled.row))  #360 (line in Coconut source)
    if _coconut_case_match_check_4 is False:  #362 (line in Coconut source)
        return event  #363 (line in Coconut source)


# The terminal:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_on_name)  #349 (line in Coconut source)


@do  #369 (line in Coconut source)
async def _new_context(  #370 (line in Coconut source)
    builder: IO[Vty],  #371 (line in Coconut source)
    vty: Vty,  #372 (line in Coconut source)
    put_event: _coconut.typing.Callable[[Event], IO[Unit]]  #373 (line in Coconut source)
    ) -> IO[VtyContext]:  #374 (line in Coconut source)
    """With a thread that reads its events."""  #375 (line in Coconut source)
    thread = await forkIO(forever(vty.nextEvent.__bind__(put_event)))  #376 (line in Coconut source)
    return pure(VtyContext(builder, vty, thread, put_event))  #377 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_new_context)  #369 (line in Coconut source)


@do  #380 (line in Coconut source)
async def _shut_down(context: VtyContext) -> IO[Unit]:  #381 (line in Coconut source)
    await killThread(context.vtyContextThread)  #382 (line in Coconut source)
    return context.vtyContextHandle.shutdown  #383 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_shut_down)  #380 (line in Coconut source)


_coconut_typevar_S_9 = _coconut.typing.TypeVar("_coconut_typevar_S_9", infer_variance=True)  #386 (line in Coconut source)

@do  #386 (line in Coconut source)
async def suspendAndResume(action: IO[_coconut_typevar_S_9]) -> EventM[T.Any, _coconut_typevar_S_9, Unit]:  #387 (line in Coconut source)
    """
    suspendAndResume :: Ord n => IO s -> EventM n s ()
    -- gives the terminal back while something else runs, such as an editor,
    --  which gives the new state
    """  #392 (line in Coconut source)
    return put(await suspendAndResume_(action))  #393 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(suspendAndResume)  #386 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #396 (line in Coconut source)

@do  #396 (line in Coconut source)
async def suspendAndResume_(action: IO[_coconut_typevar_A_0]) -> EventM[T.Any, T.Any, _coconut_typevar_A_0]:  #397 (line in Coconut source)
    """suspendAndResume' :: Ord n => IO a -> EventM n s a"""  #398 (line in Coconut source)
    context = await getVtyContext  #399 (line in Coconut source)
    await liftIO(_shut_down(context))  #400 (line in Coconut source)
    result: _coconut_typevar_A_0 = await liftIO(action)  #401 (line in Coconut source)
    vty: Vty = await liftIO(context.vtyContextBuilder)  #402 (line in Coconut source)
    fresh: VtyContext = await liftIO(  #403 (line in Coconut source)
        _new_context(context.vtyContextBuilder, vty, context.vtyContextPutEvent))  #404 (line in Coconut source)
    await modifyEventState(lambda before: before._replace(vtyContext=fresh))  #406 (line in Coconut source)
    await invalidateCache  #407 (line in Coconut source)
    return pure(result)  #408 (line in Coconut source)


#: getVtyHandle :: EventM n s Vty

if not TYPE_CHECKING: _coconut_lazy_annotate_def(suspendAndResume_)  #396 (line in Coconut source)


getVtyHandle: EventM[T.Any, T.Any, Vty] = getVtyContext.__fmap__(((lambda _coconut_obj: _coconut_obj.vtyContextHandle) if TYPE_CHECKING else _coconut.operator.attrgetter("vtyContextHandle")))  #412 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #412 (line in Coconut source)


@do  #415 (line in Coconut source)
async def setVtyMode(mode: Mode, on: bool) -> EventM[T.Any, T.Any, Unit]:  #416 (line in Coconut source)
    """setVtyMode :: Mode -> Bool -> EventM n s ()"""  #417 (line in Coconut source)
    vty = await getVtyHandle  #418 (line in Coconut source)
    return liftIO(vty.outputIface.setMode(mode, on))  #419 (line in Coconut source)


#: enableMouseEvents :: EventM n s ()

if not TYPE_CHECKING: _coconut_lazy_annotate_def(setVtyMode)  #415 (line in Coconut source)


enableMouseEvents: EventM[T.Any, T.Any, Unit] = setVtyMode(Mouse(), True)  #423 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #423 (line in Coconut source)


#: disableMouseEvents :: EventM n s ()
disableMouseEvents: EventM[T.Any, T.Any, Unit] = setVtyMode(Mouse(), False)  #427 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #427 (line in Coconut source)


# What's on the screen:


_coconut_typevar_N_3 = _coconut.typing.TypeVar("_coconut_typevar_N_3", infer_variance=True)  #433 (line in Coconut source)

@_coconut_tco  #433 (line in Coconut source)
def lookupViewport(name: _coconut_typevar_N_3) -> EventM[_coconut_typevar_N_3, T.Any, Maybe[Viewport]]:  #433 (line in Coconut source)
    """lookupViewport :: Ord n => n -> EventM n s (Maybe Viewport)"""  #434 (line in Coconut source)
    return _coconut_tail_call_of(asksEvent)(lambda environment: (  #435 (line in Coconut source)
        Just(environment.eventViewportMap[name])  #436 (line in Coconut source)
        if name in environment.eventViewportMap  #437 (line in Coconut source)
        else nothing))  #438 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lookupViewport)  #433 (line in Coconut source)


_coconut_typevar_N_4 = _coconut.typing.TypeVar("_coconut_typevar_N_4", infer_variance=True)  #442 (line in Coconut source)

@_coconut_tco  #442 (line in Coconut source)
def lookupExtent(name: _coconut_typevar_N_4) -> EventM[_coconut_typevar_N_4, T.Any, Maybe[Extent[_coconut_typevar_N_4]]]:  #442 (line in Coconut source)
    """lookupExtent :: Eq n => n -> EventM n s (Maybe (Extent n))"""  #443 (line in Coconut source)
    return _coconut_tail_call_of(asksEvent)(lambda environment: next((  #444 (line in Coconut source)
        Just(extent)  #445 (line in Coconut source)
        for layer in environment.latestExtents  #446 (line in Coconut source)
        for extent in layer.layerAppExtents  #447 (line in Coconut source)
        if extent.extentName == name)  #448 (line in Coconut source)
        , nothing))  #449 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lookupExtent)  #442 (line in Coconut source)


@_coconut_tco  #452 (line in Coconut source)
def findClickedExtents(at: (_coconut.typing.Tuple[int, int])) -> EventM[T.Any, T.Any, T.List[Extent[T.Any]]]:  #452 (line in Coconut source)
    """findClickedExtents :: (Int, Int) -> EventM n s [Extent n] -- the innermost first"""  #453 (line in Coconut source)
    return _coconut_tail_call_of(asksEvent)(lambda environment: _clicked_extents(at, environment.latestExtents))  #454 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(findClickedExtents)  #452 (line in Coconut source)


def _clicked_extents(at: (_coconut.typing.Tuple[int, int]), layers: _Layers) -> T.List[Extent[T.Any]]:  #457 (line in Coconut source)
    """In the first layer that has something there."""  #458 (line in Coconut source)
    return next((  #459 (line in Coconut source)
        found  #460 (line in Coconut source)
        for layer in layers  #461 (line in Coconut source)
        for found in [[  #462 (line in Coconut source)
                extent  #464 (line in Coconut source)
                for extent in reversed(layer.layerAppExtents)  #465 (line in Coconut source)
                if clickedExtent(at, extent)],]  #466 (line in Coconut source)
        if found or _in_region(at, layer.layerExtentUpperLeft, layer.layerExtentSize)), [])  #469 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_clicked_extents)  #457 (line in Coconut source)


@_coconut_tco  #473 (line in Coconut source)
def clickedExtent(at: (_coconut.typing.Tuple[int, int]), extent: Extent[T.Any]) -> bool:  #473 (line in Coconut source)
    """clickedExtent :: (Int, Int) -> Extent n -> Bool"""  #474 (line in Coconut source)
    return _coconut_tail_call_of(_in_region)(at, extent.extentUpperLeft, extent.extentSize)  #475 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(clickedExtent)  #473 (line in Coconut source)


def _in_region(at: (_coconut.typing.Tuple[int, int]), corner: Location, size: (_coconut.typing.Tuple[int, int])) -> bool:  #478 (line in Coconut source)
    return 0 <= at[0] - corner.column < size[0] and 0 <= at[1] - corner.row < size[1]  #479 (line in Coconut source)


#: getRenderState :: EventM n s (RenderState n)
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_in_region)  #478 (line in Coconut source)


getRenderState: EventM[T.Any, T.Any, RenderState[T.Any]] = asksEvent(((lambda _coconut_obj: _coconut_obj.oldState) if TYPE_CHECKING else _coconut.operator.attrgetter("oldState")))  #483 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #483 (line in Coconut source)


_coconut_typevar_N_5 = _coconut.typing.TypeVar("_coconut_typevar_N_5", infer_variance=True)  #486 (line in Coconut source)

@_coconut_tco  #486 (line in Coconut source)
def invalidateCacheEntry(name: _coconut_typevar_N_5) -> EventM[_coconut_typevar_N_5, T.Any, Unit]:  #486 (line in Coconut source)
    """invalidateCacheEntry :: Ord n => n -> EventM n s () -- it's drawn again (see cached)"""  #487 (line in Coconut source)
    return _coconut_tail_call_of(modifyEventState)(lambda before: before._replace(  #488 (line in Coconut source)
        cacheInvalidateRequests=before.cacheInvalidateRequests | {InvalidateSingle(name)}))  #489 (line in Coconut source)


#: invalidateCache :: Ord n => EventM n s ()
if not TYPE_CHECKING: _coconut_lazy_annotate_def(invalidateCacheEntry)  #486 (line in Coconut source)


invalidateCache: EventM[T.Any, T.Any, Unit] = modifyEventState(lambda before: before._replace(  #494 (line in Coconut source)
    cacheInvalidateRequests=before.cacheInvalidateRequests | {InvalidateEntire()}))  #495 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #494 (line in Coconut source)


_coconut_typevar_N_6 = _coconut.typing.TypeVar("_coconut_typevar_N_6", infer_variance=True)  #499 (line in Coconut source)

@_coconut_tco  #499 (line in Coconut source)
def makeVisible(name: _coconut_typevar_N_6) -> EventM[_coconut_typevar_N_6, T.Any, Unit]:  #499 (line in Coconut source)
    """makeVisible :: Ord n => n -> EventM n s () -- scrolls to something that's clickable, or has an extent"""  #500 (line in Coconut source)
    return _coconut_tail_call_of(modifyEventState)(  #501 (line in Coconut source)
        lambda before: before._replace(  #502 (line in Coconut source)
            requestedVisibleNames=before.requestedVisibleNames | {name}))  #503 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(makeVisible)  #499 (line in Coconut source)


_coconut_typevar_N_7 = _coconut.typing.TypeVar("_coconut_typevar_N_7", infer_variance=True)  #508 (line in Coconut source)
if TYPE_CHECKING:  #508 (line in Coconut source)
    class _coconut_data_fields_ViewportScroll(_coconut.typing.Tuple['_coconut_typevar_N_7'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_N_7]):  #508 (line in Coconut source)
        __match_args__ = ('viewportName',)  #508 (line in Coconut source)
        def __new__(cls, viewportName: '_coconut_typevar_N_7'):  #508 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #508 (line in Coconut source)
        @_coconut.property  #508 (line in Coconut source)
        def viewportName(self) -> '_coconut_typevar_N_7':  #508 (line in Coconut source)
            raise _coconut.NotImplementedError()  #508 (line in Coconut source)
else:  #508 (line in Coconut source)
    class _coconut_data_fields_ViewportScroll(_coconut.typing.NamedTuple("ViewportScroll", [("viewportName", '_coconut_typevar_N_7')]), _coconut.typing.Generic[_coconut_typevar_N_7]):  #508 (line in Coconut source)
        __slots__ = ()  #508 (line in Coconut source)
class ViewportScroll(_coconut_data_fields_ViewportScroll[_coconut_typevar_N_7], _coconut.typing.Generic[_coconut_typevar_N_7]):  #508 (line in Coconut source)
    """
    data ViewportScroll n = ViewportScroll {viewportName :: n, hScrollPage, vScrollPage :: Direction -> EventM n s (),
        hScrollBy, vScrollBy, setTop, setLeft :: Int -> EventM n s (),
        hScrollToBeginning, hScrollToEnd, vScrollToBeginning, vScrollToEnd :: EventM n s ()}
    """  #513 (line in Coconut source)

    __slots__ = ()  #508 (line in Coconut source)
    _coconut_is_data = True  #508 (line in Coconut source)
    __match_args__ = ('viewportName',)  #508 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #508 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #508 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #508 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #508 (line in Coconut source)
    def __eq__(self, other):  #508 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #508 (line in Coconut source)
    def __hash__(self):  #508 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #508 (line in Coconut source)
    if not TYPE_CHECKING:  #508 (line in Coconut source)
        viewportName: _coconut_typevar_N_7  #508 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #508 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #508 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #508 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #508 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #508 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (viewportName,) = _coconut.data_field_getters(1)  #508 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #508 (line in Coconut source)

    @_coconut_tco  #515 (line in Coconut source)
    def _ask(self, request: ScrollRequest) -> EventM[_coconut_typevar_N_7, T.Any, Unit]:  #515 (line in Coconut source)
        return _coconut_tail_call_of(modifyEventState)(lambda before: before._replace(  #515 (line in Coconut source)
            esScrollRequests=((self.viewportName, request), *before.esScrollRequests)))  #516 (line in Coconut source)


    @_coconut_tco  #519 (line in Coconut source)
    def hScrollPage(self, way: Direction) -> EventM[_coconut_typevar_N_7, T.Any, Unit]:  #519 (line in Coconut source)
        return _coconut_tail_call_of(self._ask)(  #519 (line in Coconut source)
            HScrollPage(way))  #520 (line in Coconut source)


    @_coconut_tco  #523 (line in Coconut source)
    def hScrollBy(self, columns: int) -> EventM[_coconut_typevar_N_7, T.Any, Unit]:  #523 (line in Coconut source)
        return _coconut_tail_call_of(self._ask)(  #523 (line in Coconut source)
            HScrollBy(columns))  #524 (line in Coconut source)


    @_coconut_tco  #527 (line in Coconut source)
    def hScrollToBeginning(self) -> EventM[_coconut_typevar_N_7, T.Any, Unit]:  #527 (line in Coconut source)
        return _coconut_tail_call_of(self._ask)(  #527 (line in Coconut source)
            HScrollToBeginning())  #528 (line in Coconut source)


    @_coconut_tco  #531 (line in Coconut source)
    def hScrollToEnd(self) -> EventM[_coconut_typevar_N_7, T.Any, Unit]:  #531 (line in Coconut source)
        return _coconut_tail_call_of(self._ask)(HScrollToEnd())  #531 (line in Coconut source)


    @_coconut_tco  #533 (line in Coconut source)
    def vScrollPage(self, way: Direction) -> EventM[_coconut_typevar_N_7, T.Any, Unit]:  #533 (line in Coconut source)
        return _coconut_tail_call_of(self._ask)(  #533 (line in Coconut source)
            VScrollPage(way))  #534 (line in Coconut source)


    @_coconut_tco  #537 (line in Coconut source)
    def vScrollBy(self, rows: int) -> EventM[_coconut_typevar_N_7, T.Any, Unit]:  #537 (line in Coconut source)
        return _coconut_tail_call_of(self._ask)(VScrollBy(rows))  #537 (line in Coconut source)


    @_coconut_tco  #539 (line in Coconut source)
    def vScrollToBeginning(self) -> EventM[_coconut_typevar_N_7, T.Any, Unit]:  #539 (line in Coconut source)
        return _coconut_tail_call_of(self._ask)(  #539 (line in Coconut source)
            VScrollToBeginning())  #540 (line in Coconut source)


    @_coconut_tco  #543 (line in Coconut source)
    def vScrollToEnd(self) -> EventM[_coconut_typevar_N_7, T.Any, Unit]:  #543 (line in Coconut source)
        return _coconut_tail_call_of(self._ask)(VScrollToEnd())  #543 (line in Coconut source)


    @_coconut_tco  #545 (line in Coconut source)
    def setTop(self, row: int) -> EventM[_coconut_typevar_N_7, T.Any, Unit]:  #545 (line in Coconut source)
        return _coconut_tail_call_of(self._ask)(SetTop(row))  #545 (line in Coconut source)


    @_coconut_tco  #547 (line in Coconut source)
    def setLeft(self, column: int) -> EventM[_coconut_typevar_N_7, T.Any, Unit]:  #547 (line in Coconut source)
        return _coconut_tail_call_of(self._ask)(SetLeft(column))  #547 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('viewportName',))  #547 (line in Coconut source)

_coconut_typevar_N_8 = _coconut.typing.TypeVar("_coconut_typevar_N_8", infer_variance=True)  #550 (line in Coconut source)

def viewportScroll(name: _coconut_typevar_N_8) -> ViewportScroll[_coconut_typevar_N_8]:  #550 (line in Coconut source)
    """viewportScroll :: n -> ViewportScroll n -- viewportScroll(name).vScrollBy(1)"""  #551 (line in Coconut source)
    return ViewportScroll(name)  #552 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(viewportScroll)  #550 (line in Coconut source)


__all__ = [  #555 (line in Coconut source)
    "renderFinal",  #556 (line in Coconut source)
    "renderWidget",  #557 (line in Coconut source)
    "neverShowCursor",  #558 (line in Coconut source)
    "showFirstCursor",  #559 (line in Coconut source)
    "showCursorNamed",  #560 (line in Coconut source)
    "halt",  #561 (line in Coconut source)
    "continueWithoutRedraw",  #562 (line in Coconut source)
    "resizeOrQuit",  #563 (line in Coconut source)
    "App",  #564 (line in Coconut source)
    "simpleApp",  #565 (line in Coconut source)
    "simpleMain",  #566 (line in Coconut source)
    "defaultMain",  #567 (line in Coconut source)
    "customMain",  #568 (line in Coconut source)
    "customMainWithDefaultVty",  #569 (line in Coconut source)
    "customMainWithVty",  #570 (line in Coconut source)
    "suspendAndResume",  #571 (line in Coconut source)
    "suspendAndResume_",  #572 (line in Coconut source)
    "getVtyHandle",  #573 (line in Coconut source)
    "setVtyMode",  #574 (line in Coconut source)
    "enableMouseEvents",  #575 (line in Coconut source)
    "disableMouseEvents",  #576 (line in Coconut source)
    "lookupViewport",  #577 (line in Coconut source)
    "lookupExtent",  #578 (line in Coconut source)
    "findClickedExtents",  #579 (line in Coconut source)
    "clickedExtent",  #580 (line in Coconut source)
    "getRenderState",  #581 (line in Coconut source)
    "invalidateCacheEntry",  #582 (line in Coconut source)
    "invalidateCache",  #583 (line in Coconut source)
    "makeVisible",  #584 (line in Coconut source)
    "ViewportScroll",  #585 (line in Coconut source)
    "viewportScroll"]  #586 (line in Coconut source)
