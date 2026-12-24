#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xb1e2bc40

# Compiled with Coconut version 3.4.0-post_dev37
# This file was compiled from ../../prelude-source/tests/test_representable.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""Tests for Data.Functor.Rep, Data.Distributive, Control.Comonad.Representable.Store, and kan-extensions."""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev37', '39', True)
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

from prelude import deriving  #5 (line in Coconut source)
from prelude.base.classes import alt  #6 (line in Coconut source)
from prelude.base.classes import asTypeOf  #6 (line in Coconut source)
from prelude.base.classes import bind  #6 (line in Coconut source)
from prelude.base.classes import empty  #6 (line in Coconut source)
from prelude.base.classes import fmap  #6 (line in Coconut source)
from prelude.base.classes import liftA2  #6 (line in Coconut source)
from prelude.base.classes import pure  #6 (line in Coconut source)
from prelude.base.do_notation import do  #7 (line in Coconut source)
from prelude.base.foldable import toList  #8 (line in Coconut source)
from prelude.base.foldable import traverse  #8 (line in Coconut source)
from prelude.base.io import IO  #9 (line in Coconut source)
from prelude.base.io import unIO  #9 (line in Coconut source)
from prelude.base.types import Just  #10 (line in Coconut source)
from prelude.base.types import Left  #10 (line in Coconut source)
from prelude.base.types import Maybe  #10 (line in Coconut source)
from prelude.base.types import Right  #10 (line in Coconut source)
from prelude.base.types import Unit  #10 (line in Coconut source)
from prelude.base.types import nothing  #10 (line in Coconut source)
from prelude.Control.Applicative.Backwards import Backwards  #11 (line in Coconut source)
from prelude.Control.Comonad import duplicate  #12 (line in Coconut source)
from prelude.Control.Comonad import extend  #12 (line in Coconut source)
from prelude.Control.Comonad import extract  #12 (line in Coconut source)
from prelude.Control.Comonad.Cofree import Cofree  #13 (line in Coconut source)
from prelude.Control.Comonad.Density import Density  #14 (line in Coconut source)
from prelude.Control.Comonad.Density import densityToLan  #14 (line in Coconut source)
from prelude.Control.Comonad.Density import lanToDensity  #14 (line in Coconut source)
from prelude.Control.Comonad.Density import liftDensity  #14 (line in Coconut source)
from prelude.Control.Comonad.Env import Env  #15 (line in Coconut source)
from prelude.Control.Comonad.Representable.Store import experiment  #16 (line in Coconut source)
from prelude.Control.Comonad.Representable.Store import peek  #16 (line in Coconut source)
from prelude.Control.Comonad.Representable.Store import peeks  #16 (line in Coconut source)
from prelude.Control.Comonad.Representable.Store import pos  #16 (line in Coconut source)
from prelude.Control.Comonad.Representable.Store import runStore  #16 (line in Coconut source)
from prelude.Control.Comonad.Representable.Store import seek  #16 (line in Coconut source)
from prelude.Control.Comonad.Representable.Store import seeks  #16 (line in Coconut source)
from prelude.Control.Comonad.Representable.Store import store  #16 (line in Coconut source)
from prelude.Control.Comonad.Representable.Store import storeT  #16 (line in Coconut source)
from prelude.Control.Comonad.Traced import TracedT  #27 (line in Coconut source)
from prelude.Control.Comonad.Traced import runTracedT  #27 (line in Coconut source)
from prelude.Control.Monad.Codensity import Codensity  #28 (line in Coconut source)
from prelude.Control.Monad.Codensity import codensityToRan  #28 (line in Coconut source)
from prelude.Control.Monad.Codensity import ranToCodensity  #28 (line in Coconut source)
from prelude.Control.Monad.Codensity import improve  #28 (line in Coconut source)
from prelude.Control.Monad.Codensity import lowerCodensity  #28 (line in Coconut source)
from prelude.Control.Monad.Codensity import reset  #28 (line in Coconut source)
from prelude.Control.Monad.Codensity import runCodensity  #28 (line in Coconut source)
from prelude.Control.Monad.Codensity import shift  #28 (line in Coconut source)
from prelude.Control.Monad.Codensity import wrapCodensity  #28 (line in Coconut source)
from prelude.Control.Monad.Free import foldFree  #39 (line in Coconut source)
from prelude.Control.Monad.Free import iter  #39 (line in Coconut source)
from prelude.Control.Monad.Free import liftF  #39 (line in Coconut source)
from prelude.Control.Monad.Trans.Identity import IdentityT  #40 (line in Coconut source)
from prelude.Control.Monad.Trans.Reader import ReaderT  #41 (line in Coconut source)
from prelude.Control.Monad.Trans.Reader import runReaderT  #41 (line in Coconut source)
from prelude.Data.Distributive import collect  #42 (line in Coconut source)
from prelude.Data.Distributive import cotraverse  #42 (line in Coconut source)
from prelude.Data.Distributive import distribute  #42 (line in Coconut source)
from prelude.Data.Distributive import fmapCollect  #42 (line in Coconut source)
from prelude.Data.Functor.Compose import Compose  #43 (line in Coconut source)
from prelude.Data.Functor.Coyoneda import Coyoneda  #44 (line in Coconut source)
from prelude.Data.Functor.Coyoneda import coyonedaToLan  #44 (line in Coconut source)
from prelude.Data.Functor.Coyoneda import hoistCoyoneda  #44 (line in Coconut source)
from prelude.Data.Functor.Coyoneda import lanToCoyoneda  #44 (line in Coconut source)
from prelude.Data.Functor.Coyoneda import liftCoyoneda  #44 (line in Coconut source)
from prelude.Data.Functor.Coyoneda import lowerCoyoneda  #44 (line in Coconut source)
from prelude.Data.Functor.Day import Day  #52 (line in Coconut source)
from prelude.Data.Functor.Day import assoc  #52 (line in Coconut source)
from prelude.Data.Functor.Day import dap  #52 (line in Coconut source)
from prelude.Data.Functor.Day import day  #52 (line in Coconut source)
from prelude.Data.Functor.Day import disassoc  #52 (line in Coconut source)
from prelude.Data.Functor.Day import elim1  #52 (line in Coconut source)
from prelude.Data.Functor.Day import elim2  #52 (line in Coconut source)
from prelude.Data.Functor.Day import intro1  #52 (line in Coconut source)
from prelude.Data.Functor.Day import intro2  #52 (line in Coconut source)
from prelude.Data.Functor.Day import swapped  #52 (line in Coconut source)
from prelude.Data.Functor.Day import trans1  #52 (line in Coconut source)
from prelude.Data.Functor.Day import trans2  #52 (line in Coconut source)
from prelude.Data.Functor.Day.Curried import applied  #66 (line in Coconut source)
from prelude.Data.Functor.Day.Curried import fromCurried  #66 (line in Coconut source)
from prelude.Data.Functor.Day.Curried import liftCurried  #66 (line in Coconut source)
from prelude.Data.Functor.Day.Curried import lowerCurried  #66 (line in Coconut source)
from prelude.Data.Functor.Day.Curried import rap  #66 (line in Coconut source)
from prelude.Data.Functor.Day.Curried import toCurried  #66 (line in Coconut source)
from prelude.Data.Functor.Day.Curried import unapplied  #66 (line in Coconut source)
from prelude.Data.Functor.Identity import Identity  #75 (line in Coconut source)
from prelude.Data.Functor.Kan.Lan import composeLan  #76 (line in Coconut source)
from prelude.Data.Functor.Kan.Lan import decomposeLan  #76 (line in Coconut source)
from prelude.Data.Functor.Kan.Lan import fromLan  #76 (line in Coconut source)
from prelude.Data.Functor.Kan.Lan import glan  #76 (line in Coconut source)
from prelude.Data.Functor.Kan.Lan import toLan  #76 (line in Coconut source)
from prelude.Data.Functor.Kan.Ran import Ran  #77 (line in Coconut source)
from prelude.Data.Functor.Kan.Ran import composeRan  #77 (line in Coconut source)
from prelude.Data.Functor.Kan.Ran import composedRepToRan  #77 (line in Coconut source)
from prelude.Data.Functor.Kan.Ran import decomposeRan  #77 (line in Coconut source)
from prelude.Data.Functor.Kan.Ran import fromRan  #77 (line in Coconut source)
from prelude.Data.Functor.Kan.Ran import gran  #77 (line in Coconut source)
from prelude.Data.Functor.Kan.Ran import ranToComposedRep  #77 (line in Coconut source)
from prelude.Data.Functor.Kan.Ran import ranToRep  #77 (line in Coconut source)
from prelude.Data.Functor.Kan.Ran import repToRan  #77 (line in Coconut source)
from prelude.Data.Functor.Kan.Ran import toRan  #77 (line in Coconut source)
from prelude.Data.Functor.Product import Pair  #89 (line in Coconut source)
from prelude.Data.Functor.Rep import Representable  #90 (line in Coconut source)
from prelude.Data.Functor.Rep import Co  #90 (line in Coconut source)
from prelude.Data.Functor.Rep import apRep  #90 (line in Coconut source)
from prelude.Data.Functor.Rep import askRep  #90 (line in Coconut source)
from prelude.Data.Functor.Rep import bindRep  #90 (line in Coconut source)
from prelude.Data.Functor.Rep import duplicateRepBy  #90 (line in Coconut source)
from prelude.Data.Functor.Rep import extendRepBy  #90 (line in Coconut source)
from prelude.Data.Functor.Rep import extractRepBy  #90 (line in Coconut source)
from prelude.Data.Functor.Rep import fmapRep  #90 (line in Coconut source)
from prelude.Data.Functor.Rep import ifoldMapRep  #90 (line in Coconut source)
from prelude.Data.Functor.Rep import imapRep  #90 (line in Coconut source)
from prelude.Data.Functor.Rep import index  #90 (line in Coconut source)
from prelude.Data.Functor.Rep import itraverseRep  #90 (line in Coconut source)
from prelude.Data.Functor.Rep import liftR3  #90 (line in Coconut source)
from prelude.Data.Functor.Rep import localRep  #90 (line in Coconut source)
from prelude.Data.Functor.Rep import mfixRep  #90 (line in Coconut source)
from prelude.Data.Functor.Rep import mzipRep  #90 (line in Coconut source)
from prelude.Data.Functor.Rep import mzipWithRep  #90 (line in Coconut source)
from prelude.Data.Functor.Rep import pureRep  #90 (line in Coconut source)
from prelude.Data.Functor.Rep import tabulate  #90 (line in Coconut source)
from prelude.Data.Functor.Rep import tabulated  #90 (line in Coconut source)
from prelude.Data.Functor.Reverse import Reverse  #113 (line in Coconut source)
from prelude.Data.Functor.Yoneda import liftYoneda  #114 (line in Coconut source)
from prelude.Data.Functor.Yoneda import lowerYoneda  #114 (line in Coconut source)
from prelude.Data.Functor.Yoneda import maxF  #114 (line in Coconut source)
from prelude.Data.Functor.Yoneda import minF  #114 (line in Coconut source)
from prelude.Data.Functor.Yoneda import ranToYoneda  #114 (line in Coconut source)
from prelude.Data.Functor.Yoneda import runYoneda  #114 (line in Coconut source)
from prelude.Data.Functor.Yoneda import yonedaToRan  #114 (line in Coconut source)
from prelude.Data.IORef import modifyIORef  #115 (line in Coconut source)
from prelude.Data.IORef import newIORef  #115 (line in Coconut source)
from prelude.Data.IORef import readIORef  #115 (line in Coconut source)
from prelude.Data.Monoid import Sum  #116 (line in Coconut source)
from prelude.Data.Proxy import Proxy  #117 (line in Coconut source)
from .helpers import raised  #118 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #122 (line in Coconut source)
if TYPE_CHECKING:  #122 (line in Coconut source)
    class _coconut_data_fields_V2(_coconut.typing.Tuple['_coconut_typevar_A_0', '_coconut_typevar_A_0'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #122 (line in Coconut source)
        __match_args__ = ('x', 'y')  #122 (line in Coconut source)
        def __new__(cls, x: '_coconut_typevar_A_0', y: '_coconut_typevar_A_0'):  #122 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #122 (line in Coconut source)
        @_coconut.property  #122 (line in Coconut source)
        def x(self) -> '_coconut_typevar_A_0':  #122 (line in Coconut source)
            raise _coconut.NotImplementedError()  #122 (line in Coconut source)
        @_coconut.property  #122 (line in Coconut source)
        def y(self) -> '_coconut_typevar_A_0':  #122 (line in Coconut source)
            raise _coconut.NotImplementedError()  #122 (line in Coconut source)
else:  #122 (line in Coconut source)
    class _coconut_data_fields_V2(_coconut.typing.NamedTuple("V2", [("x", '_coconut_typevar_A_0'), ("y", '_coconut_typevar_A_0')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #122 (line in Coconut source)
        __slots__ = ()  #122 (line in Coconut source)
@deriving(Representable)  #121 (line in Coconut source)
class V2(_coconut_data_fields_V2[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_A_0]):  #122 (line in Coconut source)
    __slots__ = ()  #122 (line in Coconut source)
    _coconut_is_data = True  #122 (line in Coconut source)
    __match_args__ = ('x', 'y')  #122 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #122 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #122 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #122 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #122 (line in Coconut source)
    def __eq__(self, other):  #122 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #122 (line in Coconut source)
    def __hash__(self):  #122 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #122 (line in Coconut source)
    if not TYPE_CHECKING:  #122 (line in Coconut source)
        x: _coconut_typevar_A_0  #122 (line in Coconut source)
        y: _coconut_typevar_A_0  #122 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #122 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #122 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #122 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #122 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #122 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (x, y,) = _coconut.data_field_getters(2)  #122 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #122 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('x', 'y'))  #122 (line in Coconut source)


v = V2(1, 2)  #125 (line in Coconut source)


def test_index() -> None:  #128 (line in Coconut source)
    assert (index(v, "x"), index(v, "y")) == (1, 2)  #129 (line in Coconut source)
    assert index((_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ())), 2) == 3  #130 (line in Coconut source)
    assert index(Identity(5), ()) == 5 == index(Sum(5), ())  #131 (line in Coconut source)
    assert (index(3 + 4j, False), index(3 + 4j, True)) == (3, 4)  #132 (line in Coconut source)
    assert index(Compose(V2(V2(1, 2), V2(3, 4))), ("x", "y")) == 2  #133 (line in Coconut source)
    assert index(Pair(v, V2(3, 4)), Right("x")) == 3  #134 (line in Coconut source)
    assert [index(w(v), "y") for w in (Reverse, Backwards, IdentityT)] == [2, 2, 2]  #135 (line in Coconut source)
    assert index(ReaderT(lambda e: V2(e, e * 2)), (5, "y")) == 10  #136 (line in Coconut source)
    assert index(TracedT(V2((_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ())), (_coconut_complex_partial(_coconut.operator.add, {1: 2}, 2, ())))), (5, "y")) == 7  #137 (line in Coconut source)
    assert (isinstance)(raised(lambda: index([1,], 0)), TypeError)  #138 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_index)  #128 (line in Coconut source)


def test_tabulate() -> None:  #141 (line in Coconut source)
    assert tabulate(V2, ident) == V2("x", "y") == tabulate(v, ident) == askRep(v)  #142 (line in Coconut source)
    assert tabulate(abs, str)(3) == "3"  #143 (line in Coconut source)
    assert tabulate(Identity, str) == Identity("()") == tabulate(Identity(1), str)  #144 (line in Coconut source)
    assert tabulate(complex, lambda x: 2.0 if x else 1.0) == 1 + 2j  #145 (line in Coconut source)
    assert tabulate(Proxy, str) == Proxy()  #146 (line in Coconut source)
    grid = Compose(V2(v, v))  #147 (line in Coconut source)
    assert askRep(grid) == Compose(V2(V2(("x", "x"), ("x", "y")), V2(("y", "x"), ("y", "y"))))  #148 (line in Coconut source)
    assert askRep(Pair(v, Identity(0))) == Pair(V2(Left("x"), Left("y")), Identity(Right(())))  #149 (line in Coconut source)
    assert runReaderT(askRep(ReaderT(const(v))), 5) == V2((5, "x"), (5, "y"))  #150 (line in Coconut source)
# what's tabulated is what's at each position
    likes = [(v, ["x", "y"]), (grid, [("x", "y"), ("y", "x")]), (1j, [True, False]), (abs, [1, 2])]  #152 (line in Coconut source)
    assert all((index(tabulate(like, hash), i) == hash(i) for like, positions in likes for i in positions))  #153 (line in Coconut source)
    assert (isinstance)(raised(lambda: tabulate(Compose, ident)), TypeError)  #154 (line in Coconut source)
    assert (isinstance)(raised(lambda: tabulate([1,], ident)), TypeError)  #155 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_tabulate)  #141 (line in Coconut source)


def test_streams() -> None:  #158 (line in Coconut source)
# (a Cofree of a Representable functor has a path from its root as its position)
    @_coconut_tco  #160 (line in Coconut source)
    def numbered(n: int) -> Cofree:  #160 (line in Coconut source)
        return _coconut_tail_call_of(Cofree.lazy)(n, lambda: V2(numbered(2 * n), numbered(2 * n + 1)))  #160 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(numbered, None, lambda: {"int": lambda: int, "Cofree": lambda: Cofree})  #160 (line in Coconut source)


    tree = numbered(1)  #161 (line in Coconut source)
    assert index(tree, ()) == 1  #162 (line in Coconut source)
    assert index(tree, ("x", "y", "y")) == 11  #163 (line in Coconut source)
    assert index(tabulate(tree, "".join), ("x", "y", "y")) == "xyy"  #164 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_streams)  #158 (line in Coconut source)


def test_rep_functions() -> None:  #167 (line in Coconut source)
    assert fmapRep((_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ())), v) == V2(2, 3)  #168 (line in Coconut source)
    assert pureRep(V2, 0) == V2(0, 0)  #169 (line in Coconut source)
    assert apRep(V2((_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ())), (_coconut_complex_partial(_coconut.operator.mul, {1: 10}, 2, ()))), v) == V2(2, 20)  #170 (line in Coconut source)
    assert bindRep(v, lambda x: V2(x, x * 10)) == V2(1, 20)  #171 (line in Coconut source)
    assert mfixRep(V2, lambda rec: V2(1, 2)) == v  #172 (line in Coconut source)
    counts = mfixRep(V2, lambda rec: V2(lambda n: rec()(n - 1) + 1 if n else 0, lambda n: rec()(n - 1) + 2 if n else 0))  #173 (line in Coconut source)
    assert (counts.x(5), counts.y(5)) == (5, 10)  #174 (line in Coconut source)
    assert mzipRep(v, V2("a", "b")) == V2((1, "a"), (2, "b"))  #175 (line in Coconut source)
    assert mzipWithRep((_coconut.operator.add), v, v) == V2(2, 4)  #176 (line in Coconut source)
    assert liftR3(lambda a, b, c: a + b * c, v, v, v) == V2(2, 6)  #177 (line in Coconut source)
    assert localRep(lambda i: "y" if i == "x" else "x", v) == V2(2, 1)  #178 (line in Coconut source)
    assert imapRep((_coconut_comma_op), v) == V2(("x", 1), ("y", 2))  #179 (line in Coconut source)
    assert ifoldMapRep(lambda i, x: [(i, x),], v) == [("x", 1), ("y", 2)]  #180 (line in Coconut source)
    assert itraverseRep(lambda i, x: Just(i * x), v) == Just(V2("x", "yy"))  #181 (line in Coconut source)
# (the positions of a function are numbers, which can be added)
    ahead = extendRepBy((_coconut.operator.add), lambda f: f(1) - f(0), lambda x: x * x)  #183 (line in Coconut source)
    assert [ahead(n) for n in range(4)] == [1, 3, 5, 7]  #184 (line in Coconut source)
    assert duplicateRepBy((_coconut.operator.add), (_coconut_complex_partial(_coconut.operator.mul, {1: 2}, 2, ())))(3)(4) == 14  #185 (line in Coconut source)
    assert extractRepBy(3, (_coconut_complex_partial(_coconut.operator.mul, {1: 2}, 2, ()))) == 6  #186 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_rep_functions)  #167 (line in Coconut source)


def test_distribute() -> None:  #189 (line in Coconut source)
    assert distribute([v, V2(3, 4)]) == V2([1, 3], [2, 4])  #190 (line in Coconut source)
    assert distribute([(_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ())), (_coconut_complex_partial(_coconut.operator.mul, {1: 2}, 2, ()))])(5) == [6, 10]  #191 (line in Coconut source)
    assert distribute(Just(v)) == V2(Just(1), Just(2))  #192 (line in Coconut source)
    assert distribute([], like=v) == V2([], [])  #193 (line in Coconut source)
    assert distribute(lambda n: V2(n, n + 1), like=V2).y(5) == 6  #194 (line in Coconut source)
    assert (isinstance)(raised(lambda: distribute([])), TypeError)  #195 (line in Coconut source)
    assert collect(lambda x: V2(x, -x), [1, 2]) == V2([1, 2], [-1, -2])  #196 (line in Coconut source)
    assert cotraverse(sum, [v, V2(3, 4)]) == V2(4, 6)  #197 (line in Coconut source)
    assert fmapCollect((_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ())), v) == V2(2, 3)  #198 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_distribute)  #189 (line in Coconut source)


def test_tabulated() -> None:  #201 (line in Coconut source)
    from prelude.Control.Lens import review  #202 (line in Coconut source)
    from prelude.Control.Lens import view  #202 (line in Coconut source)

    assert view(tabulated(V2), len) == V2(1, 1)  #204 (line in Coconut source)
    assert review(tabulated(V2), v)("y") == 2  #205 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_tabulated)  #201 (line in Coconut source)


def test_co() -> None:  #208 (line in Coconut source)
    assert liftA2((_coconut.operator.add), Co(v), Co(V2(3, 4))) == Co(V2(4, 6))  #209 (line in Coconut source)
    assert liftA2((_coconut_comma_op), Co(v), pure(5)) == Co(V2((1, 5), (2, 5)))  #210 (line in Coconut source)

    @do  #212 (line in Coconut source)
    async def diagonal() -> Co:  #213 (line in Coconut source)
        x = await Co(v)  #214 (line in Coconut source)
        y = await Co(V2(x, x * 10))  #215 (line in Coconut source)
        return pure((x, y))  #216 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(diagonal, None, lambda: {"Co": lambda: Co})  #212 (line in Coconut source)


    assert diagonal() == Co(V2((1, 1), (2, 20)))  #218 (line in Coconut source)
    assert index(Co(v), "x") == 1  #219 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_co)  #208 (line in Coconut source)


def test_store() -> None:  #222 (line in Coconut source)
    w = store(V2, ord, "x")  #223 (line in Coconut source)
    assert runStore(w) == (V2(120, 121), "x")  #224 (line in Coconut source)
    assert (pos(w), extract(w), peek("y", w), peeks(lambda _: "y", w)) == ("x", 120, 121, 121)  #225 (line in Coconut source)
    assert extract(seek("y", w)) == 121 == extract(seeks(lambda _: "y", w))  #226 (line in Coconut source)
    assert experiment(lambda i: [i, "y"], w) == [120, 121]  #227 (line in Coconut source)
    assert runStore(extend(lambda u: (pos(u), extract(u)), w)) == (V2(("x", 120), ("y", 121)), "x")  #228 (line in Coconut source)
    assert extract(duplicate(w)) == w == fmap(extract, duplicate(w))  #229 (line in Coconut source)
    assert extract(fmap(str, w)) == "120"  #230 (line in Coconut source)
    assert extract(storeT(Identity(v), "y")) == 2  #231 (line in Coconut source)

# each position is worked out once, however many times it's looked at
    seen = unIO(newIORef(0))  #234 (line in Coconut source)
    kept = extend(lambda u: (unIO(modifyIORef(seen, (_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ())))), extract(u))[1], w)  #235 (line in Coconut source)
    assert [extract(kept), peek("y", kept), extract(kept)] == [120, 121, 120]  #236 (line in Coconut source)
    assert unIO(readIORef(seen)) == 2  #237 (line in Coconut source)


# Codensity:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_store)  #222 (line in Coconut source)


def test_codensity() -> None:  #243 (line in Coconut source)
    log = unIO(newIORef([]))  #244 (line in Coconut source)

    @_coconut_tco  #246 (line in Coconut source)
    def note(x: str) -> IO[Unit]:  #246 (line in Coconut source)
        return _coconut_tail_call_of(modifyIORef)(log, (_coconut_complex_partial(_coconut.operator.add, {1: [x,]}, 2, ())))  #246 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(note, None, lambda: {"str": lambda: str, "IO": lambda: IO, "Unit": lambda: Unit})  #246 (line in Coconut source)


    @_coconut_tco  #248 (line in Coconut source)
    def using(name: str) -> Codensity:  #248 (line in Coconut source)
        return _coconut_tail_call_of(Codensity)(  #248 (line in Coconut source)
            lambda k: (after)((seq)(note("open " + name), k(name)), note("close " + name)))  #249 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(using, None, lambda: {"str": lambda: str, "Codensity": lambda: Codensity})  #248 (line in Coconut source)


    @do  #252 (line in Coconut source)
    async def both() -> Codensity:  #253 (line in Coconut source)
        a = await using("a")  #254 (line in Coconut source)
        b = await using("b")  #255 (line in Coconut source)
        return pure(a + b)  #256 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(both, None, lambda: {"Codensity": lambda: Codensity})  #252 (line in Coconut source)


    assert unIO(lowerCodensity(both())) == "ab"  #258 (line in Coconut source)
    assert unIO(readIORef(log)) == ["open a", "open b", "close b", "close a"]  #259 (line in Coconut source)
    assert runCodensity(Codensity(lambda k: k(1)), lambda x: Just(x + 1)) == Just(2)  #260 (line in Coconut source)
    assert runCodensity(ranToCodensity(codensityToRan(Codensity(lambda k: k(1)))), lambda x: Just(x + 1)) == Just(2)  #261 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_codensity)  #243 (line in Coconut source)


@_coconut_tco  #264 (line in Coconut source)
def seq(x: IO, y: IO) -> IO:  #264 (line in Coconut source)
    return _coconut_tail_call_of(x.__bind__)(lambda _: y)  #264 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(seq)  #264 (line in Coconut source)


@_coconut_tco  #267 (line in Coconut source)
def after(x: IO, y: IO) -> IO:  #267 (line in Coconut source)
    return _coconut_tail_call_of(x.__bind__)(lambda a: y.__bind__(lambda _: pure(a)))  #267 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(after)  #267 (line in Coconut source)


def test_codensity_control() -> None:  #270 (line in Coconut source)
    @do  #271 (line in Coconut source)
    async def doubled() -> Codensity:  #272 (line in Coconut source)
        x = await shift(lambda k: Codensity(lambda j: (bind)((alt)(((asTypeOf)(k(1), [])), k(2)), j)))  #273 (line in Coconut source)
        return pure(x * 10)  #274 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(doubled, None, lambda: {"Codensity": lambda: Codensity})  #271 (line in Coconut source)


    assert ((asTypeOf)(lowerCodensity(reset(doubled())), [])) == [10, 20]  #276 (line in Coconut source)
    wrapped = wrapCodensity(lambda m: (alt)(m, Just("other"))).__bind__(lambda _: Codensity(const(nothing)))  #277 (line in Coconut source)
    assert lowerCodensity(wrapped) == Just("other")  #278 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_codensity_control)  #270 (line in Coconut source)


class Say(_coconut.typing.NamedTuple("Say", [("text", 'str'), ("then", 'T.Any')])):  #281 (line in Coconut source)
    __slots__ = ()  #281 (line in Coconut source)
    _coconut_is_data = True  #281 (line in Coconut source)
    __match_args__ = ('text', 'then')  #281 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #281 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #281 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #281 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #281 (line in Coconut source)
    def __eq__(self, other):  #281 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #281 (line in Coconut source)
    def __hash__(self):  #281 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #281 (line in Coconut source)
    if not TYPE_CHECKING:  #281 (line in Coconut source)
        text: str  #281 (line in Coconut source)
        then: T.Any  #281 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #281 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #281 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #281 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #281 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #281 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (text, then,) = _coconut.data_field_getters(2)  #281 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #281 (line in Coconut source)

    def __fmap__(self, func: _coconut.typing.Callable[[T.Any], T.Any]) -> Say:  #282 (line in Coconut source)
        return Say(self.text, func(self.then))  #282 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('text', 'then'))  #282 (line in Coconut source)

def test_improve() -> None:  #285 (line in Coconut source)
    @_coconut_tco  #286 (line in Coconut source)
    def say(text: str) -> Codensity:  #286 (line in Coconut source)
        return _coconut_tail_call_of(Codensity)(lambda k: liftF(Say(text, ())).__bind__(k))  #286 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(say, None, lambda: {"str": lambda: str, "Codensity": lambda: Codensity})  #286 (line in Coconut source)


    many = reduce(lambda m, n: m.__bind__(lambda _: say(str(n))), range(50), say("start"))  #288 (line in Coconut source)
    texts = iter(lambda s: [s.text, *s.then], fmap(const([]), improve(many)))  #289 (line in Coconut source)
    assert texts == ["start", *map(str, range(50))]  #290 (line in Coconut source)


# Yoneda and Coyoneda:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_improve)  #285 (line in Coconut source)


def test_yoneda() -> None:  #296 (line in Coconut source)
    m = liftYoneda([1, 2])  #297 (line in Coconut source)
    assert lowerYoneda(fmap(str, fmap((_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ())), m))) == ["2", "3"]  #298 (line in Coconut source)
    assert runYoneda(m, str) == ["1", "2"]  #299 (line in Coconut source)
    assert m == liftYoneda([1, 2]) and m != liftYoneda([1,])  #300 (line in Coconut source)
    assert m.__bind__(lambda x: liftYoneda([x, x])) == liftYoneda([1, 1, 2, 2])  #301 (line in Coconut source)
    assert liftA2((_coconut.operator.add), m, liftYoneda([10,])) == liftYoneda([11, 12])  #302 (line in Coconut source)
    assert alt(m, liftYoneda([3,])) == liftYoneda([1, 2, 3]) == alt(liftYoneda([1, 2, 3]), empty)  #303 (line in Coconut source)
    assert list(toList(m)) == [1, 2]  #304 (line in Coconut source)
    assert traverse(lambda x: Just(x + 1), m) == Just(liftYoneda([2, 3]))  #305 (line in Coconut source)
    assert maxF(m, liftYoneda([5,])) == liftYoneda([5,]) and minF(m, liftYoneda([5,])) == m  #306 (line in Coconut source)
    assert extract(liftYoneda(Env(1, 2))) == 2  #307 (line in Coconut source)
    assert index(liftYoneda(v), "x") == 1 and tabulate(liftYoneda(v), ident) == liftYoneda(V2("x", "y"))  #308 (line in Coconut source)
    assert repr(m) == "liftYoneda([1, 2])"  #309 (line in Coconut source)
    assert ranToYoneda(yonedaToRan(m)) == m and gran(fmap(Identity, yonedaToRan(m))) == [1, 2]  #310 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_yoneda)  #296 (line in Coconut source)


def test_coyoneda() -> None:  #313 (line in Coconut source)
    m = liftCoyoneda([1, 2])  #314 (line in Coconut source)
    assert lowerCoyoneda(fmap(str, fmap((_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ())), m))) == ["2", "3"]  #315 (line in Coconut source)
    assert m == liftCoyoneda([1, 2]) and fmap((_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ())), m) == liftCoyoneda([2, 3])  #316 (line in Coconut source)
    assert m.__bind__(lambda x: liftCoyoneda([x, x])) == liftCoyoneda([1, 1, 2, 2])  #317 (line in Coconut source)
    assert liftA2((_coconut.operator.add), m, liftCoyoneda([10,])) == liftCoyoneda([11, 12])  #318 (line in Coconut source)
    assert list(toList(fmap(str, m))) == ["1", "2"]  #319 (line in Coconut source)
    assert traverse(lambda x: Just(x + 1), fmap((_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ())), m)) == Just(liftCoyoneda([3, 4]))  #320 (line in Coconut source)
    assert extract(fmap(str, liftCoyoneda(Env(1, 2)))) == "2"  #321 (line in Coconut source)
    assert lowerCoyoneda(hoistCoyoneda(tuple, fmap(str, m))) == ("1", "2")  #322 (line in Coconut source)
    assert index(fmap(str, liftCoyoneda(v)), "x") == "1"  #323 (line in Coconut source)
    assert lanToCoyoneda(coyonedaToLan(fmap(str, m))) == liftCoyoneda(["1", "2"])  #324 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_coyoneda)  #313 (line in Coconut source)


class Ask():  #327 (line in Coconut source)
    """An instruction with no Functor instance."""  #328 (line in Coconut source)


def test_free_coyoneda() -> None:  #331 (line in Coconut source)
    @do  #332 (line in Coconut source)
    async def twice():  #333 (line in Coconut source)
        x = await liftF(liftCoyoneda(Ask()))  #334 (line in Coconut source)
        y = await liftF(liftCoyoneda(Ask()))  #335 (line in Coconut source)
        return pure(x + y)  #336 (line in Coconut source)


    @_coconut_tco  #338 (line in Coconut source)
    def answer(m: Coyoneda) -> Maybe:  #338 (line in Coconut source)
        return _coconut_tail_call_of(Just)(m.func(21))  #338 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(answer, None, lambda: {"Coyoneda": lambda: Coyoneda, "Maybe": lambda: Maybe})  #338 (line in Coconut source)


    assert foldFree(answer, twice()) == Just(42)  #340 (line in Coconut source)


# Day convolution:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_free_coyoneda)  #331 (line in Coconut source)


def test_day() -> None:  #346 (line in Coconut source)
    d = Day([1, 2], Just(10), (_coconut.operator.add))  #347 (line in Coconut source)
    assert elim1(intro1([1,])) == [1,] == elim2(intro2([1,]))  #348 (line in Coconut source)
    assert dap(Day([1, 2], [10,], (_coconut.operator.add))) == [11, 12] == dap(swapped(Day([1, 2], [10,], (_coconut.operator.add))))  #349 (line in Coconut source)
    assert dap(day([(_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ())),], [1, 2])) == [2, 3]  #350 (line in Coconut source)
    assert dap(fmap(str, Day([1, 2], [10,], (_coconut.operator.add)))) == ["11", "12"]  #351 (line in Coconut source)
    assert dap(trans2(lambda m: [m.x,], d)) == [11, 12]  #352 (line in Coconut source)
    assert dap(trans1(lambda xs: Just(xs[0]), d)) == Just(11)  #353 (line in Coconut source)
    triple = Day([1,], Day([2,], [3,], (_coconut_comma_op)), (_coconut_comma_op))  #354 (line in Coconut source)
    assert assoc(triple).left.left == [1,] and disassoc(assoc(triple)).right.right == [3,]  #355 (line in Coconut source)
    assert dap(trans1(dap, assoc(triple))) == [(1, (2, 3)),]  #356 (line in Coconut source)
    w = Day(Env(1, 2), Identity(3), (_coconut.operator.add))  #357 (line in Coconut source)
    assert extract(w) == 5 == extract(extend(extract, w))  #358 (line in Coconut source)
    r = Day(v, V2(10, 20), (_coconut.operator.add))  #359 (line in Coconut source)
    assert index(r, ("x", "y")) == 21 and index(tabulate(r, "".join), ("x", "y")) == "xy"  #360 (line in Coconut source)
    assert dap(liftA2((_coconut_comma_op), Day([1,], [2,], (_coconut.operator.add)), Day([3,], [4,], (_coconut.operator.mul)))) == [(3, 12),]  #361 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_day)  #346 (line in Coconut source)


def test_curried() -> None:  #364 (line in Coconut source)
    assert lowerCurried(liftCurried([1, 2])) == [1, 2]  #365 (line in Coconut source)
    assert lowerCurried(fmap(str, liftCurried([1, 2]))) == ["1", "2"]  #366 (line in Coconut source)
    assert lowerCurried(rap(liftCurried([(_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ())),]), liftCurried([1, 2]))) == [2, 3]  #367 (line in Coconut source)
    assert applied(Day([1, 2], liftCurried([10,]), (_coconut.operator.add))) == [11, 12]  #368 (line in Coconut source)
    assert dap(unapplied([1,]).runCurried([(_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ())),])) == [2,]  #369 (line in Coconut source)
    assert lowerCurried(toCurried(dap, [1, 2])) == [1, 2]  #370 (line in Coconut source)
    assert fromCurried(liftCurried, Day([1,], [2,], (_coconut.operator.add))) == [3,]  #371 (line in Coconut source)


# Kan extensions:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_curried)  #364 (line in Coconut source)


def test_ran() -> None:  #377 (line in Coconut source)
# Ran Identity h a is h a
    m = toRan(_coconut_lambda_partial(fmap, ((lambda _coconut_obj: _coconut_obj.runIdentity) if TYPE_CHECKING else _coconut.operator.attrgetter("runIdentity"))), [1, 2])  #379 (line in Coconut source)
    assert gran(fmap(Identity, m)) == [1, 2]  #380 (line in Coconut source)
    assert m.runRan(lambda x: Identity(x + 1)) == [2, 3]  #381 (line in Coconut source)
    assert fromRan(lambda xs: toRan(_coconut_lambda_partial(fmap, ((lambda _coconut_obj: _coconut_obj.runIdentity) if TYPE_CHECKING else _coconut.operator.attrgetter("runIdentity"))), xs), [Identity(1),]) == [1,]  #382 (line in Coconut source)
    nested = Ran(lambda f: Ran(lambda g: [g(f(1).runIdentity).runIdentity,]))  #383 (line in Coconut source)
    assert composeRan(nested).runRan(lambda x: Compose(Identity(Identity(x)))) == [1,]  #384 (line in Coconut source)
    assert decomposeRan(composeRan(nested)).runRan(Identity).runRan(Identity) == [1,]  #385 (line in Coconut source)
# and of a Representable functor, it's a position with a value
    r = repToRan("y", 5)  #387 (line in Coconut source)
    assert ranToRep(V2, r) == ("y", 5)  #388 (line in Coconut source)
    assert ranToComposedRep(V2, composedRepToRan([("x", 1), ("y", 2)])) == [("x", 1), ("y", 2)]  #389 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_ran)  #377 (line in Coconut source)


def test_lan() -> None:  #392 (line in Coconut source)
    m = fmap((((lambda _coconut_obj: _coconut_obj.runIdentity) if TYPE_CHECKING else _coconut.operator.attrgetter("runIdentity"))), glan([1, 2]))  #393 (line in Coconut source)
    assert toLan(_coconut_partial(fmap, Identity), m) == [1, 2]  #394 (line in Coconut source)
    assert fromLan(_coconut_partial(toLan, _coconut_partial(fmap, Identity)), [1,]) == [Identity(1),]  #395 (line in Coconut source)
    assert toLan(_coconut_partial(fmap, Identity), liftA2((_coconut.operator.add), m, m)) == [2, 3, 3, 4]  #396 (line in Coconut source)
    composed = composeLan(glan(glan([1,])))  #397 (line in Coconut source)
    assert composed.func(Compose(Identity(Identity(1)))) == Identity(Identity(1))  #398 (line in Coconut source)
    assert decomposeLan(composed).value.value == [1,]  #399 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_lan)  #392 (line in Coconut source)


def test_density() -> None:  #402 (line in Coconut source)
    d = liftDensity(Env(1, 2))  #403 (line in Coconut source)
    assert extract(d) == 2 == extract(extend(extract, d))  #404 (line in Coconut source)
    assert extract(fmap((_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ())), d)) == 3  #405 (line in Coconut source)
    assert extract(lanToDensity(densityToLan(d))) == 2  #406 (line in Coconut source)
    assert extract(liftA2((_coconut.operator.add), Density(sum, [1, 2]), Density(max, [4, 5]))) == 11  #407 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_density)  #402 (line in Coconut source)


def test_traced_table() -> None:  #410 (line in Coconut source)
    assert runTracedT(tabulate(TracedT(v), ident)).x(5) == (5, "x")  #411 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_traced_table)  #410 (line in Coconut source)
