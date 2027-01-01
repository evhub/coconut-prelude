#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x2a835ffa

# Compiled with Coconut version 3.4.0-post_dev142
# This file was compiled from ../../../../prelude-source/Diagrams/TwoD/Layout/Constrained.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Diagrams.TwoD.Layout.Constrained (the diagrams-contrib package): diagrams laid
out by saying what has to be true of their places and sizes, in linear
equations, and in any order.

    @do
    async def picture() -> Constrained[Unit]:
        c, s, t = await newDias([circle(1), square(1), triangle(1)])
        await constrainWith(hcat_$(CatOpts(sep=0.5)), [c, s])
        await sameX(s, t)
        return yOf(t) ==== yOf(c) + 2

    layout(picture())

Whatever the equations don't say is chosen: scales are 1 if they can be, and
then coordinates 0.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev142', '39', True)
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



if TYPE_CHECKING:  #19 (line in Coconut source)
    import typing as T  #19 (line in Coconut source)
else:  #19 (line in Coconut source)
    try:  #19 (line in Coconut source)
        T = _coconut.typing  #19 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #19 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #19 (line in Coconut source)

from prelude.base.classes import bind  #21 (line in Coconut source)
from prelude.base.classes import mconcat  #21 (line in Coconut source)
from prelude.base.classes import pure  #21 (line in Coconut source)
from prelude.base.classes import seqM  #21 (line in Coconut source)
from prelude.base.deriving import deriving  #22 (line in Coconut source)
from prelude.base.deriving import Ord  #22 (line in Coconut source)
from prelude.base.do_notation import do  #23 (line in Coconut source)
from prelude.base.types import Either  #24 (line in Coconut source)
from prelude.base.types import error  #24 (line in Coconut source)
from prelude.base.types import Left  #24 (line in Coconut source)
from prelude.base.types import Right  #24 (line in Coconut source)
from prelude.base.types import Unit  #24 (line in Coconut source)
from prelude.Control.Monad import mapM  #25 (line in Coconut source)
from prelude.Control.Monad import sequence_  #25 (line in Coconut source)
from prelude.Control.Monad.State import gets  #26 (line in Coconut source)
from prelude.Control.Monad.State import modify  #26 (line in Coconut source)
from prelude.Control.Monad.State import runState  #26 (line in Coconut source)
from prelude.Control.Monad.State import State  #26 (line in Coconut source)
from prelude.Control.Monad.State import state  #26 (line in Coconut source)
from prelude.Diagrams.Core.Envelope import envelopeP  #27 (line in Coconut source)
from prelude.Diagrams.Core.Envelope import getEnvelope  #27 (line in Coconut source)
from prelude.Diagrams.Core.Points import origin  #28 (line in Coconut source)
from prelude.Diagrams.Core.Transform import scale  #29 (line in Coconut source)
from prelude.Diagrams.Core.Transform import translate  #29 (line in Coconut source)
from prelude.Diagrams.Core.Types import QDiagram  #30 (line in Coconut source)
from prelude.Diagrams.Direction import Direction  #31 (line in Coconut source)
from prelude.Diagrams.Direction import fromDirection  #31 (line in Coconut source)
from prelude.Diagrams.Located import at  #32 (line in Coconut source)
from prelude.Linear.Affine import P  #33 (line in Coconut source)
from prelude.Linear.Affine import Point  #33 (line in Coconut source)
from prelude.Linear.V2 import V2  #34 (line in Coconut source)
from prelude.Math.MFSolve import addEquation  #35 (line in Coconut source)
from prelude.Math.MFSolve import Dependencies  #35 (line in Coconut source)
from prelude.Math.MFSolve import DepError  #35 (line in Coconut source)
from prelude.Math.MFSolve import Expr  #35 (line in Coconut source)
from prelude.Math.MFSolve import getKnown  #35 (line in Coconut source)
from prelude.Math.MFSolve import makeConstant  #35 (line in Coconut source)
from prelude.Math.MFSolve import makeVariable  #35 (line in Coconut source)
from prelude.Math.MFSolve import noDeps  #35 (line in Coconut source)
from prelude.Math.MFSolve import RedundantEq  #35 (line in Coconut source)


@deriving(Ord)  #48 (line in Coconut source)
class DiaID(_coconut.NamedTuple("DiaID", [("number", 'int')])):  #49 (line in Coconut source)
    """
    newtype DiaID s = DiaID Int
    -- a diagram that's in the layout
    """  #53 (line in Coconut source)


    #: -- a variable: the diagram that it's about (or -1), its name, and S, X, or Y for its type
    __slots__ = ()  #49 (line in Coconut source)
    _coconut_is_data = True  #49 (line in Coconut source)
    __match_args__ = ('number',)  #49 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #49 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #49 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #49 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #49 (line in Coconut source)
    def __eq__(self, other):  #49 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #49 (line in Coconut source)
    def __hash__(self):  #49 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #49 (line in Coconut source)
    if not TYPE_CHECKING:  #49 (line in Coconut source)
        number: int  #49 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #49 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #49 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #49 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #49 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #49 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (number,) = _coconut.data_field_getters(1)  #49 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #49 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('number',))  #49 (line in Coconut source)

if TYPE_CHECKING:  #57 (line in Coconut source)
    _Var = _coconut.TypeAliasType("_Var", '(_coconut.typing.Tuple[int, str, str])')  # type: _coconut.typing.TypeAlias  #57 (line in Coconut source)
else:  #57 (line in Coconut source)
    _Var = _coconut_type_alias('_Var', '(_coconut.typing.Tuple[int, str, str])', _coconut.globals())  #57 (line in Coconut source)



#: mkExpr :: n -> Expr s n
mkExpr = makeConstant  #61 (line in Coconut source)


class ConstrainedState(_coconut.NamedTuple("ConstrainedState", [("equations", '_coconut.typing.Sequence[Expr]'), ("varCounter", 'int'), ("diagrams", '_coconut.typing.Sequence[QDiagram]')])):  #64 (line in Coconut source)
    """
    data ConstrainedState s b n m
    """  #71 (line in Coconut source)


    #: type Constrained s b n m a = State (ConstrainedState s b n m) a
    __slots__ = ()  #64 (line in Coconut source)
    _coconut_is_data = True  #64 (line in Coconut source)
    __match_args__ = ('equations', 'varCounter', 'diagrams')  #64 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #64 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #64 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #64 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #64 (line in Coconut source)
    def __eq__(self, other):  #64 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #64 (line in Coconut source)
    def __hash__(self):  #64 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #64 (line in Coconut source)
    if not TYPE_CHECKING:  #64 (line in Coconut source)
        equations: _coconut.typing.Sequence[Expr]  #64 (line in Coconut source)
        varCounter: int  #64 (line in Coconut source)
        diagrams: _coconut.typing.Sequence[QDiagram]  #64 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #64 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #64 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #64 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #64 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #64 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (equations, varCounter, diagrams,) = _coconut.data_field_getters(3)  #64 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #64 (line in Coconut source)
    def __new__(cls,  #64 (line in Coconut source)
        equations: _coconut.typing.Sequence[Expr]=(),  #65 (line in Coconut source)
        varCounter: int=0,  #66 (line in Coconut source)
        diagrams: _coconut.typing.Sequence[QDiagram]=()):  #67 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (equations, varCounter, diagrams))  #64 (line in Coconut source)
    if not TYPE_CHECKING:  #64 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1], 2: __new__.__defaults__[2]}  #64 (line in Coconut source)
        _field_defaults = {"equations": __new__.__defaults__[0], "varCounter": __new__.__defaults__[1], "diagrams": __new__.__defaults__[2]}  #64 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('equations', 'varCounter', 'diagrams'))  #64 (line in Coconut source)

_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #75 (line in Coconut source)
if TYPE_CHECKING:  #75 (line in Coconut source)
    Constrained = _coconut.TypeAliasType("Constrained", 'State[ConstrainedState, _coconut_typevar_A_0]', type_params=(_coconut_typevar_A_0,))  # type: _coconut.typing.TypeAlias  #75 (line in Coconut source)
else:  #75 (line in Coconut source)
    Constrained = _coconut_type_alias('Constrained', 'State[ConstrainedState, _coconut_typevar_A_0]', _coconut.globals(), None, None, (_coconut_typevar_A_0,))  #75 (line in Coconut source)





@_coconut_tco  #83 (line in Coconut source)
def _coconut_op_U3d_U3d_U3d_U3d(x: T.Any, y: T.Any) -> Constrained[Unit]:  #83 (line in Coconut source)
    """
    (====) :: Expr s n -> Expr s n -> Constrained s b n m ()
    -- that two expressions, or numbers, are equal
    """  #87 (line in Coconut source)
    return _coconut_tail_call_of(_constrain)([x - y,])  #88 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U3d_U3d_U3d_U3d)  #83 (line in Coconut source)


@_coconut_tco  #91 (line in Coconut source)
def _coconut_op_U3d_U2e_U3d(p: Point, q: Point) -> Constrained[Unit]:  #91 (line in Coconut source)
    """
    (=.=) :: P2 (Expr s n) -> P2 (Expr s n) -> Constrained s b n m ()
    -- that two points are the same
    """  #95 (line in Coconut source)
    return _coconut_tail_call_of((_coconut_op_U3d_U5e_U3d))(p.unP, q.unP)  #96 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U3d_U2e_U3d)  #91 (line in Coconut source)


@_coconut_tco  #99 (line in Coconut source)
def _coconut_op_U3d_U5e_U3d(u: V2, v: V2) -> Constrained[Unit]:  #99 (line in Coconut source)
    """
    (=^=) :: V2 (Expr s n) -> V2 (Expr s n) -> Constrained s b n m ()
    -- that two vectors are the same
    """  #103 (line in Coconut source)
    return _coconut_tail_call_of(_constrain)([u.x - v.x, u.y - v.y])  #104 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U3d_U5e_U3d)  #99 (line in Coconut source)


@_coconut_tco  #107 (line in Coconut source)
def _constrain(es: _coconut.typing.Sequence[T.Any]) -> Constrained[Unit]:  #107 (line in Coconut source)
    return _coconut_tail_call_of(modify)(  #107 (line in Coconut source)
        lambda s: s._replace(  #108 (line in Coconut source)
            equations=(*s.equations, *(e + mkExpr(0) for e in es))))  #109 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_constrain)  #107 (line in Coconut source)


@_coconut_tco  #114 (line in Coconut source)
def newDia(dia: QDiagram) -> Constrained[DiaID]:  #114 (line in Coconut source)
    """
    newDia :: QDiagram b V2 n m -> Constrained s b n m (DiaID s)
    -- adds a diagram, which can move, but keeps its size
    """  #118 (line in Coconut source)
    return _coconut_tail_call_of((bind))(newScalableDia(dia), (lambda d: (seqM)(((_coconut_op_U3d_U3d_U3d_U3d)(scaleOf(d), 1)), pure(d))))  #119 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(newDia)  #114 (line in Coconut source)


@_coconut_tco  #122 (line in Coconut source)
def newScalableDia(dia: QDiagram) -> Constrained[DiaID]:  #122 (line in Coconut source)
    """
    newScalableDia :: QDiagram b V2 n m -> Constrained s b n m (DiaID s)
    """  #125 (line in Coconut source)
    return _coconut_tail_call_of(state)(  #126 (line in Coconut source)
        lambda s: (DiaID(len(s.diagrams)), s._replace(diagrams=(*s.diagrams, dia))))  #127 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(newScalableDia)  #122 (line in Coconut source)


@_coconut_tco  #131 (line in Coconut source)
def newDias(dias: _coconut.typing.Iterable[QDiagram]) -> Constrained[T.List[DiaID]]:  #131 (line in Coconut source)
    """
    newDias :: [QDiagram b V2 n m] -> Constrained s b n m [DiaID s]
    """  #134 (line in Coconut source)
    return _coconut_tail_call_of(mapM)(newDia, list(dias))  #135 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(newDias)  #131 (line in Coconut source)


@_coconut_tco  #138 (line in Coconut source)
def _variable(d: int, name: str, kind: str) -> Expr:  #138 (line in Coconut source)
    return _coconut_tail_call_of(makeVariable)((d, name, kind))  #138 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_variable)  #138 (line in Coconut source)


@_coconut_tco  #141 (line in Coconut source)
def centerOf(d: DiaID) -> Point:  #141 (line in Coconut source)
    """
    centerOf :: DiaID s -> P2 (Expr s n)
    -- where a diagram's origin is, which doesn't have to be in its middle
    """  #145 (line in Coconut source)
    return _coconut_tail_call_of(P)(V2(xOf(d), yOf(d)))  #146 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(centerOf)  #141 (line in Coconut source)


@_coconut_tco  #149 (line in Coconut source)
def xOf(d: DiaID) -> Expr:  #149 (line in Coconut source)
    """
    xOf :: DiaID s -> Expr s n
    """  #152 (line in Coconut source)
    return _coconut_tail_call_of(_variable)(d.number, "center", "X")  #153 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(xOf)  #149 (line in Coconut source)


@_coconut_tco  #156 (line in Coconut source)
def yOf(d: DiaID) -> Expr:  #156 (line in Coconut source)
    """
    yOf :: DiaID s -> Expr s n
    """  #159 (line in Coconut source)
    return _coconut_tail_call_of(_variable)(d.number, "center", "Y")  #160 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(yOf)  #156 (line in Coconut source)


@_coconut_tco  #163 (line in Coconut source)
def scaleOf(d: DiaID) -> Expr:  #163 (line in Coconut source)
    """
    scaleOf :: DiaID s -> Expr s n
    """  #166 (line in Coconut source)
    return _coconut_tail_call_of(_variable)(d.number, "scale", "S")  #167 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(scaleOf)  #163 (line in Coconut source)


@_coconut_tco  #170 (line in Coconut source)
def newPointOn(d: DiaID, getP: _coconut.typing.Callable[[QDiagram], Point]) -> Constrained[Point]:  #170 (line in Coconut source)
    """
    newPointOn :: DiaID s -> (QDiagram b V2 n m -> P2 n) -> Constrained s b n m (P2 (Expr s n))
    -- a point that goes where the diagram does, such as its corner
    """  #174 (line in Coconut source)
    return _coconut_tail_call_of(gets)(lambda s: _on(d, getP(s.diagrams[d.number])))  #175 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(newPointOn)  #170 (line in Coconut source)


@_coconut_tco  #178 (line in Coconut source)
def _on(d: DiaID, p: Point) -> Point:  #178 (line in Coconut source)
    return _coconut_tail_call_of(P)(  #178 (line in Coconut source)
        V2(xOf(d) + scaleOf(d) * p.unP.x, yOf(d) + scaleOf(d) * p.unP.y))  #179 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_on)  #178 (line in Coconut source)


def _count(s: ConstrainedState) -> (_coconut.typing.Tuple[int, ConstrainedState]):  #183 (line in Coconut source)
    return (s.varCounter, s._replace(varCounter=s.varCounter + 1))  #184 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_count)  #183 (line in Coconut source)


@_coconut_tco  #187 (line in Coconut source)
def newPoint() -> Constrained[Point]:  #187 (line in Coconut source)
    """
    newPoint :: Constrained s b n m (P2 (Expr s n))
    -- one that could be anywhere
    """  #191 (line in Coconut source)
    return _coconut_tail_call_of(state(_count).__fmap__)(  #192 (line in Coconut source)
        lambda n: P(V2(_variable(-1, f"a{n}", "X"), _variable(-1, f"a{n}", "Y"))))  #193 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(newPoint)  #187 (line in Coconut source)


@_coconut_tco  #197 (line in Coconut source)
def newScalar() -> Constrained[Expr]:  #197 (line in Coconut source)
    """
    newScalar :: Constrained s b n m (Expr s n)
    """  #200 (line in Coconut source)
    return _coconut_tail_call_of(state(_count).__fmap__)(lambda n: _variable(-1, f"s{n}", "S"))  #201 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(newScalar)  #197 (line in Coconut source)


@do  #204 (line in Coconut source)
@_coconut_lazy_annotated  #205 (line in Coconut source)
async def constrainWith(f: _coconut.typing.Callable[[T.Any], T.Any], hs: _coconut.typing.Sequence[DiaID]) -> Constrained[Unit]:  #205 (line in Coconut source)
    """
    constrainWith
        :: ([[Located (Envelope V2 n)]] -> [Located (Envelope V2 n)]) -> [DiaID s] -> Constrained s b n m ()
    -- puts diagrams beside each other as some function of a list would, such
    --  as hcat, or vcat_$(opts)
    """  #211 (line in Coconut source)
    dias = await gets(_coconut_partial(_diagrams_of, hs))  #212 (line in Coconut source)
    placed = f([[at(getEnvelope(dia), origin),] for dia in dias])  #213 (line in Coconut source)
    return sequence_([  #214 (line in Coconut source)
        _touching(h1, h2, x, y)  #215 (line in Coconut source)
        for (h1, h2), (x, y) in zip(windowsof(2, hs), windowsof(2, placed))])  #216 (line in Coconut source)



def _diagrams_of(hs: _coconut.typing.Sequence[DiaID], s: ConstrainedState) -> T.List[QDiagram]:  #220 (line in Coconut source)
    return [s.diagrams[h.number] for h in hs]  #221 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_diagrams_of)  #220 (line in Coconut source)


@_coconut_tco  #224 (line in Coconut source)
def _touching(h1: DiaID, h2: DiaID, x: T.Any, y: T.Any) -> Constrained[Unit]:  #224 (line in Coconut source)
    """Keeps what's between two located envelopes, on the line between their origins."""  #225 (line in Coconut source)
    offset = y.loc.unP - x.loc.unP  #226 (line in Coconut source)
    right, left = envelopeP(offset, x), envelopeP(-offset, y)  #227 (line in Coconut source)
    gap = left.unP - right.unP  #228 (line in Coconut source)
    there = _on(h1, P(right.unP - x.loc.unP)).unP  #229 (line in Coconut source)
    return _coconut_tail_call_of((_coconut_op_U3d_U2e_U3d))(P(V2(there.x + gap.x, there.y + gap.y)), _on(h2, P(left.unP - y.loc.unP)))  #230 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_touching)  #224 (line in Coconut source)


@_coconut_tco  #233 (line in Coconut source)
def sameX(h1: DiaID, h2: DiaID) -> Constrained[Unit]:  #233 (line in Coconut source)
    """
    sameX :: DiaID s -> DiaID s -> Constrained s b n m ()
    """  #236 (line in Coconut source)
    return _coconut_tail_call_of((_coconut_op_U3d_U3d_U3d_U3d))(xOf(h1), xOf(h2))  #237 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sameX)  #233 (line in Coconut source)


@_coconut_tco  #240 (line in Coconut source)
def sameY(h1: DiaID, h2: DiaID) -> Constrained[Unit]:  #240 (line in Coconut source)
    """
    sameY :: DiaID s -> DiaID s -> Constrained s b n m ()
    """  #243 (line in Coconut source)
    return _coconut_tail_call_of((_coconut_op_U3d_U3d_U3d_U3d))(yOf(h1), yOf(h2))  #244 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sameY)  #240 (line in Coconut source)


@_coconut_tco  #247 (line in Coconut source)
def allSame(xs: _coconut.typing.Sequence[Expr]) -> Constrained[Unit]:  #247 (line in Coconut source)
    """
    allSame :: [Expr s n] -> Constrained s b n m ()
    """  #250 (line in Coconut source)
    return _coconut_tail_call_of(sequence_)([(_coconut_op_U3d_U3d_U3d_U3d)(x, y) for x, y in windowsof(2, xs)])  #251 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(allSame)  #247 (line in Coconut source)


@_coconut_tco  #254 (line in Coconut source)
def constrainDir(d: Direction, p: Point, q: Point) -> Constrained[Unit]:  #254 (line in Coconut source)
    """
    constrainDir :: Direction V2 (Expr s n) -> P2 (Expr s n) -> P2 (Expr s n) -> Constrained s b n m ()
    -- that q is somewhere on the line through p in a direction
    """  #258 (line in Coconut source)
    _coconut_where_v_0 = fromDirection(d)  #262 (line in Coconut source)


    return _coconut_tail_call_of((bind))(newScalar(),  #259 (line in Coconut source)
        (lambda s: (_coconut_op_U3d_U2e_U3d)(P(V2(p.unP.x + s * _coconut_where_v_0.x, p.unP.y + s * _coconut_where_v_0.y)), q)))  #260 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(constrainDir)  #254 (line in Coconut source)


@_coconut_tco  #265 (line in Coconut source)
def along(d: Direction, ps: _coconut.typing.Sequence[Point]) -> Constrained[Unit]:  #265 (line in Coconut source)
    """
    along :: Direction V2 (Expr s n) -> [P2 (Expr s n)] -> Constrained s b n m ()
    -- that points are all on one line in a direction
    """  #269 (line in Coconut source)
    return _coconut_tail_call_of(sequence_)([constrainDir(d, p, q) for p, q in windowsof(2, ps)])  #270 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(along)  #265 (line in Coconut source)


def layout(m: Constrained[T.Any]) -> QDiagram:  #273 (line in Coconut source)
    """
    layout :: (forall s. Constrained s b n m a) -> QDiagram b V2 n m
    """  #276 (line in Coconut source)
    return runLayout(m)[1]  #277 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(layout)  #273 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #280 (line in Coconut source)

def runLayout(m: Constrained[_coconut_typevar_A_1]) -> (_coconut.typing.Tuple[_coconut_typevar_A_1, QDiagram]):  #280 (line in Coconut source)
    """
    runLayout :: (forall s. Constrained s b n m a) -> (a, QDiagram b V2 n m)
    """  #283 (line in Coconut source)
    x, s = runState(m, ConstrainedState())  #284 (line in Coconut source)
    solved = reduce(_solve, s.equations, noDeps)  #285 (line in Coconut source)
    ids = [DiaID(i) for i in range(len(s.diagrams))]  #286 (line in Coconut source)
    known = reduce(  #287 (line in Coconut source)
        _choose, [  #288 (line in Coconut source)
            *((_only_var(scaleOf(d)), 1) for d in ids),  #290 (line in Coconut source)
            *((_only_var(xOf(d)), 0) for d in ids),  #291 (line in Coconut source)
            *((_only_var(yOf(d)), 0) for d in ids)],  #292 (line in Coconut source)
        solved)  #294 (line in Coconut source)

    def value(e: Expr) -> float:  #297 (line in Coconut source)
        return known.linear[_only_var(e)].constant  #297 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(value, None, lambda: {"Expr": lambda: Expr, "float": lambda: float})  #297 (line in Coconut source)


    return (  #299 (line in Coconut source)
        x,  #300 (line in Coconut source)
        mconcat([  #301 (line in Coconut source)
            translate(V2(value(xOf(d)), value(yOf(d))), scale(value(scaleOf(d)), dia))  #302 (line in Coconut source)
            for d, dia in zip(ids, s.diagrams)]))  #303 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runLayout)  #280 (line in Coconut source)


def _only_var(e: Expr) -> _Var:  #308 (line in Coconut source)
    return e.linear.terms[0][0]  #308 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_only_var)  #308 (line in Coconut source)


@_coconut_tco  #311 (line in Coconut source)
def _solve(deps: Dependencies, e: Expr) -> Dependencies:  #311 (line in Coconut source)
    return _coconut_tail_call_of(_if_consistent)(deps, addEquation(deps, e))  #312 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_solve)  #311 (line in Coconut source)


if TYPE_CHECKING:  #315 (line in Coconut source)
    @_coconut_tco  #315 (line in Coconut source)
    def _if_consistent(deps: Dependencies, x: Either[DepError, Dependencies]) -> Dependencies:  #315 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #315 (line in Coconut source)
            if _coconut.isinstance(x, _coconut.unhandled_data_type(Right, 1)[0] or Right) or _coconut.isinstance(x, _coconut.unhandled_data_type(Left, 1)[0] or Left):  #315 (line in Coconut source)
                pass  #315 (line in Coconut source)
            else:  #315 (line in Coconut source)
                _coconut.match_must_be_total(x)  #315 (line in Coconut source)
        _coconut_case_fields_0 = _coconut_match_fields(None, Right, 'Right', 1)  # type: _coconut_matched_fields  #317 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, Left, 'Left', 1)  # type: _coconut_matched_fields  #318 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, RedundantEq, 'RedundantEq', 1)  # type: _coconut_matched_fields  #318 (line in Coconut source)
        _coconut_case_fields_3 = _coconut_match_fields(None, Left, 'Left', 1)  # type: _coconut_matched_fields  #319 (line in Coconut source)
        if _coconut.isinstance(x, Right):  #317 (line in Coconut source)
            solved = _coconut.data_fields_tuple(_coconut.fields_of(Right)(x))[0]  #317 (line in Coconut source)
            return solved  #317 (line in Coconut source)
        if _coconut.isinstance(x, Left) and _coconut.bool():  #318 (line in Coconut source)
            _coconut_case_item_0 = _coconut.data_fields_tuple(_coconut.fields_of(Left)(x))[0]  #318 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_0, RedundantEq)  #318 (line in Coconut source)
            return deps  #318 (line in Coconut source)
        if _coconut.isinstance(x, Left):  #319 (line in Coconut source)
            return error("overconstrained")  #319 (line in Coconut source)


        raise _coconut.NotImplementedError  #315 (line in Coconut source)
else:  #315 (line in Coconut source)
    @_coconut_tco  #315 (line in Coconut source)
    @_coconut_match_params('2 deps, x', {"deps": 'Dependencies', "x": 'Either[DepError, Dependencies]', "return": 'Dependencies'})  #315 (line in Coconut source)
    def _if_consistent(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #315 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #315 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #315 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #315 (line in Coconut source)
        if not TYPE_CHECKING:  #315 (line in Coconut source)
            _coconut_match_temp_0 = _coconut_sentinel  #315 (line in Coconut source)
        if not _coconut_match_check_0:  #317 (line in Coconut source)
            if _coconut_match_args_len == 2:  #317 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[1]  #317 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_1, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right)):  #317 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_fields(_coconut_match_temp_1, Right, 'Right', 1)  # type: _coconut_matched_fields  #317 (line in Coconut source)
                    if _coconut_match_temp_2 is not None:  #317 (line in Coconut source)
                        _coconut_match_set_name_solved = _coconut_match_temp_2[0]  #317 (line in Coconut source)
                        if not _coconut_match_kwargs:  #317 (line in Coconut source)
                            _coconut_match_check_0 = True  #317 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_2 is None:  #317 (line in Coconut source)
                        _coconut_match_check_0 = None  #317 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_1, Right, 'Right', 1, ())  #317 (line in Coconut source)
            if _coconut_match_check_0:  #317 (line in Coconut source)
                solved = _coconut_match_set_name_solved  #317 (line in Coconut source)

                return solved  #317 (line in Coconut source)

        if not _coconut_match_check_0:  #318 (line in Coconut source)
            if not TYPE_CHECKING:  #318 (line in Coconut source)
                _coconut_case_fact_0 = (_coconut.isinstance(_coconut_match_args[1], Left if TYPE_CHECKING or _coconut_type(Left) is _coconut_type else _coconut_checkable(Left))) if _coconut_match_args_len == 2 else False  #318 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0:  #318 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("deps" not in _coconut_match_kwargs):  #318 (line in Coconut source)
                    _coconut_match_set_name_deps = _coconut_match_args[0]  #318 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_args[1]  #318 (line in Coconut source)
                    if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_3, Left if TYPE_CHECKING or _coconut_type(Left) is _coconut_type else _coconut_checkable(Left))):  #318 (line in Coconut source)
                        _coconut_match_temp_0 = _coconut_match_fields(_coconut_match_temp_3, Left, 'Left', 1)  # type: _coconut_matched_fields  #318 (line in Coconut source)
                        if _coconut_match_temp_0 is not None:  #318 (line in Coconut source)
                            _coconut_match_temp_4 = _coconut_match_temp_0[0]  #318 (line in Coconut source)
                            if _coconut.isinstance(_coconut_match_temp_4, RedundantEq if TYPE_CHECKING or _coconut_type(RedundantEq) is _coconut_type else _coconut_checkable(RedundantEq)):  #318 (line in Coconut source)
                                _coconut_match_temp_5 = _coconut_match_fields(_coconut_match_temp_4, RedundantEq, 'RedundantEq', 1)  # type: _coconut_matched_fields  #318 (line in Coconut source)
                                if _coconut_match_temp_5 is not None:  #318 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #318 (line in Coconut source)
                                        _coconut_match_check_0 = True  #318 (line in Coconut source)
                                elif not TYPE_CHECKING and _coconut_match_temp_5 is None:  #318 (line in Coconut source)
                                    _coconut_match_check_0 = None  #318 (line in Coconut source)
                                    _coconut_match_left_out_0 = (_coconut_match_temp_4, RedundantEq, 'RedundantEq', 1, ())  #318 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_0 is None:  #318 (line in Coconut source)
                            _coconut_match_check_0 = None  #318 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_3, Left, 'Left', 1, ())  #318 (line in Coconut source)
                if _coconut_match_check_0:  #318 (line in Coconut source)
                    deps = _coconut_match_set_name_deps  #318 (line in Coconut source)

                    return deps  #318 (line in Coconut source)

        if not _coconut_match_check_0:  #319 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0:  #319 (line in Coconut source)
                if _coconut_match_args_len == 2:  #319 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_args[1]  #319 (line in Coconut source)
                    if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_6, Left if TYPE_CHECKING or _coconut_type(Left) is _coconut_type else _coconut_checkable(Left))):  #319 (line in Coconut source)
                        _coconut_match_temp_7 = _coconut_match_fields(_coconut_match_temp_6, Left, 'Left', 1) if TYPE_CHECKING or _coconut_match_temp_0 is not _coconut_match_temp_6 else _coconut_match_temp_6  # type: _coconut_matched_fields  #319 (line in Coconut source)
                        if _coconut_match_temp_7 is not None:  #319 (line in Coconut source)
                            if not _coconut_match_kwargs:  #319 (line in Coconut source)
                                _coconut_match_check_0 = True  #319 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_7 is None:  #319 (line in Coconut source)
                            _coconut_match_check_0 = None  #319 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_6, Left, 'Left', 1, ())  #319 (line in Coconut source)
                if _coconut_match_check_0:  #319 (line in Coconut source)

                    return _coconut_tail_call_of(error)("overconstrained")  #319 (line in Coconut source)



        if not _coconut_match_check_0:  #315 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _if_consistent', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #315 (line in Coconut source)




@_coconut_tco  #322 (line in Coconut source)
def _choose(deps: Dependencies, choice: (_coconut.typing.Tuple[_Var, float])) -> Dependencies:  #322 (line in Coconut source)
    """Says what a variable is if nothing else does."""  #323 (line in Coconut source)
    v, value = choice  #324 (line in Coconut source)
    if (isinstance)(getKnown(v, deps), Right):  #327 (line in Coconut source)
        return deps  #327 (line in Coconut source)
    return _coconut_tail_call_of(_solve)(deps, makeVariable(v) - value)  #328 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_choose)  #322 (line in Coconut source)


__all__ = [  #332 (line in Coconut source)
    "allSame",  #333 (line in Coconut source)
    "along",  #334 (line in Coconut source)
    "centerOf",  #335 (line in Coconut source)
    "constrainDir",  #336 (line in Coconut source)
    "Constrained",  #337 (line in Coconut source)
    "ConstrainedState",  #338 (line in Coconut source)
    "constrainWith",  #339 (line in Coconut source)
    "DiaID",  #340 (line in Coconut source)
    "layout",  #341 (line in Coconut source)
    "mkExpr",  #342 (line in Coconut source)
    "newDia",  #343 (line in Coconut source)
    "newDias",  #344 (line in Coconut source)
    "newPoint",  #345 (line in Coconut source)
    "newPointOn",  #346 (line in Coconut source)
    "newScalableDia",  #347 (line in Coconut source)
    "newScalar",  #348 (line in Coconut source)
    "runLayout",  #349 (line in Coconut source)
    "sameX",  #350 (line in Coconut source)
    "sameY",  #351 (line in Coconut source)
    "scaleOf",  #352 (line in Coconut source)
    "xOf",  #353 (line in Coconut source)
    "yOf", "_coconut_op_U3d_U3d_U3d_U3d", "_coconut_op_U3d_U2e_U3d", "_coconut_op_U3d_U5e_U3d"]  #354 (line in Coconut source)
