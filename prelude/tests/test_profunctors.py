#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x1afee8a3

# Compiled with Coconut version 3.4.0-post_dev39
# This file was compiled from ../../prelude-source/tests/test_profunctors.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""Tests for the modules of Data.Profunctor."""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev39', '39', True)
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



if TYPE_CHECKING:  #3 (line in Coconut source)
    import typing as T  #3 (line in Coconut source)
else:  #3 (line in Coconut source)
    try:  #3 (line in Coconut source)
        T = _coconut.typing  #3 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #3 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #3 (line in Coconut source)

from prelude.base.classes import alt  #5 (line in Coconut source)
from prelude.base.classes import asTypeOf  #5 (line in Coconut source)
from prelude.base.classes import fmap  #5 (line in Coconut source)
from prelude.base.classes import mappend  #5 (line in Coconut source)
from prelude.base.classes import pure  #5 (line in Coconut source)
from prelude.base.types import Either  #6 (line in Coconut source)
from prelude.base.types import Just  #6 (line in Coconut source)
from prelude.base.types import Left  #6 (line in Coconut source)
from prelude.base.types import Right  #6 (line in Coconut source)
from prelude.base.types import either  #6 (line in Coconut source)
from prelude.base.types import nothing  #6 (line in Coconut source)
from prelude.Control.Arrow import Kleisli  #7 (line in Coconut source)
from prelude.Control.Category import andThen  #8 (line in Coconut source)
from prelude.Control.Comonad import Cokleisli  #9 (line in Coconut source)
from prelude.Control.Lens import both  #10 (line in Coconut source)
from prelude.Control.Lens import over  #10 (line in Coconut source)
from prelude.Control.Lens import review  #10 (line in Coconut source)
from prelude.Control.Lens import view  #10 (line in Coconut source)
from prelude.Data.Bifunctor.Product import Pair  #11 (line in Coconut source)
from prelude.Data.Bifunctor.Sum import L2  #12 (line in Coconut source)
from prelude.Data.Bifunctor.Tannen import Tannen  #13 (line in Coconut source)
from prelude.Data.Functor.Compose import Compose  #14 (line in Coconut source)
from prelude.Data.Functor.Const import Const  #15 (line in Coconut source)
from prelude.Data.Functor.Identity import Identity  #16 (line in Coconut source)
from prelude.Data.Profunctor import Costar  #17 (line in Coconut source)
from prelude.Data.Profunctor import Forget  #17 (line in Coconut source)
from prelude.Data.Profunctor import Star  #17 (line in Coconut source)
from prelude.Data.Profunctor import closed  #17 (line in Coconut source)
from prelude.Data.Profunctor import dimap  #17 (line in Coconut source)
from prelude.Data.Profunctor import first_  #17 (line in Coconut source)
from prelude.Data.Profunctor import left_  #17 (line in Coconut source)
from prelude.Data.Profunctor import map_  #17 (line in Coconut source)
from prelude.Data.Profunctor import right_  #17 (line in Coconut source)
from prelude.Data.Profunctor import rmap  #17 (line in Coconut source)
from prelude.Data.Profunctor import roam  #17 (line in Coconut source)
from prelude.Data.Profunctor import second_  #17 (line in Coconut source)
from prelude.Data.Profunctor import traverseP  #17 (line in Coconut source)
from prelude.Data.Profunctor import unfirst  #17 (line in Coconut source)
from prelude.Data.Profunctor import unleft  #17 (line in Coconut source)
from prelude.Data.Profunctor import unright  #17 (line in Coconut source)
from prelude.Data.Profunctor import unsecond  #17 (line in Coconut source)
from prelude.Data.Profunctor import wander  #17 (line in Coconut source)
from prelude.Data.Profunctor.Adjunction import counit  #37 (line in Coconut source)
from prelude.Data.Profunctor.Adjunction import unit  #37 (line in Coconut source)
from prelude.Data.Profunctor.Cayley import Cayley  #38 (line in Coconut source)
from prelude.Data.Profunctor.Cayley import mapCayley  #38 (line in Coconut source)
from prelude.Data.Profunctor.Choice import CopastroSum  #39 (line in Coconut source)
from prelude.Data.Profunctor.Choice import CotambaraSum  #39 (line in Coconut source)
from prelude.Data.Profunctor.Choice import PastroSum  #39 (line in Coconut source)
from prelude.Data.Profunctor.Choice import TambaraSum  #39 (line in Coconut source)
from prelude.Data.Profunctor.Choice import cotambaraSum  #39 (line in Coconut source)
from prelude.Data.Profunctor.Choice import tambaraSum  #39 (line in Coconut source)
from prelude.Data.Profunctor.Choice import uncotambaraSum  #39 (line in Coconut source)
from prelude.Data.Profunctor.Choice import untambaraSum  #39 (line in Coconut source)
from prelude.Data.Profunctor.Closed import Closure  #49 (line in Coconut source)
from prelude.Data.Profunctor.Closed import Environment  #49 (line in Coconut source)
from prelude.Data.Profunctor.Closed import close  #49 (line in Coconut source)
from prelude.Data.Profunctor.Closed import unclose  #49 (line in Coconut source)
from prelude.Data.Profunctor.Composition import Procompose  #50 (line in Coconut source)
from prelude.Data.Profunctor.Composition import Rift  #50 (line in Coconut source)
from prelude.Data.Profunctor.Composition import assoc  #50 (line in Coconut source)
from prelude.Data.Profunctor.Composition import cokleislis  #50 (line in Coconut source)
from prelude.Data.Profunctor.Composition import costars  #50 (line in Coconut source)
from prelude.Data.Profunctor.Composition import decomposeRift  #50 (line in Coconut source)
from prelude.Data.Profunctor.Composition import eta  #50 (line in Coconut source)
from prelude.Data.Profunctor.Composition import idl  #50 (line in Coconut source)
from prelude.Data.Profunctor.Composition import idr  #50 (line in Coconut source)
from prelude.Data.Profunctor.Composition import kleislis  #50 (line in Coconut source)
from prelude.Data.Profunctor.Composition import mu  #50 (line in Coconut source)
from prelude.Data.Profunctor.Composition import procomposed  #50 (line in Coconut source)
from prelude.Data.Profunctor.Composition import stars  #50 (line in Coconut source)
from prelude.Data.Profunctor.Mapping import CofreeMapping  #65 (line in Coconut source)
from prelude.Data.Profunctor.Mapping import FreeMapping  #65 (line in Coconut source)
from prelude.Data.Profunctor.Mapping import wanderMapping  #65 (line in Coconut source)
from prelude.Data.Profunctor.Monad import produplicate  #66 (line in Coconut source)
from prelude.Data.Profunctor.Monad import proextract  #66 (line in Coconut source)
from prelude.Data.Profunctor.Monad import projoin  #66 (line in Coconut source)
from prelude.Data.Profunctor.Monad import promap  #66 (line in Coconut source)
from prelude.Data.Profunctor.Monad import proreturn  #66 (line in Coconut source)
from prelude.Data.Profunctor.Ran import Ran  #73 (line in Coconut source)
from prelude.Data.Profunctor.Ran import curryRan  #73 (line in Coconut source)
from prelude.Data.Profunctor.Ran import decomposeRan  #73 (line in Coconut source)
from prelude.Data.Profunctor.Ran import precomposeRan  #73 (line in Coconut source)
from prelude.Data.Profunctor.Ran import uncurryRan  #73 (line in Coconut source)
from prelude.Data.Profunctor.Rep import Coprep  #80 (line in Coconut source)
from prelude.Data.Profunctor.Rep import Prep  #80 (line in Coconut source)
from prelude.Data.Profunctor.Rep import closedCorep  #80 (line in Coconut source)
from prelude.Data.Profunctor.Rep import coprepAdj  #80 (line in Coconut source)
from prelude.Data.Profunctor.Rep import coprepCounit  #80 (line in Coconut source)
from prelude.Data.Profunctor.Rep import coprepUnit  #80 (line in Coconut source)
from prelude.Data.Profunctor.Rep import cotabulate  #80 (line in Coconut source)
from prelude.Data.Profunctor.Rep import cotabulated  #80 (line in Coconut source)
from prelude.Data.Profunctor.Rep import firstRep  #80 (line in Coconut source)
from prelude.Data.Profunctor.Rep import prepAdj  #80 (line in Coconut source)
from prelude.Data.Profunctor.Rep import prepCounit  #80 (line in Coconut source)
from prelude.Data.Profunctor.Rep import prepUnit  #80 (line in Coconut source)
from prelude.Data.Profunctor.Rep import secondRep  #80 (line in Coconut source)
from prelude.Data.Profunctor.Rep import tabulate  #80 (line in Coconut source)
from prelude.Data.Profunctor.Rep import tabulated  #80 (line in Coconut source)
from prelude.Data.Profunctor.Rep import uncoprepAdj  #80 (line in Coconut source)
from prelude.Data.Profunctor.Rep import unfirstCorep  #80 (line in Coconut source)
from prelude.Data.Profunctor.Rep import unprepAdj  #80 (line in Coconut source)
from prelude.Data.Profunctor.Rep import unsecondCorep  #80 (line in Coconut source)
from prelude.Data.Profunctor.Sieve import cosieve  #101 (line in Coconut source)
from prelude.Data.Profunctor.Sieve import sieve  #101 (line in Coconut source)
from prelude.Data.Profunctor.Strong import Copastro  #102 (line in Coconut source)
from prelude.Data.Profunctor.Strong import Cotambara  #102 (line in Coconut source)
from prelude.Data.Profunctor.Strong import Pastro  #102 (line in Coconut source)
from prelude.Data.Profunctor.Strong import Tambara  #102 (line in Coconut source)
from prelude.Data.Profunctor.Strong import cotambara  #102 (line in Coconut source)
from prelude.Data.Profunctor.Strong import pastro  #102 (line in Coconut source)
from prelude.Data.Profunctor.Strong import tambara  #102 (line in Coconut source)
from prelude.Data.Profunctor.Strong import uncotambara  #102 (line in Coconut source)
from prelude.Data.Profunctor.Strong import unpastro  #102 (line in Coconut source)
from prelude.Data.Profunctor.Strong import untambara  #102 (line in Coconut source)
from prelude.Data.Profunctor.Traversing import CofreeTraversing  #114 (line in Coconut source)
from prelude.Data.Profunctor.Traversing import FreeTraversing  #114 (line in Coconut source)
from prelude.Data.Profunctor.Traversing import firstTraversing  #114 (line in Coconut source)
from prelude.Data.Profunctor.Traversing import leftTraversing  #114 (line in Coconut source)
from prelude.Data.Profunctor.Traversing import lmapWandering  #114 (line in Coconut source)
from prelude.Data.Profunctor.Traversing import rightTraversing  #114 (line in Coconut source)
from prelude.Data.Profunctor.Traversing import rmapWandering  #114 (line in Coconut source)
from prelude.Data.Profunctor.Traversing import secondTraversing  #114 (line in Coconut source)
from prelude.Data.Profunctor.Yoneda import Coyoneda  #124 (line in Coconut source)
from prelude.Data.Profunctor.Yoneda import Yoneda  #124 (line in Coconut source)
from prelude.Data.Profunctor.Yoneda import duplicateYoneda  #124 (line in Coconut source)
from prelude.Data.Profunctor.Yoneda import extractYoneda  #124 (line in Coconut source)
from prelude.Data.Profunctor.Yoneda import joinCoyoneda  #124 (line in Coconut source)
from prelude.Data.Profunctor.Yoneda import returnCoyoneda  #124 (line in Coconut source)
from prelude.Data.Tagged import Tagged  #132 (line in Coconut source)
from .helpers import raised  #133 (line in Coconut source)

up = (_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ()))  #135 (line in Coconut source)

# the same function, as many kinds of profunctor, each with how to run it
@_coconut_tco  #138 (line in Coconut source)
def _coconut_lambda_0(x: T.Any):  #142 (line in Coconut source)
    return _coconut_tail_call_of(Just)(x + 1)  #142 (line in Coconut source)
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_0)  #138 (line in Coconut source)



WRAPPED = [  #138 (line in Coconut source)
    (up, ident),  #139 (line in Coconut source)
    (Star(lambda x: [x + 1,]), lambda p: _coconut_base_compose(p.runStar, (_coconut_complex_partial(asTypeOf, {1: []}, 2, ()), 0, False), (_coconut.operator.itemgetter((0)), 0, False))), (  #140 (line in Coconut source)
        Kleisli(_coconut_lambda_0),  #142 (line in Coconut source)
        lambda p: _coconut_base_compose(p.runKleisli, (_coconut_complex_partial(asTypeOf, {1: nothing}, 2, ()), 0, False), (((lambda _coconut_obj: _coconut_obj.x) if TYPE_CHECKING else _coconut.operator.attrgetter("x")), 0, False))),  #143 (line in Coconut source)
    (Tannen([up,]), lambda p: p.runTannen[0]),  #145 (line in Coconut source)
    (Pair(up, up), ((lambda _coconut_obj: _coconut_obj.right) if TYPE_CHECKING else _coconut.operator.attrgetter("right"))),  #146 (line in Coconut source)
    (L2(up), ((lambda _coconut_obj: _coconut_obj.x) if TYPE_CHECKING else _coconut.operator.attrgetter("x"))),  #147 (line in Coconut source)
    (Procompose(ident, up), procomposed), (  #148 (line in Coconut source)
        Procompose(Star(lambda x: [x,]), Star(lambda x: [x + 1,])),  #150 (line in Coconut source)
        lambda p: lambda x: ((asTypeOf)(sieve(p, x), Compose([[],]))).getCompose[0][0]),  #151 (line in Coconut source)
    (proreturn(Yoneda, up), extractYoneda),  #153 (line in Coconut source)
    (returnCoyoneda(up), proextract)]  #154 (line in Coconut source)


def test_strong_and_choice() -> None:  #158 (line in Coconut source)
    assert [run(dimap(int, str, p))("1") for p, run in WRAPPED] == ["2",] * len(WRAPPED)  #159 (line in Coconut source)
    assert [run(rmap(str, p))(1) for p, run in WRAPPED[1:]] == ["2",] * (len(WRAPPED) - 1)  #160 (line in Coconut source)
    assert [run(first_(p))((1, "a")) for p, run in WRAPPED] == [(2, "a"),] * len(WRAPPED)  #161 (line in Coconut source)
    assert [run(second_(p))(("a", 1)) for p, run in WRAPPED] == [("a", 2),] * len(WRAPPED)  #162 (line in Coconut source)
    assert [run(left_(p))(Left(1)) for p, run in WRAPPED] == [Left(2),] * len(WRAPPED)  #163 (line in Coconut source)
    assert [run(left_(p))(Right(1)) for p, run in WRAPPED] == [Right(1),] * len(WRAPPED)  #164 (line in Coconut source)
    assert [run(right_(p))(Right(1)) for p, run in WRAPPED] == [Right(2),] * len(WRAPPED)  #165 (line in Coconut source)
    assert [run(traverseP(p))([1, 2]) for p, run in WRAPPED] == [[2, 3],] * len(WRAPPED)  #166 (line in Coconut source)
    assert [run(wander(both, p))((1, 2)) for p, run in WRAPPED] == [(2, 3),] * len(  #167 (line in Coconut source)
        WRAPPED)  #168 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_strong_and_choice)  #158 (line in Coconut source)


def test_closed_and_mapping() -> None:  #172 (line in Coconut source)
# (a Star is only a Mapping if its functor is Distributive)
    plain = [WRAPPED[0], *WRAPPED[3:7], *WRAPPED[8:]]  #174 (line in Coconut source)
    assert [run(closed(p))((_coconut_complex_partial(_coconut.operator.mul, {1: 2}, 2, ())))(5) for p, run in plain] == [11,] * len(plain)  #175 (line in Coconut source)
    assert [run(map_(p))([1, 2]) for p, run in plain] == [[2, 3],] * len(plain)  #176 (line in Coconut source)
    assert (  #177 (line in Coconut source)
        [run(roam((lambda func: lambda s: over(both, func, s)), p))((1, 2)) for p, run in plain]  #178 (line in Coconut source)
        == [(2, 3),] * len(plain))  #179 (line in Coconut source)
    assert map_(Star(lambda x: Identity(x + 1))).runStar([1, 2]) == Identity([2, 3])  #181 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_closed_and_mapping)  #172 (line in Coconut source)


def fac(pair: (_coconut.typing.Tuple[int, _coconut.typing.Callable[[], T.Any]])) -> (_coconut.typing.Tuple[int, T.Any]):  #184 (line in Coconut source)
    _coconut_where_go_0 = (lambda k: k * pair[1]()(k - 1) if k else 1)  #185 (line in Coconut source)


    return (_coconut_where_go_0(pair[0]), _coconut_where_go_0)  #184 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(fac)  #184 (line in Coconut source)


@_coconut_tco  #188 (line in Coconut source)
def halve(e: Either[int, int]) -> Either[int, int]:  #188 (line in Coconut source)
    if e.x % 2 == 0:  #189 (line in Coconut source)
        return _coconut_tail_call_of(Right)(e.x // 2)  #189 (line in Coconut source)
    return _coconut_tail_call_of(Left)(e.x)  #189 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(halve)  #188 (line in Coconut source)


def test_costrong_and_cochoice() -> None:  #193 (line in Coconut source)
    if TYPE_CHECKING:  #194 (line in Coconut source)
        _coconut_lambda_1 = (lambda _coconut_lambda_arg_0: ([((lambda: rec()(n), lambda k: k * rec()(k - 1) if k else 1)) for [n, rec] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #194 (line in Coconut source)
    else:  #194 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #194 (line in Coconut source)
        def _coconut_lambda_1(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #194 (line in Coconut source)
            _coconut_match_check_0 = False  #194 (line in Coconut source)
            if TYPE_CHECKING:  #194 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_sentinel  #194 (line in Coconut source)
                _coconut_match_set_name_rec = _coconut_sentinel  #194 (line in Coconut source)
                n = _coconut_sentinel  #194 (line in Coconut source)
                rec = _coconut_sentinel  #194 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #194 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #194 (line in Coconut source)
            if _coconut_match_args_len == 1:  #194 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #194 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list) or _coconut.isinstance(_coconut_match_temp_0, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_0) == 2):  #194 (line in Coconut source)
                    _coconut_match_set_name_n = _coconut_match_temp_0[0]  #194 (line in Coconut source)
                    _coconut_match_set_name_rec = _coconut_match_temp_0[1]  #194 (line in Coconut source)
                    if not _coconut_match_kwargs:  #194 (line in Coconut source)
                        _coconut_match_check_0 = True  #194 (line in Coconut source)
            if _coconut_match_check_0:  #194 (line in Coconut source)
                n = _coconut_match_set_name_n  #194 (line in Coconut source)
                rec = _coconut_match_set_name_rec  #194 (line in Coconut source)
            if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_0, _coconut.str_like_types)):  #194 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'assert unfirst(def ((n, rec)) => (() => rec()(n), k => k * rec()(k - 1) if k else 1))(5)() == 120\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #194 (line in Coconut source)
            if _coconut_match_check_0 is False:  #194 (line in Coconut source)
                raise _coconut_FunctionMatchError('assert unfirst(def ((n, rec)) => (() => rec()(n), k => k * rec()(k - 1) if k else 1))(5)() == 120', _coconut_match_args, _coconut_match_kwargs)  #194 (line in Coconut source)
            return (lambda: rec()(n), lambda k: k * rec()(k - 1) if k else 1)  #194 (line in Coconut source)

    assert unfirst(((lambda _coconut_lambda_arg_0: ([((lambda: rec()(n), lambda k: k * rec()(k - 1) if k else 1)) for [n, rec] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_1))(5)() == 120  #194 (line in Coconut source)
    if TYPE_CHECKING:  #195 (line in Coconut source)
        _coconut_lambda_2 = (lambda _coconut_lambda_arg_0: ([((lambda k: k * rec()(k - 1) if k else 1, lambda: rec()(n))) for [rec, n] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #195 (line in Coconut source)
    else:  #195 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #195 (line in Coconut source)
        def _coconut_lambda_2(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #195 (line in Coconut source)
            _coconut_match_check_1 = False  #195 (line in Coconut source)
            if TYPE_CHECKING:  #195 (line in Coconut source)
                _coconut_match_set_name_rec = _coconut_sentinel  #195 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_sentinel  #195 (line in Coconut source)
                rec = _coconut_sentinel  #195 (line in Coconut source)
                n = _coconut_sentinel  #195 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #195 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #195 (line in Coconut source)
            if _coconut_match_args_len == 1:  #195 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[0]  #195 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list) or _coconut.isinstance(_coconut_match_temp_1, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_1) == 2):  #195 (line in Coconut source)
                    _coconut_match_set_name_rec = _coconut_match_temp_1[0]  #195 (line in Coconut source)
                    _coconut_match_set_name_n = _coconut_match_temp_1[1]  #195 (line in Coconut source)
                    if not _coconut_match_kwargs:  #195 (line in Coconut source)
                        _coconut_match_check_1 = True  #195 (line in Coconut source)
            if _coconut_match_check_1:  #195 (line in Coconut source)
                rec = _coconut_match_set_name_rec  #195 (line in Coconut source)
                n = _coconut_match_set_name_n  #195 (line in Coconut source)
            if _coconut_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_1, _coconut.str_like_types)):  #195 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'assert unsecond(def ((rec, n)) => (k => k * rec()(k - 1) if k else 1, () => rec()(n)))(5)() == 120\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #195 (line in Coconut source)
            if _coconut_match_check_1 is False:  #195 (line in Coconut source)
                raise _coconut_FunctionMatchError('assert unsecond(def ((rec, n)) => (k => k * rec()(k - 1) if k else 1, () => rec()(n)))(5)() == 120', _coconut_match_args, _coconut_match_kwargs)  #195 (line in Coconut source)
            return (lambda k: k * rec()(k - 1) if k else 1, lambda: rec()(n))  #195 (line in Coconut source)

    assert unsecond(((lambda _coconut_lambda_arg_0: ([((lambda k: k * rec()(k - 1) if k else 1, lambda: rec()(n))) for [rec, n] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_2))(5)() == 120  #195 (line in Coconut source)
# goes around while it's even
    assert [unleft(halve)(n) for n in (3, 12, 80)] == [3, 3, 5]  #197 (line in Coconut source)
    assert unright(_coconut_base_compose(halve, (_coconut_partial(either, Right, Left), 0, False)))(80) == 5  #198 (line in Coconut source)
    assert unleft(Tannen([halve,])).runTannen[0](80) == 5  #199 (line in Coconut source)
    assert unleft(Costar(_coconut_base_compose(((lambda _coconut_obj: _coconut_obj.runIdentity) if TYPE_CHECKING else _coconut.operator.attrgetter("runIdentity")), (halve, 0, False)))).runCostar(Identity(80)) == 5  #200 (line in Coconut source)
    assert (  #201 (line in Coconut source)
        unright(Star(_coconut_base_compose(halve, (_coconut_partial(either, Right, Left), 0, False), (Identity, 0, False)))).runStar(80)  #202 (line in Coconut source)
        == Identity(5))  #203 (line in Coconut source)
    assert unleft(Forget(str)).runForget(5) == str(Left(5))  #205 (line in Coconut source)
# (a loop of a thousand times doesn't overflow the stack)
    assert unleft(lambda e: Right(e.x - 1) if e.x else Left("done"))(10000) == "done"  #207 (line in Coconut source)
    assert (isinstance)(raised(lambda: unfirst(Star(Just))), TypeError)  #208 (line in Coconut source)
    assert (isinstance)(raised(lambda: unleft(Kleisli(Just))), TypeError)  #209 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_costrong_and_cochoice)  #193 (line in Coconut source)


def test_star_instances() -> None:  #212 (line in Coconut source)
    halves = Star(lambda x: Just(x // 2) if x % 2 == 0 else nothing)  #213 (line in Coconut source)
    assert ((andThen)(halves, halves)).runStar(8) == Just(2)  #214 (line in Coconut source)
    assert ((andThen)(halves, str)).runStar(8) == Just("4")  #215 (line in Coconut source)
    assert ((alt)(halves, Star(Just))).runStar(3) == Just(3)  #216 (line in Coconut source)
    assert halves.__bind__(lambda x: pure(x + 1)).runStar(8) == Just(5)  #217 (line in Coconut source)
    assert Costar(sum).__bind__(lambda x: Costar(lambda xs: (x, len(xs)))).runCostar([1, 2]) == (  #218 (line in Coconut source)
        3, 2)  #219 (line in Coconut source)
    assert mappend(Forget(lambda x: [x,]), Forget(lambda x: [x, x])).runForget(1) == [1, 1, 1]  #221 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_star_instances)  #212 (line in Coconut source)


def test_transformers() -> None:  #224 (line in Coconut source)
    doubled = lambda p: dimap(ident, (_coconut_complex_partial(_coconut.operator.mul, {1: 2}, 2, ())), p)  #225 (line in Coconut source)
    wraps = [  #226 (line in Coconut source)
        (Yoneda, extractYoneda),  #227 (line in Coconut source)
        (Coyoneda, proextract),  #228 (line in Coconut source)
        (Pastro, lambda p: pastro(ident, p)),  #229 (line in Coconut source)
        (PastroSum, lambda p: dimap(p.before, p.after, left_(p.inner))),  #230 (line in Coconut source)
        (Environment, lambda p: dimap(p.before, p.after, closed(p.inner))),  #231 (line in Coconut source)
        (FreeMapping, lambda p: dimap(p.before, p.after, map_(p.inner))),  #232 (line in Coconut source)
        (FreeTraversing, lambda p: dimap(p.before, p.after, traverseP(p.inner))),  #233 (line in Coconut source)
        (Copastro, lambda p: p.runCopastro(ident)),  #234 (line in Coconut source)
        (CopastroSum, lambda p: p.runCopastroSum(ident)),  #235 (line in Coconut source)
        (Tannen, lambda p: ((asTypeOf)(p.runTannen, []))[0]),  #236 (line in Coconut source)
        (Procompose, procomposed)]  #237 (line in Coconut source)
# the monad laws, and that it's a functor
    assert [lower(proreturn(cls, up))(1) for cls, lower in wraps] == [2,] * len(wraps)  #240 (line in Coconut source)
    assert (  #241 (line in Coconut source)
        [lower(promap(doubled, proreturn(cls, up)))(1) for cls, lower in wraps]  #242 (line in Coconut source)
        == [4,] * len(wraps))  #243 (line in Coconut source)
    assert (  #245 (line in Coconut source)
        [lower(projoin(proreturn(cls, proreturn(cls, up))))(1) for cls, lower in wraps]  #246 (line in Coconut source)
        == [2,] * len(wraps))  #247 (line in Coconut source)
    assert (  #249 (line in Coconut source)
        [lower(dimap(int, str, proreturn(cls, up)))("1") for cls, lower in wraps]  #250 (line in Coconut source)
        == ["2",] * len(wraps))  #251 (line in Coconut source)

    held = [  #254 (line in Coconut source)
        Tambara(first_(up)),  #255 (line in Coconut source)
        TambaraSum(left_(up)),  #256 (line in Coconut source)
        Closure(closed(up)),  #257 (line in Coconut source)
        CofreeMapping(map_(up)),  #258 (line in Coconut source)
        CofreeTraversing(traverseP(up)),  #259 (line in Coconut source)
        Cotambara(ident, up),  #260 (line in Coconut source)
        CotambaraSum(ident, up),  #261 (line in Coconut source)
        Pair("anything", up),  #262 (line in Coconut source)
        proreturn(Yoneda, up),  #263 (line in Coconut source)
        returnCoyoneda(up),  #264 (line in Coconut source)
        Rift(lambda p: (andThen)(up, p)),  #265 (line in Coconut source)
        Ran(lambda p: (andThen)(p, up))]  #266 (line in Coconut source)
    assert [proextract(p)(1) for p in held] == [2,] * len(held)  #268 (line in Coconut source)
    assert ([  #269 (line in Coconut source)
            proextract(promap(doubled, p))(1)  #271 (line in Coconut source)
            for p in held  #272 (line in Coconut source)
            if not (isinstance)(p, (  #273 (line in Coconut source)
                Tambara, TambaraSum, Closure, CofreeMapping, CofreeTraversing))] == [4,  #274 (line in Coconut source)
        ] * (len(held) - 5))  #277 (line in Coconut source)
    assert [proextract(proextract(produplicate(p)))(1) for p in held] == [2,] * len(held)  #279 (line in Coconut source)
    assert (  #280 (line in Coconut source)
        [proextract(dimap(int, str, p))("1") for p in held if not (isinstance)(p, Pair)]  #281 (line in Coconut source)
        == ["2",] * (len(held) - 1))  #282 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_transformers)  #224 (line in Coconut source)


def test_free_and_cofree() -> None:  #286 (line in Coconut source)
    assert proextract(first_(Tambara(first_(up))))((1, "a")) == (2, "a")  #287 (line in Coconut source)
    assert proextract(left_(Tambara(first_(up))))(Left(1)) == Left(2)  #288 (line in Coconut source)
    assert proextract(left_(TambaraSum(left_(up))))(Left(1)) == Left(2)  #289 (line in Coconut source)
    assert proextract(left_(TambaraSum(left_(up))))(Right(1)) == Right(1)  #290 (line in Coconut source)
    assert proextract(closed(Closure(closed(up))))((_coconut_complex_partial(_coconut.operator.mul, {1: 2}, 2, ())))(5) == 11  #291 (line in Coconut source)
    assert proextract(first_(Closure(closed(up))))((1, "a")) == (2, "a")  #292 (line in Coconut source)
    assert proextract(map_(CofreeMapping(map_(up))))([1, 2]) == [2, 3]  #293 (line in Coconut source)
    assert proextract(first_(CofreeTraversing(traverseP(up))))((1, "a")) == (2, "a")  #294 (line in Coconut source)
    assert proextract(wander(both, CofreeTraversing(traverseP(up))))((1, 2)) == (2, 3)  #295 (line in Coconut source)
    assert pastro(ident, first_(proreturn(Pastro, up)))((1, "a")) == (2, "a")  #296 (line in Coconut source)
    assert pastro(ident, second_(proreturn(Pastro, up)))(("a", 1)) == ("a", 2)  #297 (line in Coconut source)
    lowered = lambda p: dimap(p.before, p.after, left_(p.inner))  #298 (line in Coconut source)
    assert (  #299 (line in Coconut source)
        [lowered(left_(proreturn(PastroSum, up)))(e) for e in (Left(1), Right("a"))]  #300 (line in Coconut source)
        == [Left(2), Right("a")])  #301 (line in Coconut source)
    env = closed(proreturn(Environment, up))  #303 (line in Coconut source)
    assert dimap(env.before, env.after, closed(env.inner))((_coconut_complex_partial(_coconut.operator.mul, {1: 2}, 2, ())))(5) == 11  #304 (line in Coconut source)
    free = closed(proreturn(FreeMapping, up))  #305 (line in Coconut source)
    assert dimap(free.before, free.after, map_(free.inner))((_coconut_complex_partial(_coconut.operator.mul, {1: 2}, 2, ())))(5) == 11  #306 (line in Coconut source)
    trav = wander(both, proreturn(FreeTraversing, up))  #307 (line in Coconut source)
    assert dimap(trav.before, trav.after, traverseP(trav.inner))((1, 2)) == (2, 3)  #308 (line in Coconut source)
    assert unleft(CotambaraSum(ident, halve)).inner(80) == 5  #309 (line in Coconut source)
    assert unleft(proreturn(CopastroSum, halve)).runCopastroSum(ident)(80) == 5  #310 (line in Coconut source)
    assert wanderMapping(both, up)((1, 2)) == (2, 3)  #311 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_free_and_cofree)  #286 (line in Coconut source)


def test_adjunctions() -> None:  #314 (line in Coconut source)
    frees = [  #315 (line in Coconut source)
        Pastro,  #316 (line in Coconut source)
        PastroSum,  #317 (line in Coconut source)
        Environment,  #318 (line in Coconut source)
        FreeMapping,  #319 (line in Coconut source)
        FreeTraversing,  #320 (line in Coconut source)
        Copastro,  #321 (line in Coconut source)
        CopastroSum]  #322 (line in Coconut source)
# counit . promap unit == id
    assert (  #325 (line in Coconut source)
        [counit(promap(_coconut_partial(unit, cls), proreturn(cls, up))) is not None for cls in frees]  #326 (line in Coconut source)
        == [True,] * len(frees))  #327 (line in Coconut source)
    through = [counit(promap(lambda p: unit(cls, p), proreturn(cls, up))) for cls in frees]  #329 (line in Coconut source)
    lowered = [  #330 (line in Coconut source)
        p.runCopastro(ident) if (isinstance)(p, Copastro) else p for p in through[-2:-1]]  #331 (line in Coconut source)
    assert [p(1) for p in lowered] == [2,]  #333 (line in Coconut source)
    assert pastro(ident, through[0])(1) == 2  #334 (line in Coconut source)
    ups = [tambara(ident, up), tambaraSum(ident, up), close(ident, up)]  #335 (line in Coconut source)
    assert [proextract(p)(1) for p in ups] == [2, 2, 2]  #336 (line in Coconut source)
    assert (  #337 (line in Coconut source)
        untambara(_coconut_partial(tambara, ident), up)(1) == 2 == untambaraSum(_coconut_partial(tambaraSum, ident), up)(1))  #338 (line in Coconut source)
    assert unclose(_coconut_partial(close, ident), up)(1) == 2 == unpastro(_coconut_partial(pastro, ident), up)(1)  #340 (line in Coconut source)
    assert (  #341 (line in Coconut source)
        uncotambara(_coconut_partial(cotambara, ident), up)(1)  #342 (line in Coconut source)
        == 2  #343 (line in Coconut source)
        == uncotambaraSum(_coconut_partial(cotambaraSum, ident), up)(1))  #344 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_adjunctions)  #314 (line in Coconut source)


def test_composition() -> None:  #348 (line in Coconut source)
    m = Procompose(str, up)  #349 (line in Coconut source)
    assert mu(m)(1) == "2" == procomposed(m)(1)  #350 (line in Coconut source)
    assert view(idl, Procompose(str, Star(Just))).runStar(1) == Just("1")  #351 (line in Coconut source)
    assert view(idr, Procompose(Star(Just), str)).runStar(1) == Just("1")  #352 (line in Coconut source)
    assert procomposed(review(idl, up))(1) == 2 == procomposed(review(idr, up))(1)  #353 (line in Coconut source)
    nested = Procompose(str, Procompose(up, len))  #354 (line in Coconut source)
    assert procomposed(promap(ident, view(assoc, nested)).outer)(4) == "5"  #355 (line in Coconut source)
    assert review(assoc, view(assoc, nested)) == nested  #356 (line in Coconut source)
    pairs = lambda x: [x, x]  #357 (line in Coconut source)
    starred = view(stars, Procompose(Star(Just), Star(pairs)))  #358 (line in Coconut source)
    assert starred.runStar(1) == Compose([Just(1), Just(1)])  #359 (line in Coconut source)
    assert view(stars, review(stars, starred)).runStar(1) == Compose([Just(1), Just(1)])  #360 (line in Coconut source)
    assert (  #361 (line in Coconut source)
        view(kleislis, Procompose(Kleisli(Just), Kleisli(pairs))).runKleisli(1)  #362 (line in Coconut source)
        == Compose([Just(1), Just(1)]))  #363 (line in Coconut source)
    costarred = view(costars, Procompose(Costar(max), Costar(sum)))  #365 (line in Coconut source)
    assert costarred.runCostar(Compose([[1, 2], [4,]])) == 4  #366 (line in Coconut source)
    assert (  #367 (line in Coconut source)
        view(costars, review(costars, costarred)).runCostar(Compose([[1, 2], [4,]])) == 4)  #368 (line in Coconut source)
    assert (  #370 (line in Coconut source)
        view(cokleislis, Procompose(Cokleisli(max), Cokleisli(sum))).runCokleisli(  #371 (line in Coconut source)
            Compose([[1,], [4,]]))  #372 (line in Coconut source)
        == 4)  #374 (line in Coconut source)
    assert decomposeRift(Procompose(str, Rift(lambda p: (andThen)(up, p))))(1) == "2"  #376 (line in Coconut source)
    assert (  #377 (line in Coconut source)
        ((andThen)(Rift(lambda p: (andThen)(up, p)), Rift(lambda p: (andThen)(str, p)))).runRift(len)(99)  #378 (line in Coconut source)
        == 3)  #379 (line in Coconut source)
    assert eta(up)(1) == 2  #381 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_composition)  #348 (line in Coconut source)


def test_ran() -> None:  #384 (line in Coconut source)
    r = Ran(lambda p: (andThen)(p, up))  #385 (line in Coconut source)
    assert decomposeRan(Procompose(r, len))("abc") == 4  #386 (line in Coconut source)
    assert ((andThen)(r, Ran(lambda p: (andThen)(p, str)))).runRan(len)("abc") == "4"  #387 (line in Coconut source)
    assert precomposeRan(Procompose(str, r)).runRan(len)("abc") == "4"  #388 (line in Coconut source)
    assert curryRan(procomposed, str).runRan(up)(1) == "2"  #389 (line in Coconut source)
    assert uncurryRan(_coconut_partial(curryRan, procomposed), Procompose(str, up))(1) == "2"  #390 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_ran)  #384 (line in Coconut source)


def test_sieves() -> None:  #393 (line in Coconut source)
    assert sieve(up, 1) == Identity(2)  #394 (line in Coconut source)
    assert sieve(Star(lambda x: [x,]), 1) == [1,] == sieve(Kleisli(lambda x: [x,]), 1)  #395 (line in Coconut source)
    assert sieve(Forget(str), 1) == Const("1")  #396 (line in Coconut source)
    assert cosieve(up, Identity(1)) == 2  #397 (line in Coconut source)
    assert (  #398 (line in Coconut source)
        cosieve(Costar(sum), [1, 2])  #399 (line in Coconut source)
        == 3  #400 (line in Coconut source)
        == cosieve(Cokleisli(sum), [1, 2])  #401 (line in Coconut source)
        == cosieve(Tagged(3), "x"))  #402 (line in Coconut source)
    assert sieve(Procompose(Star(Just), Star(lambda x: [x,])), 1) == Compose([Just(1),])  #404 (line in Coconut source)
    assert cosieve(Procompose(Costar(max), Costar(sum)), Compose([[1, 2], [4,]])) == 4  #405 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_sieves)  #393 (line in Coconut source)


def test_representable() -> None:  #408 (line in Coconut source)
    for_all = [Star, Kleisli, Forget]  #409 (line in Coconut source)
    assert (  #410 (line in Coconut source)
        [sieve(tabulate(like, lambda x: Const([x,])), 1) for like in for_all]  #411 (line in Coconut source)
        == [Const([1,]),] * 3)  #412 (line in Coconut source)
    assert tabulate(up, lambda x: Identity(x * 2))(4) == 8  #414 (line in Coconut source)
    assert [cosieve(cotabulate(like, sum), [1, 2]) for like in (Costar, Cokleisli)] == [  #415 (line in Coconut source)
        3, 3]  #416 (line in Coconut source)
    assert cotabulate(Tagged, const(5)) == Tagged(5)  #418 (line in Coconut source)
    assert cotabulate(up, ((lambda _coconut_obj: _coconut_obj.runIdentity) if TYPE_CHECKING else _coconut.operator.attrgetter("runIdentity")))(4) == 4  #419 (line in Coconut source)
    p = Star(lambda x: [x, x + 1])  #420 (line in Coconut source)
    assert firstRep(p).runStar((1, "a")) == [(1, "a"), (2, "a")]  #421 (line in Coconut source)
    assert secondRep(p).runStar(("a", 1)) == [("a", 1), ("a", 2)]  #422 (line in Coconut source)
    q = tabulate(Procompose(Star(Just), Star(lambda x: [x,])), lambda x: Compose([Just(x),]))  #423 (line in Coconut source)
    assert sieve(q, 1) == Compose([Just(1),])  #424 (line in Coconut source)
    c = cotabulate(Procompose(Costar(max), Costar(sum)), lambda m: sum(m.getCompose, []))  #425 (line in Coconut source)
    assert cosieve(c, Compose([[1,], [2,]])) == [1, 2]  #426 (line in Coconut source)
    assert closedCorep(Costar(sum)).runCostar([(_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ())), (_coconut_complex_partial(_coconut.operator.mul, {1: 2}, 2, ()))])(5) == 16  #427 (line in Coconut source)
    def _coconut_lambda_3(pairs):  #429 (line in Coconut source)
        return (lambda: pairs[0][1]()(len(pairs)), lambda k: k * pairs[0][1]()(k - 1) if k else 1)  #429 (line in Coconut source)

    knot = _coconut_lambda_3  #428 (line in Coconut source)
    assert unfirstCorep(Costar(knot)).runCostar("abcd")() == 24  #431 (line in Coconut source)
    def _coconut_lambda_4(pairs):  #433 (line in Coconut source)
        return (lambda k: k * pairs[0][0]()(k - 1) if k else 1, lambda: pairs[0][0]()(len(pairs)))  #433 (line in Coconut source)

    knot2 = _coconut_lambda_4  #432 (line in Coconut source)
    assert unsecondCorep(Costar(knot2)).runCostar("abcd")() == 24  #435 (line in Coconut source)
    assert view(tabulated(Star), Just).runStar(1) == Just(1)  #436 (line in Coconut source)
    assert review(tabulated(Star), Star(Just))(1) == Just(1)  #437 (line in Coconut source)
    assert review(cotabulated(Costar), Costar(sum))([1, 2]) == 3  #438 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_representable)  #408 (line in Coconut source)


def test_prep() -> None:  #441 (line in Coconut source)
    m = Prep(1, Star(lambda x: [x, x + 1]))  #442 (line in Coconut source)
    assert prepCounit(m) == [1, 2]  #443 (line in Coconut source)
    assert prepCounit(fmap((_coconut_complex_partial(_coconut.operator.mul, {1: 10}, 2, ())), m)) == [10, 20]  #444 (line in Coconut source)
    assert prepCounit(m.__bind__(lambda x: Prep(x, Star(lambda y: [y, -y])))) == [1, -1, 2, -2]  #445 (line in Coconut source)
    assert prepUnit(up).runStar(1) == Prep(1, up)  #446 (line in Coconut source)
    assert prepAdj(prepCounit, Star(Just)).runStar(1) == Just(1)  #447 (line in Coconut source)
    assert unprepAdj(ident, m) == [1, 2]  #448 (line in Coconut source)
    c = coprepCounit([1, 2])  #449 (line in Coconut source)
    assert c.runCoprep(Costar(sum)) == 3 == coprepUnit(Costar(sum)).runCostar(c)  #450 (line in Coconut source)
    assert fmap((_coconut_complex_partial(_coconut.operator.mul, {1: 10}, 2, ())), c).runCoprep(Costar(sum)) == 30  #451 (line in Coconut source)
    assert coprepAdj(coprepCounit, Costar(sum)).runCostar([1, 2]) == 3  #452 (line in Coconut source)
    assert uncoprepAdj(ident, [1, 2]).runCoprep(Costar(sum)) == 3  #453 (line in Coconut source)
    assert Coprep(lambda p: p(5)).runCoprep(up) == 6  #454 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_prep)  #441 (line in Coconut source)


def test_cayley() -> None:  #457 (line in Coconut source)
    assert mapCayley(lambda xs: Just(xs[0]), Cayley([up,])).runTannen.x(1) == 2  #458 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_cayley)  #457 (line in Coconut source)


def test_traversing() -> None:  #461 (line in Coconut source)
    p = Star(lambda x: [x, x + 1])  #462 (line in Coconut source)
    assert firstTraversing(p).runStar((1, "a")) == [(1, "a"), (2, "a")]  #463 (line in Coconut source)
    assert secondTraversing(p).runStar(("a", 1)) == [("a", 1), ("a", 2)]  #464 (line in Coconut source)
    assert leftTraversing(p).runStar(Left(1)) == [Left(1), Left(2)]  #465 (line in Coconut source)
    assert rightTraversing(p).runStar(Right(1)) == [Right(1), Right(2)]  #466 (line in Coconut source)
    assert rmapWandering(str, lmapWandering(len, p)).runStar("abc") == ["3", "4"]  #467 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_traversing)  #461 (line in Coconut source)


def test_yoneda() -> None:  #470 (line in Coconut source)
    y = proreturn(Yoneda, up)  #471 (line in Coconut source)
    assert ((extractYoneda)((andThen)(y, proreturn(Yoneda, str))))(1) == "2"  #472 (line in Coconut source)
    assert extractYoneda(extractYoneda(duplicateYoneda(y)))(1) == 2  #473 (line in Coconut source)
    c = returnCoyoneda(up)  #474 (line in Coconut source)
    assert proextract((andThen)(c, returnCoyoneda(str)))(1) == "2"  #475 (line in Coconut source)
    assert proextract(joinCoyoneda(returnCoyoneda(c)))(1) == 2  #476 (line in Coconut source)
    assert proextract(unleft(returnCoyoneda(halve)))(80) == 5  #477 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_yoneda)  #470 (line in Coconut source)
