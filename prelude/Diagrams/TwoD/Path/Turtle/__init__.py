#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xd9e628ab

# Compiled with Coconut version 3.4.0-post_dev142
# This file was compiled from ../../../../../prelude-source/Diagrams/TwoD/Path/Turtle/__init__.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Diagrams.TwoD.Path.Turtle (the diagrams-contrib package): turtle graphics, as
actions that make a diagram or a path.

    @do
    async def spiral(n: int) -> Turtle[Unit]:
        if n == 0:
            return pure(())
        await forward(n)
        await right(91)
        return spiral(n - 1)

    drawTurtle(spiral(100))

Turtle is a State of Diagrams.TwoD.Path.Turtle.Internal's TurtleState, so that
its actions also work in a StateT of that over another monad, which
drawTurtleT and sketchTurtleT run.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev142', '39', True)
    _coconut_cached__coconut__ = _coconut_sys.modules.get('__coconut__')
    _coconut_file_dir = _coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.abspath(__file__))))))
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
            _coconut_module_name = ".".join((__name__ if "__path__" in globals() else __name__.rpartition(".")[0]).split(".")[:-4])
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



if TYPE_CHECKING:  #20 (line in Coconut source)
    import typing as T  #20 (line in Coconut source)
else:  #20 (line in Coconut source)
    try:  #20 (line in Coconut source)
        T = _coconut.typing  #20 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #20 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #20 (line in Coconut source)
import math as _math  #21 (line in Coconut source)

from prelude.base.types import Unit  #23 (line in Coconut source)
from prelude.Control.Monad.State import execState  #24 (line in Coconut source)
from prelude.Control.Monad.State import gets  #24 (line in Coconut source)
from prelude.Control.Monad.State import modify  #24 (line in Coconut source)
from prelude.Control.Monad.State import State  #24 (line in Coconut source)
from prelude.Control.Monad.Trans.State import execStateT  #25 (line in Coconut source)
from prelude.Data.Colour import Colour  #26 (line in Coconut source)
from prelude.base.classes import fmap  #27 (line in Coconut source)
from prelude.Diagrams.Core.Measure import Measure  #28 (line in Coconut source)
from prelude.Diagrams.Core.Types import QDiagram  #29 (line in Coconut source)
from prelude.Diagrams.Path import Path  #30 (line in Coconut source)
from prelude.Diagrams.TwoD.Path.Turtle import Internal as _T  #31 (line in Coconut source)
from prelude.Linear.Affine import Point  #32 (line in Coconut source)


#: type Turtle n = TurtleT n Identity
_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #36 (line in Coconut source)
if TYPE_CHECKING:  #36 (line in Coconut source)
    Turtle = _coconut.TypeAliasType("Turtle", 'State[_T.TurtleState, _coconut_typevar_A_0]', type_params=(_coconut_typevar_A_0,))  # type: _coconut.typing.TypeAlias  #36 (line in Coconut source)
else:  #36 (line in Coconut source)
    Turtle = _coconut_type_alias('Turtle', 'State[_T.TurtleState, _coconut_typevar_A_0]', _coconut.globals(), None, None, (_coconut_typevar_A_0,))  #36 (line in Coconut source)


#: type TurtleT n = StateT (TurtleState n)
if TYPE_CHECKING:  #39 (line in Coconut source)
    TurtleT = _coconut.TypeAliasType("TurtleT", 'T.Any')  # type: _coconut.typing.TypeAlias  #39 (line in Coconut source)
else:  #39 (line in Coconut source)
    TurtleT = _coconut_type_alias('TurtleT', 'T.Any', _coconut.globals())  #39 (line in Coconut source)



@_coconut_tco  #42 (line in Coconut source)
def runTurtle(m: Turtle[T.Any]) -> _T.TurtleState:  #42 (line in Coconut source)
    """
    runTurtle :: Turtle n a -> TurtleState n
    """  #45 (line in Coconut source)
    return _coconut_tail_call_of(execState)(m, _T.startTurtle)  #46 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runTurtle)  #42 (line in Coconut source)


@_coconut_tco  #49 (line in Coconut source)
def runTurtleT(m: TurtleT) -> T.Any:  #49 (line in Coconut source)
    """
    runTurtleT :: Monad m => TurtleT n m a -> m (TurtleState n)
    """  #52 (line in Coconut source)
    return _coconut_tail_call_of(execStateT)(m, _T.startTurtle)  #53 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runTurtleT)  #49 (line in Coconut source)


@_coconut_tco  #56 (line in Coconut source)
def drawTurtle(m: Turtle[T.Any]) -> QDiagram:  #56 (line in Coconut source)
    """
    drawTurtle :: Turtle n a -> QDiagram b V2 n Any
    -- what the turtle draws, with its colors and widths
    """  #60 (line in Coconut source)
    return _coconut_tail_call_of(_T.getTurtleDiagram)(runTurtle(m))  #61 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(drawTurtle)  #56 (line in Coconut source)


@_coconut_tco  #64 (line in Coconut source)
def drawTurtleT(m: TurtleT) -> T.Any:  #64 (line in Coconut source)
    """
    drawTurtleT :: Monad m => TurtleT n m a -> m (QDiagram b V2 n Any)
    """  #67 (line in Coconut source)
    return _coconut_tail_call_of(fmap)(_T.getTurtleDiagram, runTurtleT(m))  #68 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(drawTurtleT)  #64 (line in Coconut source)


@_coconut_tco  #71 (line in Coconut source)
def sketchTurtle(m: Turtle[T.Any]) -> Path:  #71 (line in Coconut source)
    """
    sketchTurtle :: Turtle n a -> Path V2 n
    -- where the turtle draws
    """  #75 (line in Coconut source)
    return _coconut_tail_call_of(_T.getTurtlePath)(runTurtle(m))  #76 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sketchTurtle)  #71 (line in Coconut source)


@_coconut_tco  #79 (line in Coconut source)
def sketchTurtleT(m: TurtleT) -> T.Any:  #79 (line in Coconut source)
    """
    sketchTurtleT :: Monad m => TurtleT n m a -> m (Path V2 n)
    """  #82 (line in Coconut source)
    return _coconut_tail_call_of(fmap)(_T.getTurtlePath, runTurtleT(m))  #83 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sketchTurtleT)  #79 (line in Coconut source)


@_coconut_tco  #86 (line in Coconut source)
def forward(x: float) -> Turtle[Unit]:  #86 (line in Coconut source)
    """
    forward :: Monad m => n -> TurtleT n m ()
    """  #89 (line in Coconut source)
    return _coconut_tail_call_of(modify)(_coconut_partial(_T.forward, x))  #90 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(forward)  #86 (line in Coconut source)


@_coconut_tco  #93 (line in Coconut source)
def backward(x: float) -> Turtle[Unit]:  #93 (line in Coconut source)
    """
    backward :: Monad m => n -> TurtleT n m ()
    """  #96 (line in Coconut source)
    return _coconut_tail_call_of(modify)(_coconut_partial(_T.backward, x))  #97 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(backward)  #93 (line in Coconut source)


@_coconut_tco  #100 (line in Coconut source)
def left(d: float) -> Turtle[Unit]:  #100 (line in Coconut source)
    """
    left :: Monad m => n -> TurtleT n m ()
    -- turns by some degrees
    """  #104 (line in Coconut source)
    return _coconut_tail_call_of(modify)(_coconut_partial(_T.left, d))  #105 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(left)  #100 (line in Coconut source)


@_coconut_tco  #108 (line in Coconut source)
def right(d: float) -> Turtle[Unit]:  #108 (line in Coconut source)
    """
    right :: Monad m => n -> TurtleT n m ()
    """  #111 (line in Coconut source)
    return _coconut_tail_call_of(modify)(_coconut_partial(_T.right, d))  #112 (line in Coconut source)


#: heading :: Monad m => TurtleT n m n
#: -- in degrees from facing right
if not TYPE_CHECKING: _coconut_lazy_annotate_def(right)  #108 (line in Coconut source)


heading: Turtle[float] = gets(lambda t: _math.degrees(t.heading.radians))  #117 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #117 (line in Coconut source)


@_coconut_tco  #120 (line in Coconut source)
def setHeading(d: float) -> Turtle[Unit]:  #120 (line in Coconut source)
    """
    setHeading :: Monad m => n -> TurtleT n m ()
    """  #123 (line in Coconut source)
    return _coconut_tail_call_of(modify)(_coconut_partial(_T.setHeading, d))  #124 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setHeading)  #120 (line in Coconut source)


@_coconut_tco  #127 (line in Coconut source)
def towards(p: Point) -> Turtle[Unit]:  #127 (line in Coconut source)
    """
    towards :: Monad m => P2 n -> TurtleT n m ()
    -- turns to face a point
    """  #131 (line in Coconut source)
    return _coconut_tail_call_of(modify)(_coconut_partial(_T.towards, p))  #132 (line in Coconut source)


#: pos :: Monad m => TurtleT n m (P2 n)
if not TYPE_CHECKING: _coconut_lazy_annotate_def(towards)  #127 (line in Coconut source)


pos: Turtle[Point] = gets(((lambda _coconut_obj: _coconut_obj.penPos) if TYPE_CHECKING else _coconut.operator.attrgetter("penPos")))  #136 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #136 (line in Coconut source)


@_coconut_tco  #139 (line in Coconut source)
def setPos(p: Point) -> Turtle[Unit]:  #139 (line in Coconut source)
    """
    setPos :: Monad m => P2 n -> TurtleT n m ()
    -- goes there without drawing
    """  #143 (line in Coconut source)
    return _coconut_tail_call_of(modify)(_coconut_partial(_T.setPenPos, p))  #144 (line in Coconut source)


#: isDown :: Monad m => TurtleT n m Bool
if not TYPE_CHECKING: _coconut_lazy_annotate_def(setPos)  #139 (line in Coconut source)


isDown: Turtle[bool] = gets(((lambda _coconut_obj: _coconut_obj.isPenDown) if TYPE_CHECKING else _coconut.operator.attrgetter("isPenDown")))  #148 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #148 (line in Coconut source)

#: penUp, penDown :: Monad m => TurtleT n m ()
penUp: Turtle[Unit] = modify(_T.penUp)  #151 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #151 (line in Coconut source)
penDown: Turtle[Unit] = modify(_T.penDown)  #152 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #152 (line in Coconut source)

#: penHop :: Monad m => TurtleT n m ()
#: -- starts another trail
penHop: Turtle[Unit] = modify(_T.penHop)  #156 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #156 (line in Coconut source)

#: closeCurrent :: Monad m => TurtleT n m ()
#: -- goes back to where the current trail started, which makes it a loop
closeCurrent: Turtle[Unit] = modify(_T.closeCurrent)  #160 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #160 (line in Coconut source)


@_coconut_tco  #163 (line in Coconut source)
def setPenColor(c: Colour) -> Turtle[Unit]:  #163 (line in Coconut source)
    """
    setPenColor :: Monad m => Colour Double -> TurtleT n m ()
    """  #166 (line in Coconut source)
    return _coconut_tail_call_of(modify)(_coconut_partial(_T.setPenColor, c))  #167 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setPenColor)  #163 (line in Coconut source)


@_coconut_tco  #170 (line in Coconut source)
def setPenWidth(w: Measure) -> Turtle[Unit]:  #170 (line in Coconut source)
    """
    setPenWidth :: Monad m => Measure n -> TurtleT n m ()
    """  #173 (line in Coconut source)
    return _coconut_tail_call_of(modify)(_coconut_partial(_T.setPenWidth, w))  #174 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setPenWidth)  #170 (line in Coconut source)


__all__ = [  #177 (line in Coconut source)
    "backward",  #178 (line in Coconut source)
    "closeCurrent",  #179 (line in Coconut source)
    "drawTurtle",  #180 (line in Coconut source)
    "drawTurtleT",  #181 (line in Coconut source)
    "forward",  #182 (line in Coconut source)
    "heading",  #183 (line in Coconut source)
    "isDown",  #184 (line in Coconut source)
    "left",  #185 (line in Coconut source)
    "penDown",  #186 (line in Coconut source)
    "penHop",  #187 (line in Coconut source)
    "penUp",  #188 (line in Coconut source)
    "pos",  #189 (line in Coconut source)
    "right",  #190 (line in Coconut source)
    "runTurtle",  #191 (line in Coconut source)
    "runTurtleT",  #192 (line in Coconut source)
    "setHeading",  #193 (line in Coconut source)
    "setPenColor",  #194 (line in Coconut source)
    "setPenWidth",  #195 (line in Coconut source)
    "setPos",  #196 (line in Coconut source)
    "sketchTurtle",  #197 (line in Coconut source)
    "sketchTurtleT",  #198 (line in Coconut source)
    "towards",  #199 (line in Coconut source)
    "Turtle",  #200 (line in Coconut source)
    "TurtleT"]  #201 (line in Coconut source)
