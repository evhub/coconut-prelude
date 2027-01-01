#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xb40b169c

# Compiled with Coconut version 3.4.0-post_dev141
# This file was compiled from ../../prelude-source/Physics/ForceLayout.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Physics.ForceLayout (the force-layout package): a simulation of particles that
pull on each other and push each other away, which finds places for the
vertices of a graph (or for anything else).

    e = Ensemble(
        [
            ([(1, 2), (2, 3)], hookeForce$(0.05, 4)),   # springs of length 4
            ([(1, 2), (1, 3), (2, 3)], coulombForce$(1)),
        ],
        {1: initParticle(P(V2(2, 3))), 2: …, 3: …},
    )
    places = {i: p.pos for i, p in forceLayout(FLOpts(), e).particles.items()}

The points and vectors can be Linear's of any dimension.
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



if TYPE_CHECKING:  #18 (line in Coconut source)
    import typing as T  #18 (line in Coconut source)
else:  #18 (line in Coconut source)
    try:  #18 (line in Coconut source)
        T = _coconut.typing  #18 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #18 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #18 (line in Coconut source)

from prelude.Control.Lens.Lens import lens  #20 (line in Coconut source)
from prelude.Control.Lens.Type import Lens  #21 (line in Coconut source)
from prelude.base.types import Just  #22 (line in Coconut source)
from prelude.base.types import Maybe  #22 (line in Coconut source)
from prelude.base.types import Nothing  #22 (line in Coconut source)
from prelude.Linear.Affine import P  #23 (line in Coconut source)
from prelude.Linear.Metric import norm  #24 (line in Coconut source)
from prelude.Linear.Metric import quadrance  #24 (line in Coconut source)


@_coconut_tco  #27 (line in Coconut source)
def _field(name: str) -> Lens:  #27 (line in Coconut source)
    return _coconut_tail_call_of(lens)(  #27 (line in Coconut source)
        lambda x: getattr(x, name), lambda x, value: x._replace(**{name: value}))  #28 (line in Coconut source)


#: type PID = Int
#: -- what particles are called (here, it can be anything that a dictionary's key can)
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_field)  #27 (line in Coconut source)


if TYPE_CHECKING:  #34 (line in Coconut source)
    PID = _coconut.TypeAliasType("PID", 'T.Any')  # type: _coconut.typing.TypeAlias  #34 (line in Coconut source)
else:  #34 (line in Coconut source)
    PID = _coconut_type_alias('PID', 'T.Any', _coconut.globals())  #34 (line in Coconut source)


#: type Edge = (PID, PID)
if TYPE_CHECKING:  #37 (line in Coconut source)
    Edge = _coconut.TypeAliasType("Edge", '(_coconut.typing.Tuple[PID, PID])')  # type: _coconut.typing.TypeAlias  #37 (line in Coconut source)
else:  #37 (line in Coconut source)
    Edge = _coconut_type_alias('Edge', '(_coconut.typing.Tuple[PID, PID])', _coconut.globals())  #37 (line in Coconut source)


#: -- the force on the first of two points by the second
if TYPE_CHECKING:  #40 (line in Coconut source)
    _Force = _coconut.TypeAliasType("_Force", '_coconut.typing.Callable[[T.Any, T.Any], T.Any]')  # type: _coconut.typing.TypeAlias  #40 (line in Coconut source)
else:  #40 (line in Coconut source)
    _Force = _coconut_type_alias('_Force', '_coconut.typing.Callable[[T.Any, T.Any], T.Any]', _coconut.globals())  #40 (line in Coconut source)



class Particle(_coconut.NamedTuple("Particle", [("pos", 'T.Any'), ("vel", 'T.Any'), ("force", 'T.Any')])):  #43 (line in Coconut source)
    """
    data Particle v n = Particle {_pos :: Point v n, _vel :: v n, _force :: v n}
    """  #46 (line in Coconut source)


    __slots__ = ()  #43 (line in Coconut source)
    _coconut_is_data = True  #43 (line in Coconut source)
    __match_args__ = ('pos', 'vel', 'force')  #43 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #43 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #43 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #43 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #43 (line in Coconut source)
    def __eq__(self, other):  #43 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #43 (line in Coconut source)
    def __hash__(self):  #43 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #43 (line in Coconut source)
    if not TYPE_CHECKING:  #43 (line in Coconut source)
        pos: T.Any  #43 (line in Coconut source)
        vel: T.Any  #43 (line in Coconut source)
        force: T.Any  #43 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #43 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #43 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #43 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #43 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #43 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (pos, vel, force,) = _coconut.data_field_getters(3)  #43 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #43 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('pos', 'vel', 'force'))  #43 (line in Coconut source)

def initParticle(p: T.Any) -> Particle:  #49 (line in Coconut source)
    """
    initParticle :: Point v n -> Particle v n
    -- a particle that isn't moving
    """  #53 (line in Coconut source)
    _coconut_where_nowhere_0 = p.unP - p.unP  #55 (line in Coconut source)


    return Particle(p, _coconut_where_nowhere_0, _coconut_where_nowhere_0)  #54 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(initParticle)  #49 (line in Coconut source)


class Ensemble(_coconut.NamedTuple("Ensemble", [("forces", '_coconut.typing.Sequence[(_coconut.typing.Tuple[_coconut.typing.Sequence[Edge], _Force])]'), ("particles", 'T.Mapping[PID, Particle]')])):  #58 (line in Coconut source)
    """
    data Ensemble v n = Ensemble {_forces :: [([Edge], Point v n -> Point v n -> v n)], _particles :: Map PID (Particle v n)}
    -- particles, and which pairs of them each kind of force is between
    """  #62 (line in Coconut source)


    #: pos :: Lens' (Particle v n) (Point v n)
    __slots__ = ()  #58 (line in Coconut source)
    _coconut_is_data = True  #58 (line in Coconut source)
    __match_args__ = ('forces', 'particles')  #58 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #58 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #58 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #58 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #58 (line in Coconut source)
    def __eq__(self, other):  #58 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #58 (line in Coconut source)
    def __hash__(self):  #58 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #58 (line in Coconut source)
    if not TYPE_CHECKING:  #58 (line in Coconut source)
        forces: _coconut.typing.Sequence[(_coconut.typing.Tuple[_coconut.typing.Sequence[Edge], _Force])]  #58 (line in Coconut source)
        particles: T.Mapping[PID, Particle]  #58 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #58 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #58 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #58 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #58 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #58 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (forces, particles,) = _coconut.data_field_getters(2)  #58 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #58 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('forces', 'particles'))  #58 (line in Coconut source)

pos = _field("pos")  #66 (line in Coconut source)

#: vel :: Lens' (Particle v n) (v n)
vel = _field("vel")  #69 (line in Coconut source)

#: force :: Lens' (Particle v n) (v n)
force = _field("force")  #72 (line in Coconut source)

#: forces :: Lens' (Ensemble v n) [([Edge], Point v n -> Point v n -> v n)]
forces = _field("forces")  #75 (line in Coconut source)

#: particles :: Lens' (Ensemble v n) (Map PID (Particle v n))
particles = _field("particles")  #78 (line in Coconut source)


def particleStep(d: float, p: Particle) -> Particle:  #81 (line in Coconut source)
    """
    particleStep :: n -> Particle v n -> Particle v n
    -- moves a particle by what its velocity is after the force, where d is the damping
    """  #85 (line in Coconut source)
    _coconut_where_velocity_0 = (p.vel + p.force) * d  #87 (line in Coconut source)


    return Particle(P(p.pos.unP + _coconut_where_velocity_0), _coconut_where_velocity_0, p.force)  #86 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(particleStep)  #81 (line in Coconut source)


@_coconut_tco  #90 (line in Coconut source)
def recalcForces(e: Ensemble) -> Ensemble:  #90 (line in Coconut source)
    """
    recalcForces :: Ensemble v n -> Ensemble v n
    """  #93 (line in Coconut source)
    between = [  #94 (line in Coconut source)
        (i, j, func(e.particles[i].pos, e.particles[j].pos))  #95 (line in Coconut source)
        for pairs, func in e.forces  #96 (line in Coconut source)
        for i, j in pairs  #97 (line in Coconut source)
        if i in e.particles and j in e.particles]  #98 (line in Coconut source)
    pulls = collectby(  #100 (line in Coconut source)
        _coconut.operator.itemgetter((0)),  #101 (line in Coconut source)
        ((k, v) for i, j, f in between for k, v in ((i, f), (j, -f))),  #102 (line in Coconut source)
        _coconut.operator.itemgetter((1)),  #103 (line in Coconut source)
        reduce_func=(_coconut.operator.add))  #104 (line in Coconut source)
    return _coconut_tail_call_of(e._replace)(  #106 (line in Coconut source)
        particles=frozendict({  #107 (line in Coconut source)
            i: p._replace(force=pulls[i] if i in pulls else p.force - p.force)  #108 (line in Coconut source)
            for i, p in e.particles.items()}))  #109 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(recalcForces)  #90 (line in Coconut source)


@_coconut_tco  #114 (line in Coconut source)
def ensembleStep(d: float, e: Ensemble) -> Ensemble:  #114 (line in Coconut source)
    """
    ensembleStep :: n -> Ensemble v n -> Ensemble v n
    -- one step of the simulation
    """  #118 (line in Coconut source)
    _coconut_where_pulled_0 = recalcForces(e)  #124 (line in Coconut source)


    return _coconut_tail_call_of(_coconut_where_pulled_0._replace)(  #119 (line in Coconut source)
        particles=frozendict({  #120 (line in Coconut source)
            i: particleStep(d, p) for i, p in _coconut_where_pulled_0.particles.items()}))  #121 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(ensembleStep)  #114 (line in Coconut source)


def kineticEnergy(e: Ensemble) -> float:  #127 (line in Coconut source)
    """
    kineticEnergy :: Ensemble v n -> n
    """  #130 (line in Coconut source)
    return sum((quadrance(p.vel) for p in e.particles.values()))  #131 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(kineticEnergy)  #127 (line in Coconut source)


class FLOpts(_coconut.NamedTuple("FLOpts", [("damping", 'float'), ("energyLimit", 'Maybe[float]'), ("stepLimit", 'Maybe[int]')])):  #134 (line in Coconut source)
    """
    data ForceLayoutOpts n = FLOpts {_damping :: n, _energyLimit :: Maybe n, _stepLimit :: Maybe Int}
    -- how much of its speed a particle keeps at each step, the energy that the
    --  simulation stops below, and how many steps it takes at most
    """  #143 (line in Coconut source)

    __slots__ = ()  #134 (line in Coconut source)
    _coconut_is_data = True  #134 (line in Coconut source)
    __match_args__ = ('damping', 'energyLimit', 'stepLimit')  #134 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #134 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #134 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #134 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #134 (line in Coconut source)
    def __eq__(self, other):  #134 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #134 (line in Coconut source)
    def __hash__(self):  #134 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #134 (line in Coconut source)
    if not TYPE_CHECKING:  #134 (line in Coconut source)
        damping: float  #134 (line in Coconut source)
        energyLimit: Maybe[float]  #134 (line in Coconut source)
        stepLimit: Maybe[int]  #134 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #134 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #134 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #134 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #134 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #134 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (damping, energyLimit, stepLimit,) = _coconut.data_field_getters(3)  #134 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #134 (line in Coconut source)
    def __new__(cls,  #134 (line in Coconut source)
        damping: float=0.8,  #135 (line in Coconut source)
        energyLimit: Maybe[float]=Just(0.001),  #136 (line in Coconut source)
        stepLimit: Maybe[int]=Just(1000)):  #137 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (damping, energyLimit, stepLimit))  #134 (line in Coconut source)
    if not TYPE_CHECKING:  #134 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1], 2: __new__.__defaults__[2]}  #134 (line in Coconut source)
        _field_defaults = {"damping": __new__.__defaults__[0], "energyLimit": __new__.__defaults__[1], "stepLimit": __new__.__defaults__[2]}  #134 (line in Coconut source)

    @staticmethod  #145 (line in Coconut source)
    def __def__() -> FLOpts:  #146 (line in Coconut source)
        return FLOpts()  #146 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('damping', 'energyLimit', 'stepLimit'))  #146 (line in Coconut source)

if TYPE_CHECKING:  #149 (line in Coconut source)
    ForceLayoutOpts = _coconut.TypeAliasType("ForceLayoutOpts", 'FLOpts')  # type: _coconut.typing.TypeAlias  #149 (line in Coconut source)
else:  #149 (line in Coconut source)
    ForceLayoutOpts = _coconut_type_alias('ForceLayoutOpts', 'FLOpts', _coconut.globals())  #149 (line in Coconut source)


#: damping :: Lens' (ForceLayoutOpts n) n
damping = _field("damping")  #152 (line in Coconut source)

#: energyLimit :: Lens' (ForceLayoutOpts n) (Maybe n)
energyLimit = _field("energyLimit")  #155 (line in Coconut source)

#: stepLimit :: Lens' (ForceLayoutOpts n) (Maybe Int)
stepLimit = _field("stepLimit")  #158 (line in Coconut source)


def simulate(opts: ForceLayoutOpts, e: Ensemble) -> _coconut.typing.Iterable[Ensemble]:  #161 (line in Coconut source)
    """
    simulate :: ForceLayoutOpts n -> Ensemble v n -> [Ensemble v n]
    -- all of the steps until a limit is reached, starting with e
    """  #165 (line in Coconut source)
    steps = _coconut_iter_getitem(iterate(_coconut_partial(ensembleStep, opts.damping), e), _coconut.slice(1, None))  #166 (line in Coconut source)
    _coconut_case_match_to_0 = opts.stepLimit  #167 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #168 (line in Coconut source)
    if TYPE_CHECKING:  #168 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #168 (line in Coconut source)
        _coconut_match_set_name_n = _coconut.unmatched  #168 (line in Coconut source)
        n = _coconut.unmatched  #168 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #168 (line in Coconut source)
        _coconut_match_temp_0 = _coconut_match_fields(_coconut_case_match_to_0, Just, 'Just', 1)  # type: _coconut_matched_fields  #168 (line in Coconut source)
        if _coconut_match_temp_0 is not None:  #168 (line in Coconut source)
            _coconut_match_set_name_n = _coconut_match_temp_0[0]  #168 (line in Coconut source)
            _coconut_case_match_check_0 = True  #168 (line in Coconut source)
    if _coconut_case_match_check_0:  #168 (line in Coconut source)
        n = _coconut_match_set_name_n  #168 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #168 (line in Coconut source)
        if TYPE_CHECKING:  #168 (line in Coconut source)
            assert _coconut.isinstance(opts.stepLimit, Just)  #168 (line in Coconut source)
        limited = _coconut_iter_getitem(steps, _coconut.slice(None, n))  #168 (line in Coconut source)
    else:  #169 (line in Coconut source)
        if TYPE_CHECKING:  #169 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #169 (line in Coconut source)
            assert not _coconut.isinstance(opts.stepLimit, _coconut.unhandled_data_type(Just, 1)[0] or Just)  #169 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #169 (line in Coconut source)
            _coconut_match_temp_1 = _coconut_match_fields(_coconut_case_match_to_0, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #169 (line in Coconut source)
            if _coconut_match_temp_1 is not None:  #169 (line in Coconut source)
                _coconut_case_match_check_0 = True  #169 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #169 (line in Coconut source)
            if TYPE_CHECKING:  #169 (line in Coconut source)
                assert _coconut.isinstance(opts.stepLimit, Nothing)  #169 (line in Coconut source)
            limited = steps  #169 (line in Coconut source)
        else:  #167 (line in Coconut source)
            if TYPE_CHECKING:  #167 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #167 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Just, 1)[0] or Just) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #167 (line in Coconut source)
                    _coconut.match_already_handled()  #167 (line in Coconut source)
                else:  #167 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_case_match_to_0)  #167 (line in Coconut source)
                    _coconut.match_unhandled(_coconut_case_match_to_0)  #167 (line in Coconut source)

            if _coconut_case_match_check_0 is False:  #167 (line in Coconut source)
                raise _coconut_MatchError('limited = match opts.stepLimit:', _coconut_case_match_to_0)  #167 (line in Coconut source)

    return _coconut_chain(_coconut_lazy_list(_coconut_func() for _coconut_func in (lambda: (e,), lambda: takewhile(_coconut_partial(_moves, opts.energyLimit), limited))))  #170 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(simulate)  #161 (line in Coconut source)


if TYPE_CHECKING:  #173 (line in Coconut source)
    def _moves(limit: Maybe[float], e: Ensemble) -> bool:  #173 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #173 (line in Coconut source)
            if _coconut.isinstance(limit, _coconut.unhandled_data_type(Just, 1)[0] or Just) or _coconut.isinstance(limit, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #173 (line in Coconut source)
                pass  #173 (line in Coconut source)
            else:  #173 (line in Coconut source)
                _coconut.match_must_be_total(limit)  #173 (line in Coconut source)
        _coconut_case_fields_0 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #175 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #176 (line in Coconut source)
        if _coconut.isinstance(limit, Just):  #175 (line in Coconut source)
            least = _coconut.data_fields_tuple(_coconut.fields_of(Just)(limit))[0]  #175 (line in Coconut source)
            return least < kineticEnergy(e)  #175 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(Nothing, _coconut.typing.cast(Nothing, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #176 (line in Coconut source)
        if _coconut.is_instance(limit, _coconut_case_instance_0):  #176 (line in Coconut source)
            return True  #176 (line in Coconut source)


        raise _coconut.NotImplementedError  #173 (line in Coconut source)
else:  #173 (line in Coconut source)
    @_coconut_match_params('1 limit, e', {"limit": 'Maybe[float]', "e": 'Ensemble', "return": 'bool'})  #173 (line in Coconut source)
    def _moves(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #173 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #173 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #173 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #173 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #173 (line in Coconut source)
        if not _coconut_match_check_0:  #175 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #175 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("e" in _coconut_match_kwargs)):  #175 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0]  #175 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("e")  #175 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_2, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #175 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_fields(_coconut_match_temp_2, Just, 'Just', 1)  # type: _coconut_matched_fields  #175 (line in Coconut source)
                    _coconut_match_set_name_e = _coconut_match_temp_3  #175 (line in Coconut source)
                    if _coconut_match_temp_4 is not None:  #175 (line in Coconut source)
                        _coconut_match_set_name_least = _coconut_match_temp_4[0]  #175 (line in Coconut source)
                        if not _coconut_match_kwargs:  #175 (line in Coconut source)
                            _coconut_match_check_0 = True  #175 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_4 is None:  #175 (line in Coconut source)
                        _coconut_match_check_0 = None  #175 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_2, Just, 'Just', 1, ())  #175 (line in Coconut source)
            if _coconut_match_check_0:  #175 (line in Coconut source)
                least = _coconut_match_set_name_least  #175 (line in Coconut source)
                e = _coconut_match_set_name_e  #175 (line in Coconut source)

                return least < kineticEnergy(e)  #175 (line in Coconut source)

        if not _coconut_match_check_0:  #176 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #176 (line in Coconut source)
            if _coconut_match_args_len == 2:  #176 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[0]  #176 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_5, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #176 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_fields(_coconut_match_temp_5, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #176 (line in Coconut source)
                    if _coconut_match_temp_6 is not None:  #176 (line in Coconut source)
                        if not _coconut_match_kwargs:  #176 (line in Coconut source)
                            _coconut_match_check_0 = True  #176 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_6 is None:  #176 (line in Coconut source)
                        _coconut_match_check_0 = None  #176 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_5, Nothing, 'Nothing', 0, ())  #176 (line in Coconut source)
            if _coconut_match_check_0:  #176 (line in Coconut source)

                return True  #176 (line in Coconut source)



        if not _coconut_match_check_0:  #173 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _moves', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #173 (line in Coconut source)




def forceLayout(opts: ForceLayoutOpts, e: Ensemble) -> Ensemble:  #179 (line in Coconut source)
    """
    forceLayout :: ForceLayoutOpts n -> Ensemble v n -> Ensemble v n
    -- the last step of simulate
    """  #183 (line in Coconut source)
    return reduce(lambda _, later: later, simulate(opts, e))  #184 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(forceLayout)  #179 (line in Coconut source)


def distForce(func: _coconut.typing.Callable[[float], float], p: T.Any, q: T.Any) -> T.Any:  #187 (line in Coconut source)
    """
    distForce :: (n -> n) -> Point v n -> Point v n -> v n
    -- a force that only depends on how far apart two points are, which
    --  attracts them if it's positive. Points at the same place have no
    --  direction to go in, so there's no force between them here (in Haskell
    --  it isn't a number)
    """  #194 (line in Coconut source)
    between = q.unP - p.unP  #195 (line in Coconut source)
    d = norm(between)  #196 (line in Coconut source)
    return between * (func(d) / d) if d else between  #197 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(distForce)  #187 (line in Coconut source)


@_coconut_tco  #200 (line in Coconut source)
def hookeForce(k: float, l: float, p: T.Any, q: T.Any) -> T.Any:  #200 (line in Coconut source)
    """
    hookeForce :: n -> n -> Point v n -> Point v n -> v n
    -- a spring, with its constant and the length that it wants to have
    """  #204 (line in Coconut source)
    return _coconut_tail_call_of(distForce)(lambda d: k * (d - l), p, q)  #205 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hookeForce)  #200 (line in Coconut source)


@_coconut_tco  #208 (line in Coconut source)
def coulombForce(k: float, p: T.Any, q: T.Any) -> T.Any:  #208 (line in Coconut source)
    """
    coulombForce :: n -> Point v n -> Point v n -> v n
    -- what pushes things with the same charge apart
    """  #212 (line in Coconut source)
    return _coconut_tail_call_of(distForce)(lambda d: -k / (d * d), p, q)  #213 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(coulombForce)  #208 (line in Coconut source)


__all__ = [  #216 (line in Coconut source)
    "coulombForce",  #217 (line in Coconut source)
    "damping",  #218 (line in Coconut source)
    "distForce",  #219 (line in Coconut source)
    "Edge",  #220 (line in Coconut source)
    "energyLimit",  #221 (line in Coconut source)
    "Ensemble",  #222 (line in Coconut source)
    "ensembleStep",  #223 (line in Coconut source)
    "FLOpts",  #224 (line in Coconut source)
    "force",  #225 (line in Coconut source)
    "forceLayout",  #226 (line in Coconut source)
    "ForceLayoutOpts",  #227 (line in Coconut source)
    "forces",  #228 (line in Coconut source)
    "hookeForce",  #229 (line in Coconut source)
    "initParticle",  #230 (line in Coconut source)
    "kineticEnergy",  #231 (line in Coconut source)
    "Particle",  #232 (line in Coconut source)
    "particles",  #233 (line in Coconut source)
    "particleStep",  #234 (line in Coconut source)
    "PID",  #235 (line in Coconut source)
    "pos",  #236 (line in Coconut source)
    "recalcForces",  #237 (line in Coconut source)
    "simulate",  #238 (line in Coconut source)
    "stepLimit",  #239 (line in Coconut source)
    "vel"]  #240 (line in Coconut source)
