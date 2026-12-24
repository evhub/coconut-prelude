#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x789fb657

# Compiled with Coconut version 3.4.0-post_dev37
# This file was compiled from ../../../prelude-source/Data/Profunctor/Composition.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.Profunctor.Composition (the profunctors package): profunctors one after
the other, without needing a Category, and what's between them unknown.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev37', '39', True)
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



if TYPE_CHECKING:  #6 (line in Coconut source)
    import typing as T  #6 (line in Coconut source)
else:  #6 (line in Coconut source)
    try:  #6 (line in Coconut source)
        T = _coconut.typing  #6 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #6 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #6 (line in Coconut source)

from prelude.base.classes import fmap  #8 (line in Coconut source)
from prelude.base.newtype import Wrapper  #9 (line in Coconut source)
from prelude.Control.Arrow import Kleisli  #10 (line in Coconut source)
from prelude.Control.Category import dot  #11 (line in Coconut source)
from prelude.Control.Comonad import Cokleisli  #12 (line in Coconut source)
from prelude.Control.Lens.Iso import iso  #13 (line in Coconut source)
from prelude.Data.Functor.Compose import Compose  #14 (line in Coconut source)
from prelude.Data.Profunctor import Costar  #15 (line in Coconut source)
from prelude.Data.Profunctor import Star  #15 (line in Coconut source)
from prelude.Data.Profunctor import lmap  #15 (line in Coconut source)
from prelude.Data.Profunctor import rmap  #15 (line in Coconut source)
from prelude.Data.Profunctor import traverseP  #15 (line in Coconut source)
from prelude.Data.Profunctor.Internal import Rmapped  #16 (line in Coconut source)
from prelude.Data.Profunctor.Internal import Within  #16 (line in Coconut source)
from prelude.Data.Profunctor.Rep import cotabulate  #17 (line in Coconut source)
from prelude.Data.Profunctor.Rep import tabulate  #17 (line in Coconut source)
from prelude.Data.Profunctor.Rep import unfirstCorep  #17 (line in Coconut source)
from prelude.Data.Profunctor.Rep import unsecondCorep  #17 (line in Coconut source)
from prelude.Data.Profunctor.Sieve import cosieve  #18 (line in Coconut source)
from prelude.Data.Profunctor.Sieve import sieve  #18 (line in Coconut source)
from prelude.Data.Profunctor.Traversing import wandering  #19 (line in Coconut source)


class Procompose(_coconut.typing.NamedTuple("Procompose", [("outer", 'T.Any'), ("inner", 'T.Any')]), Within, Rmapped):  #22 (line in Coconut source)
    """
    data Procompose p q d c = forall x. Procompose (p x c) (q d x)
    -- inner, and then outer; whatever kind of profunctor both of them are
    """  #26 (line in Coconut source)

    __slots__ = ()  #22 (line in Coconut source)
    _coconut_is_data = True  #22 (line in Coconut source)
    __match_args__ = ('outer', 'inner')  #22 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #22 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #22 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #22 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #22 (line in Coconut source)
    def __eq__(self, other):  #22 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #22 (line in Coconut source)
    def __hash__(self):  #22 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #22 (line in Coconut source)
    if not TYPE_CHECKING:  #22 (line in Coconut source)
        outer: T.Any  #22 (line in Coconut source)
        inner: T.Any  #22 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #22 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #22 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #22 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #22 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #22 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (outer, inner,) = _coconut.data_field_getters(2)  #22 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #22 (line in Coconut source)

    def __within__(self, func: _coconut.typing.Callable[[T.Any], T.Any]) -> Procompose:  #28 (line in Coconut source)
        return Procompose(func(self.outer), func(self.inner))  #28 (line in Coconut source)


    def __dimap__(self, f: _coconut.typing.Callable[[T.Any], T.Any], g: _coconut.typing.Callable[[T.Any], T.Any]) -> Procompose:  #30 (line in Coconut source)
        return Procompose(rmap(g, self.outer), lmap(f, self.inner))  #31 (line in Coconut source)


    @_coconut_tco  #33 (line in Coconut source)
    def __wander__(self, trav: T.Any) -> T.Any:  #33 (line in Coconut source)
        return _coconut_tail_call_of(wandering)(trav, _coconut.operator.methodcaller("__within__", traverseP), self)  #33 (line in Coconut source)


    @_coconut_tco  #35 (line in Coconut source)
    def __unfirst__(self) -> T.Any:  #35 (line in Coconut source)
        return _coconut_tail_call_of(unfirstCorep)(self)  #35 (line in Coconut source)


    @_coconut_tco  #37 (line in Coconut source)
    def __unsecond__(self) -> T.Any:  #37 (line in Coconut source)
        return _coconut_tail_call_of(unsecondCorep)(self)  #37 (line in Coconut source)


    @_coconut_tco  #39 (line in Coconut source)
    def __sieve__(self, x: T.Any) -> Compose:  #39 (line in Coconut source)
        return _coconut_tail_call_of(Compose)(fmap(_coconut_partial(sieve, self.outer), sieve(self.inner, x)))  #39 (line in Coconut source)


    @_coconut_tco  #41 (line in Coconut source)
    def __cosieve__(self, xs: Compose) -> T.Any:  #41 (line in Coconut source)
        return _coconut_tail_call_of(cosieve)(self.outer, fmap(_coconut_partial(cosieve, self.inner), xs.getCompose))  #41 (line in Coconut source)


    def __tabulateP__(self, func: _coconut.typing.Callable[[T.Any], Compose]) -> Procompose:  #43 (line in Coconut source)
        return Procompose(tabulate(self.outer, ident), tabulate(self.inner, _coconut_base_compose(func, (((lambda _coconut_obj: _coconut_obj.getCompose) if TYPE_CHECKING else _coconut.operator.attrgetter("getCompose")), 0, False))))  #44 (line in Coconut source)


    def __cotabulate__(self, func: _coconut.typing.Callable[[Compose], T.Any]) -> Procompose:  #46 (line in Coconut source)
        return Procompose(cotabulate(self.outer, _coconut_base_compose(Compose, (func, 0, False))), cotabulate(self.inner, ident))  #47 (line in Coconut source)


    def __bifmap__(self, nat: _coconut.typing.Callable[[T.Any], T.Any]) -> Procompose:  #49 (line in Coconut source)
        return Procompose(self.outer, nat(self.inner))  #49 (line in Coconut source)

# (for a Category)

    @staticmethod  #52 (line in Coconut source)
    def __bireturn__(q: T.Any) -> Procompose:  #53 (line in Coconut source)
        return Procompose(ident, q)  #53 (line in Coconut source)


    def __bibind__(self, func: _coconut.typing.Callable[[T.Any], Procompose]) -> Procompose:  #55 (line in Coconut source)
        _coconut_where_inside_0 = func(self.inner)  #57 (line in Coconut source)

        return Procompose(dot(self.outer, _coconut_where_inside_0.outer), _coconut_where_inside_0.inner)  #56 (line in Coconut source)


    @_coconut_tco  #59 (line in Coconut source)
    def __counit__(self) -> T.Any:  #59 (line in Coconut source)
        return _coconut_tail_call_of(decomposeRift)(self)  #59 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('outer', 'inner'))  #59 (line in Coconut source)

@_coconut_tco  #62 (line in Coconut source)
def procomposed(m: Procompose) -> T.Any:  #62 (line in Coconut source)
    """
    procomposed :: Category p => Procompose p p a b -> p a b
    """  #65 (line in Coconut source)
    return _coconut_tail_call_of(dot)(m.outer, m.inner)  #66 (line in Coconut source)


#: idl :: Profunctor q => Iso (Procompose (->) q d c) (Procompose (->) r d' c') (q d c) (r d' c')
if not TYPE_CHECKING: _coconut_lazy_annotate_def(procomposed)  #62 (line in Coconut source)


idl = iso(lambda m: rmap(m.outer, m.inner), _coconut_partial(Procompose, ident))  #70 (line in Coconut source)

#: idr :: Profunctor q => Iso (Procompose q (->) d c) (Procompose r (->) d' c') (q d c) (r d' c')
idr = iso(lambda m: lmap(m.inner, m.outer), _coconut_complex_partial(Procompose, {1: ident}, 2, ()))  #73 (line in Coconut source)

#: assoc :: Iso (Procompose p (Procompose q r) a b) (Procompose x (Procompose y z) a b) (Procompose (Procompose p q) r a b) (Procompose (Procompose x y) z a b)
assoc = iso(  #76 (line in Coconut source)
    lambda m: Procompose(Procompose(m.outer, m.inner.outer), m.inner.inner),  #77 (line in Coconut source)
    lambda m: Procompose(m.outer.outer, Procompose(m.outer.inner, m.inner)))  #78 (line in Coconut source)

#: stars :: Functor g => Iso (Procompose (Star f) (Star g) d c) (Procompose (Star f') (Star g') d' c') (Star (Compose g f) d c) (Star (Compose g' f') d' c')
stars = iso(  #82 (line in Coconut source)
    lambda m: Star(_coconut_base_compose(m.inner.runStar, (_coconut_partial(fmap, m.outer.runStar), 0, False), (Compose, 0, False))),  #83 (line in Coconut source)
    lambda p: Procompose(Star(ident), Star(_coconut_base_compose(p.runStar, (((lambda _coconut_obj: _coconut_obj.getCompose) if TYPE_CHECKING else _coconut.operator.attrgetter("getCompose")), 0, False)))))  #84 (line in Coconut source)

#: kleislis :: Monad g => Iso (Procompose (Kleisli f) (Kleisli g) d c) (Procompose (Kleisli f') (Kleisli g') d' c') (Kleisli (Compose g f) d c) (Kleisli (Compose g' f') d' c')
kleislis = iso(  #88 (line in Coconut source)
    lambda m: Kleisli(_coconut_base_compose(m.inner.runKleisli, (_coconut_partial(fmap, m.outer.runKleisli), 0, False), (Compose, 0, False))),  #89 (line in Coconut source)
    lambda p: Procompose(Kleisli(ident), Kleisli(_coconut_base_compose(p.runKleisli, (((lambda _coconut_obj: _coconut_obj.getCompose) if TYPE_CHECKING else _coconut.operator.attrgetter("getCompose")), 0, False)))))  #90 (line in Coconut source)

#: costars :: Functor f => Iso (Procompose (Costar f) (Costar g) d c) (Procompose (Costar f') (Costar g') d' c') (Costar (Compose f g) d c) (Costar (Compose f' g') d' c')
costars = iso(  #94 (line in Coconut source)
    lambda m: Costar(_coconut_base_compose(((lambda _coconut_obj: _coconut_obj.getCompose) if TYPE_CHECKING else _coconut.operator.attrgetter("getCompose")), (_coconut_partial(fmap, m.inner.runCostar), 0, False), (m.outer.runCostar, 0, False))),  #95 (line in Coconut source)
    lambda p: Procompose(Costar(_coconut_base_compose(Compose, (p.runCostar, 0, False))), Costar(ident)))  #96 (line in Coconut source)

#: cokleislis :: Functor f => Iso (Procompose (Cokleisli f) (Cokleisli g) d c) (Procompose (Cokleisli f') (Cokleisli g') d' c') (Cokleisli (Compose f g) d c) (Cokleisli (Compose f' g') d' c')
cokleislis = iso(  #100 (line in Coconut source)
    lambda m: Cokleisli(_coconut_base_compose(((lambda _coconut_obj: _coconut_obj.getCompose) if TYPE_CHECKING else _coconut.operator.attrgetter("getCompose")), (_coconut_partial(fmap, m.inner.runCokleisli), 0, False), (m.outer.runCokleisli, 0, False))),  #101 (line in Coconut source)
    lambda p: Procompose(Cokleisli(_coconut_base_compose(Compose, (p.runCokleisli, 0, False))), Cokleisli(ident)))  #102 (line in Coconut source)


class Rift(_coconut.typing.NamedTuple("Rift", [("runRift", '_coconut.typing.Callable[[T.Any], T.Any]')]), Rmapped, Wrapper):  #106 (line in Coconut source)
    """
    newtype Rift p q a b = Rift {runRift :: forall x. p b x -> q a x}
    -- the right Kan lift: what there is to go before p to get q
    """  #110 (line in Coconut source)

    __slots__ = ()  #106 (line in Coconut source)
    _coconut_is_data = True  #106 (line in Coconut source)
    __match_args__ = ('runRift',)  #106 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #106 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #106 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #106 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #106 (line in Coconut source)
    def __eq__(self, other):  #106 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #106 (line in Coconut source)
    def __hash__(self):  #106 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #106 (line in Coconut source)
    if not TYPE_CHECKING:  #106 (line in Coconut source)
        runRift: _coconut.typing.Callable[[T.Any], T.Any]  #106 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #106 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #106 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #106 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #106 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #106 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (runRift,) = _coconut.data_field_getters(1)  #106 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #106 (line in Coconut source)

    def __dimap__(self, f: _coconut.typing.Callable[[T.Any], T.Any], g: _coconut.typing.Callable[[T.Any], T.Any]) -> Rift:  #112 (line in Coconut source)
        return Rift(lambda p: lmap(f, self.runRift(lmap(g, p))))  #113 (line in Coconut source)


    @staticmethod  #115 (line in Coconut source)
    def __arr__(func: _coconut.typing.Callable[[T.Any], T.Any]) -> Rift:  #116 (line in Coconut source)
        return Rift(_coconut_partial(lmap, func))  #116 (line in Coconut source)


    def __andThen__(self, other: Rift) -> Rift:  #118 (line in Coconut source)
        return Rift(_coconut_base_compose(other.runRift, (self.runRift, 0, False)))  #118 (line in Coconut source)


    def __bifmap__(self, nat: _coconut.typing.Callable[[T.Any], T.Any]) -> Rift:  #120 (line in Coconut source)
        return Rift(_coconut_base_compose(self.runRift, (nat, 0, False)))  #120 (line in Coconut source)

# (for a Category)

    @_coconut_tco  #123 (line in Coconut source)
    def __biextract__(self) -> T.Any:  #123 (line in Coconut source)
        return _coconut_tail_call_of(self.runRift)(ident)  #123 (line in Coconut source)


    def __biextend__(self, func: _coconut.typing.Callable[[Rift], T.Any]) -> Rift:  #125 (line in Coconut source)
        return Rift(lambda p: func(Rift(lambda q: self.runRift(dot(q, p)))))  #125 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('runRift',))  #125 (line in Coconut source)

runRift = ((lambda _coconut_obj: _coconut_obj.runRift) if TYPE_CHECKING else _coconut.operator.attrgetter("runRift"))  #128 (line in Coconut source)


@_coconut_tco  #131 (line in Coconut source)
def decomposeRift(m: Procompose) -> T.Any:  #131 (line in Coconut source)
    """
    decomposeRift :: Procompose p (Rift p q) :-> q
    """  #134 (line in Coconut source)
    return _coconut_tail_call_of(m.inner.runRift)(m.outer)  #135 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(decomposeRift)  #131 (line in Coconut source)


def eta(func: _coconut.typing.Callable[[T.Any], T.Any]) -> _coconut.typing.Callable[[T.Any], T.Any]:  #138 (line in Coconut source)
    """
    eta :: (Profunctor p, Category p) => (->) :-> p
    -- a function is lifted into whichever Category it's used with, so this is ident
    """  #142 (line in Coconut source)
    return func  #143 (line in Coconut source)


#: mu :: Category p => Procompose p p :-> p
if not TYPE_CHECKING: _coconut_lazy_annotate_def(eta)  #138 (line in Coconut source)


mu = procomposed  #147 (line in Coconut source)


__all__ = [  #150 (line in Coconut source)
    "Procompose",  #151 (line in Coconut source)
    "procomposed",  #152 (line in Coconut source)
    "idl",  #153 (line in Coconut source)
    "idr",  #154 (line in Coconut source)
    "assoc",  #155 (line in Coconut source)
    "eta",  #156 (line in Coconut source)
    "mu",  #157 (line in Coconut source)
    "stars",  #158 (line in Coconut source)
    "kleislis",  #159 (line in Coconut source)
    "costars",  #160 (line in Coconut source)
    "cokleislis",  #161 (line in Coconut source)
    "Rift",  #162 (line in Coconut source)
    "runRift",  #163 (line in Coconut source)
    "decomposeRift"]  #164 (line in Coconut source)
