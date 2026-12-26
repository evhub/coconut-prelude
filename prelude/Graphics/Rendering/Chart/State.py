#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xea1535e5

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../../../prelude-source/Graphics/Rendering/Chart/State.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Graphics.Rendering.Chart.State (the Chart package): charts made in a do block.

    @do
    async def chart():
        await assign(layout_title, "Waves")
        await plot(line("one", [one]))
        return plot(points("two", two))

An EC block changes a Layout (or a LayoutLR, or some other record), and there's
a state below it that has the colors and shapes for the next plots.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev75', '39', True)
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
if TYPE_CHECKING:
    from __coconut__ import TYPE_CHECKING, Expected, reduce, takewhile, dropwhile, tee, count, makedata, derive_data_methods, consume, process_map, thread_map, addpattern, recursive_generator, fmap, starmap, reiterable, scan, groupsof, memoize, zip_longest, override, flatten, ident, call, safe_call, flip, const, lift_apart, all_equal, collectby, mapreduce, multi_enumerate, cartesian_product, multiset, frozendict, sentinel, cycle, iterate, unfold, windowsof, and_then, and_then_await, async_map, py_bytes, py_chr, py_dict, py_hex, py_input, py_int, py_map, py_object, py_oct, py_open, py_print, py_range, py_str, py_super, py_zip, py_filter, py_reversed, py_enumerate, py_repr, py_breakpoint, py_min, py_max, py_sum, py_pow, py_round, MatchError, CoconutWarning, MYPY, enumerate, filter, map, max, min, reversed, zip, concurrent_map, datamaker, of, parallel_map, prepattern, recursive_iterator  # pyright: ignore[reportAssignmentType]
else:
    from __coconut__ import *
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _coconut_except_star, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_SupportsLt, _coconut_SupportsLe, _coconut_SupportsGt, _coconut_SupportsGe, _coconut_StdlibProtocol, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_iterable_types, _coconut_match_take, _coconut_match_rest, _coconut_match_iterators, _coconut_pattern_iterators, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_matched_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_fields_eq, _coconut_fields_hash, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias, _coconut_star_import, _coconut_header_vars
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
        raise _coconut.missing_package(_coconut_imp_err)  #14 (line in Coconut source)

from prelude.base.classes import lift  #16 (line in Coconut source)
from prelude.base.classes import pure  #16 (line in Coconut source)
from prelude.base.instances import defines  #17 (line in Coconut source)
from prelude.base.types import Left  #18 (line in Coconut source)
from prelude.base.types import Right  #18 (line in Coconut source)
from prelude.base.types import Unit  #18 (line in Coconut source)
from prelude.Control.Lens.Lens import field  #19 (line in Coconut source)
from prelude.Control.Lens.Type import Lens  #20 (line in Coconut source)
from prelude.Control.Monad.State import State  #21 (line in Coconut source)
from prelude.Control.Monad.State import evalState  #21 (line in Coconut source)
from prelude.Control.Monad.State import runState  #21 (line in Coconut source)
from prelude.Control.Monad.State import state  #21 (line in Coconut source)
from prelude.Control.Monad.Trans.State import StateT  #22 (line in Coconut source)
from prelude.Control.Monad.Trans.State import execStateT  #22 (line in Coconut source)
from prelude.Control.Monad.Trans.State import modify  #23 (line in Coconut source)
from prelude.Data.Colour import AnyColour  #24 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Drawing import PointShape  #25 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Drawing import PointShapeCircle  #25 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Drawing import PointShapeCross  #25 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Drawing import PointShapePlus  #25 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Drawing import PointShapeStar  #25 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Drawing import defaultColorSeq  #25 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Layout import Layout  #33 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Layout import LayoutLR  #33 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Plot.Types import toPlot  #34 (line in Coconut source)


class CState(_coconut.NamedTuple("CState", [("colors", '_coconut.typing.Sequence[AnyColour]'), ("shapes", '_coconut.typing.Sequence[PointShape]')])):  #37 (line in Coconut source)
    """
    data CState = CState {_colors :: [AlphaColour Double], _shapes :: [PointShape]}
    -- the ones that are used next, which start again after the last (Haskell's
    --  are infinite lists)
    """  #47 (line in Coconut source)


    #: colors :: Lens' CState [AlphaColour Double]
    __slots__ = ()  #37 (line in Coconut source)
    _coconut_is_data = True  #37 (line in Coconut source)
    __match_args__ = ('colors', 'shapes')  #37 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #37 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #37 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #37 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #37 (line in Coconut source)
    def __eq__(self, other):  #37 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #37 (line in Coconut source)
    def __hash__(self):  #37 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #37 (line in Coconut source)
    if not TYPE_CHECKING:  #37 (line in Coconut source)
        colors: _coconut.typing.Sequence[AnyColour]  #37 (line in Coconut source)
        shapes: _coconut.typing.Sequence[PointShape]  #37 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #37 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #37 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #37 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #37 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #37 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (colors, shapes,) = _coconut.data_field_getters(2)  #37 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #37 (line in Coconut source)
    def __new__(cls,  #37 (line in Coconut source)
        colors: _coconut.typing.Sequence[AnyColour]=tuple(_coconut_iter_getitem(defaultColorSeq, _coconut.slice(None, 8))),  #38 (line in Coconut source)
        shapes: _coconut.typing.Sequence[PointShape]=(  #39 (line in Coconut source)
            PointShapeCircle(), PointShapePlus(), PointShapeCross(), PointShapeStar())):  #40 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (colors, shapes))  #37 (line in Coconut source)
    if not TYPE_CHECKING:  #37 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1]}  #37 (line in Coconut source)
        _field_defaults = {"colors": __new__.__defaults__[0], "shapes": __new__.__defaults__[1]}  #37 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('colors', 'shapes'))  #37 (line in Coconut source)

colors: Lens = field("colors")  #51 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #51 (line in Coconut source)
#: shapes :: Lens' CState [PointShape]
shapes: Lens = field("shapes")  #53 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #53 (line in Coconut source)


_coconut_typevar_L_0 = _coconut.typing.TypeVar("_coconut_typevar_L_0", infer_variance=True)  #56 (line in Coconut source)
_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #56 (line in Coconut source)
if TYPE_CHECKING:  #56 (line in Coconut source)
    EC = _coconut.TypeAliasType("EC", 'StateT[_coconut_typevar_L_0, State[CState, T.Any], _coconut_typevar_A_0]', type_params=(_coconut_typevar_L_0, _coconut_typevar_A_0,))  # type: _coconut.typing.TypeAlias  #56 (line in Coconut source)
else:  #56 (line in Coconut source)
    EC = _coconut_type_alias('EC', 'StateT[_coconut_typevar_L_0, State[CState, T.Any], _coconut_typevar_A_0]', _coconut.globals(), None, None, (_coconut_typevar_L_0, _coconut_typevar_A_0,))  #56 (line in Coconut source)



@_coconut_tco  #59 (line in Coconut source)
def execEC(ec: T.Any, start: T.Any=Layout()) -> T.Any:  #59 (line in Coconut source)
    """
    execEC :: Default l => EC l a -> l
    -- what a block makes from an empty Layout, or from what it's given
    """  #63 (line in Coconut source)
    return _coconut_tail_call_of(evalState)(execStateT(ec, start), CState())  #64 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(execEC)  #59 (line in Coconut source)


@_coconut_tco  #67 (line in Coconut source)
def liftEC(ec: T.Any, start: T.Any) -> EC[T.Any, T.Any]:  #67 (line in Coconut source)
    """
    liftEC :: Default l1 => EC l1 a -> EC l2 l1
    -- does a block that changes some other record, such as a PlotLines, and
    --  gives what it makes. The record that it starts with has to be passed too
    """  #72 (line in Coconut source)
    return _coconut_tail_call_of(liftCState)(state(lambda cs: runState(execStateT(ec, start), cs)))  #73 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(liftEC)  #67 (line in Coconut source)


def liftCState(m: T.Any) -> EC[T.Any, T.Any]:  #76 (line in Coconut source)
    """
    liftCState :: State CState a -> EC l a
    """  #79 (line in Coconut source)
    return T.cast(T.Any, lift(m))  #80 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(liftCState)  #76 (line in Coconut source)


def _next(name: str, cs: CState) -> (_coconut.typing.Tuple[T.Any, CState]):  #83 (line in Coconut source)
    """The first, and all of them with it at the end."""  #84 (line in Coconut source)
    first, *others = getattr(cs, name)  #85 (line in Coconut source)
    return (first, cs._replace(**{name: (*others, first)}))  #86 (line in Coconut source)


#: takeColor :: EC l (AlphaColour Double)
#: -- a color that hasn't been used by another plot
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_next)  #83 (line in Coconut source)


takeColor: EC[T.Any, AnyColour] = liftCState(state(_coconut_partial(_next, "colors")))  #91 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #91 (line in Coconut source)

#: takeShape :: EC l PointShape
takeShape: EC[T.Any, PointShape] = liftCState(state(_coconut_partial(_next, "shapes")))  #94 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #94 (line in Coconut source)


@_coconut_tco  #97 (line in Coconut source)
def _plotted(p: T.Any) -> T.Any:  #97 (line in Coconut source)
    """An action that gives a plot, or a plot itself."""  #98 (line in Coconut source)
    if (defines)(p, "__toPlot__"):  #99 (line in Coconut source)
        return _coconut_tail_call_of(pure)(p)  #99 (line in Coconut source)
    return p  #99 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_plotted)  #97 (line in Coconut source)


@_coconut_tco  #102 (line in Coconut source)
def _added(p: T.Any, wrap: _coconut.typing.Callable[[T.Any], T.Any]) -> StateT[T.Any, T.Any, Unit]:  #102 (line in Coconut source)
    return _coconut_tail_call_of(StateT.__pure__(()).__bind__(lambda _: _plotted(p)).__bind__)(  #103 (line in Coconut source)
        lambda x: modify(lambda l: l._replace(plots=[*l.plots, wrap(toPlot(x))])))  #104 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_added)  #102 (line in Coconut source)


@_coconut_tco  #108 (line in Coconut source)
def plot(p: T.Any) -> EC[Layout, Unit]:  #108 (line in Coconut source)
    """
    plot :: ToPlot p => EC (Layout x y) (p x y) -> EC (Layout x y) ()
    -- adds a plot. It can also be given one that wasn't made in EC
    """  #112 (line in Coconut source)
    return _coconut_tail_call_of(_added)(p, ident)  #113 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(plot)  #108 (line in Coconut source)


@_coconut_tco  #116 (line in Coconut source)
def plotLeft(p: T.Any) -> EC[LayoutLR, Unit]:  #116 (line in Coconut source)
    """
    plotLeft :: ToPlot p => EC (LayoutLR x y1 y2) (p x y1) -> EC (LayoutLR x y1 y2) ()
    -- adds a plot for the axis on the left
    """  #120 (line in Coconut source)
    return _coconut_tail_call_of(_added)(p, Left)  #121 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(plotLeft)  #116 (line in Coconut source)


@_coconut_tco  #124 (line in Coconut source)
def plotRight(p: T.Any) -> EC[LayoutLR, Unit]:  #124 (line in Coconut source)
    """
    plotRight :: ToPlot p => EC (LayoutLR x y1 y2) (p x y2) -> EC (LayoutLR x y1 y2) ()
    """  #127 (line in Coconut source)
    return _coconut_tail_call_of(_added)(p, Right)  #128 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(plotRight)  #124 (line in Coconut source)


__all__ = [  #131 (line in Coconut source)
    "CState",  #132 (line in Coconut source)
    "colors",  #133 (line in Coconut source)
    "shapes",  #134 (line in Coconut source)
    "EC",  #135 (line in Coconut source)
    "execEC",  #136 (line in Coconut source)
    "liftEC",  #137 (line in Coconut source)
    "liftCState",  #138 (line in Coconut source)
    "takeColor",  #139 (line in Coconut source)
    "takeShape",  #140 (line in Coconut source)
    "plot",  #141 (line in Coconut source)
    "plotLeft",  #142 (line in Coconut source)
    "plotRight"]  #143 (line in Coconut source)
