#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xb78e55be

# Compiled with Coconut version 3.4.0-post_dev44
# This file was compiled from ../../prelude-source/tests/test_representable.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""Tests for Data.Functor.Rep, Data.Distributive, Control.Comonad.Representable.Store, and kan-extensions."""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev44', '39', True)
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
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _coconut_except_star, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_SupportsLt, _coconut_SupportsLe, _coconut_SupportsGt, _coconut_SupportsGe, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_matched_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias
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
from prelude.Control.Comonad.Env import Env  #20 (line in Coconut source)
from prelude.Control.Comonad.Representable.Store import experiment  #21 (line in Coconut source)
from prelude.Control.Comonad.Representable.Store import peek  #21 (line in Coconut source)
from prelude.Control.Comonad.Representable.Store import peeks  #21 (line in Coconut source)
from prelude.Control.Comonad.Representable.Store import pos  #21 (line in Coconut source)
from prelude.Control.Comonad.Representable.Store import runStore  #21 (line in Coconut source)
from prelude.Control.Comonad.Representable.Store import seek  #21 (line in Coconut source)
from prelude.Control.Comonad.Representable.Store import seeks  #21 (line in Coconut source)
from prelude.Control.Comonad.Representable.Store import store  #21 (line in Coconut source)
from prelude.Control.Comonad.Representable.Store import storeT  #21 (line in Coconut source)
from prelude.Control.Comonad.Traced import TracedT  #32 (line in Coconut source)
from prelude.Control.Comonad.Traced import runTracedT  #32 (line in Coconut source)
from prelude.Control.Monad.Codensity import Codensity  #33 (line in Coconut source)
from prelude.Control.Monad.Codensity import codensityToRan  #33 (line in Coconut source)
from prelude.Control.Monad.Codensity import ranToCodensity  #33 (line in Coconut source)
from prelude.Control.Monad.Codensity import improve  #33 (line in Coconut source)
from prelude.Control.Monad.Codensity import lowerCodensity  #33 (line in Coconut source)
from prelude.Control.Monad.Codensity import reset  #33 (line in Coconut source)
from prelude.Control.Monad.Codensity import runCodensity  #33 (line in Coconut source)
from prelude.Control.Monad.Codensity import shift  #33 (line in Coconut source)
from prelude.Control.Monad.Codensity import wrapCodensity  #33 (line in Coconut source)
from prelude.Control.Monad.Free import foldFree  #44 (line in Coconut source)
from prelude.Control.Monad.Free import iter  #44 (line in Coconut source)
from prelude.Control.Monad.Free import liftF  #44 (line in Coconut source)
from prelude.Control.Monad.Trans.Identity import IdentityT  #45 (line in Coconut source)
from prelude.Control.Monad.Trans.Reader import ReaderT  #46 (line in Coconut source)
from prelude.Control.Monad.Trans.Reader import runReaderT  #46 (line in Coconut source)
from prelude.Data.Distributive import collect  #47 (line in Coconut source)
from prelude.Data.Distributive import cotraverse  #47 (line in Coconut source)
from prelude.Data.Distributive import distribute  #47 (line in Coconut source)
from prelude.Data.Distributive import fmapCollect  #47 (line in Coconut source)
from prelude.Data.Functor.Compose import Compose  #48 (line in Coconut source)
from prelude.Data.Functor.Coyoneda import Coyoneda  #49 (line in Coconut source)
from prelude.Data.Functor.Coyoneda import coyonedaToLan  #49 (line in Coconut source)
from prelude.Data.Functor.Coyoneda import hoistCoyoneda  #49 (line in Coconut source)
from prelude.Data.Functor.Coyoneda import lanToCoyoneda  #49 (line in Coconut source)
from prelude.Data.Functor.Coyoneda import liftCoyoneda  #49 (line in Coconut source)
from prelude.Data.Functor.Coyoneda import lowerCoyoneda  #49 (line in Coconut source)
from prelude.Data.Functor.Day import Day  #57 (line in Coconut source)
from prelude.Data.Functor.Day import assoc  #57 (line in Coconut source)
from prelude.Data.Functor.Day import dap  #57 (line in Coconut source)
from prelude.Data.Functor.Day import day  #57 (line in Coconut source)
from prelude.Data.Functor.Day import disassoc  #57 (line in Coconut source)
from prelude.Data.Functor.Day import elim1  #57 (line in Coconut source)
from prelude.Data.Functor.Day import elim2  #57 (line in Coconut source)
from prelude.Data.Functor.Day import intro1  #57 (line in Coconut source)
from prelude.Data.Functor.Day import intro2  #57 (line in Coconut source)
from prelude.Data.Functor.Day import swapped  #57 (line in Coconut source)
from prelude.Data.Functor.Day import trans1  #57 (line in Coconut source)
from prelude.Data.Functor.Day import trans2  #57 (line in Coconut source)
from prelude.Data.Functor.Day.Curried import applied  #71 (line in Coconut source)
from prelude.Data.Functor.Day.Curried import fromCurried  #71 (line in Coconut source)
from prelude.Data.Functor.Day.Curried import liftCurried  #71 (line in Coconut source)
from prelude.Data.Functor.Day.Curried import lowerCurried  #71 (line in Coconut source)
from prelude.Data.Functor.Day.Curried import rap  #71 (line in Coconut source)
from prelude.Data.Functor.Day.Curried import toCurried  #71 (line in Coconut source)
from prelude.Data.Functor.Day.Curried import unapplied  #71 (line in Coconut source)
from prelude.Data.Functor.Identity import Identity  #80 (line in Coconut source)
from prelude.Data.Functor.Kan.Lan import composeLan  #81 (line in Coconut source)
from prelude.Data.Functor.Kan.Lan import decomposeLan  #81 (line in Coconut source)
from prelude.Data.Functor.Kan.Lan import fromLan  #81 (line in Coconut source)
from prelude.Data.Functor.Kan.Lan import glan  #81 (line in Coconut source)
from prelude.Data.Functor.Kan.Lan import toLan  #81 (line in Coconut source)
from prelude.Data.Functor.Kan.Ran import Ran  #82 (line in Coconut source)
from prelude.Data.Functor.Kan.Ran import composeRan  #82 (line in Coconut source)
from prelude.Data.Functor.Kan.Ran import composedRepToRan  #82 (line in Coconut source)
from prelude.Data.Functor.Kan.Ran import decomposeRan  #82 (line in Coconut source)
from prelude.Data.Functor.Kan.Ran import fromRan  #82 (line in Coconut source)
from prelude.Data.Functor.Kan.Ran import gran  #82 (line in Coconut source)
from prelude.Data.Functor.Kan.Ran import ranToComposedRep  #82 (line in Coconut source)
from prelude.Data.Functor.Kan.Ran import ranToRep  #82 (line in Coconut source)
from prelude.Data.Functor.Kan.Ran import repToRan  #82 (line in Coconut source)
from prelude.Data.Functor.Kan.Ran import toRan  #82 (line in Coconut source)
from prelude.Data.Functor.Product import Pair  #94 (line in Coconut source)
from prelude.Data.Functor.Rep import Representable  #95 (line in Coconut source)
from prelude.Data.Functor.Rep import Co  #95 (line in Coconut source)
from prelude.Data.Functor.Rep import apRep  #95 (line in Coconut source)
from prelude.Data.Functor.Rep import askRep  #95 (line in Coconut source)
from prelude.Data.Functor.Rep import bindRep  #95 (line in Coconut source)
from prelude.Data.Functor.Rep import duplicateRepBy  #95 (line in Coconut source)
from prelude.Data.Functor.Rep import extendRepBy  #95 (line in Coconut source)
from prelude.Data.Functor.Rep import extractRepBy  #95 (line in Coconut source)
from prelude.Data.Functor.Rep import fmapRep  #95 (line in Coconut source)
from prelude.Data.Functor.Rep import ifoldMapRep  #95 (line in Coconut source)
from prelude.Data.Functor.Rep import imapRep  #95 (line in Coconut source)
from prelude.Data.Functor.Rep import index  #95 (line in Coconut source)
from prelude.Data.Functor.Rep import itraverseRep  #95 (line in Coconut source)
from prelude.Data.Functor.Rep import liftR3  #95 (line in Coconut source)
from prelude.Data.Functor.Rep import localRep  #95 (line in Coconut source)
from prelude.Data.Functor.Rep import mfixRep  #95 (line in Coconut source)
from prelude.Data.Functor.Rep import mzipRep  #95 (line in Coconut source)
from prelude.Data.Functor.Rep import mzipWithRep  #95 (line in Coconut source)
from prelude.Data.Functor.Rep import pureRep  #95 (line in Coconut source)
from prelude.Data.Functor.Rep import tabulate  #95 (line in Coconut source)
from prelude.Data.Functor.Rep import tabulated  #95 (line in Coconut source)
from prelude.Data.Functor.Reverse import Reverse  #118 (line in Coconut source)
from prelude.Data.Functor.Yoneda import liftYoneda  #119 (line in Coconut source)
from prelude.Data.Functor.Yoneda import lowerYoneda  #119 (line in Coconut source)
from prelude.Data.Functor.Yoneda import maxF  #119 (line in Coconut source)
from prelude.Data.Functor.Yoneda import minF  #119 (line in Coconut source)
from prelude.Data.Functor.Yoneda import ranToYoneda  #119 (line in Coconut source)
from prelude.Data.Functor.Yoneda import runYoneda  #119 (line in Coconut source)
from prelude.Data.Functor.Yoneda import yonedaToRan  #119 (line in Coconut source)
from prelude.Data.IORef import modifyIORef  #128 (line in Coconut source)
from prelude.Data.IORef import newIORef  #128 (line in Coconut source)
from prelude.Data.IORef import readIORef  #128 (line in Coconut source)
from prelude.Data.Monoid import Sum  #129 (line in Coconut source)
from prelude.Data.Proxy import Proxy  #130 (line in Coconut source)
from .helpers import raised  #131 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #135 (line in Coconut source)
if TYPE_CHECKING:  #135 (line in Coconut source)
    class _coconut_data_fields_V2(_coconut.typing.Tuple['_coconut_typevar_A_0', '_coconut_typevar_A_0'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #135 (line in Coconut source)
        __match_args__ = ('x', 'y')  #135 (line in Coconut source)
        def __new__(cls, x: '_coconut_typevar_A_0', y: '_coconut_typevar_A_0'):  #135 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #135 (line in Coconut source)
        @_coconut.property  #135 (line in Coconut source)
        def x(self) -> '_coconut_typevar_A_0':  #135 (line in Coconut source)
            raise _coconut.NotImplementedError()  #135 (line in Coconut source)
        @_coconut.property  #135 (line in Coconut source)
        def y(self) -> '_coconut_typevar_A_0':  #135 (line in Coconut source)
            raise _coconut.NotImplementedError()  #135 (line in Coconut source)
else:  #135 (line in Coconut source)
    class _coconut_data_fields_V2(_coconut.typing.NamedTuple("V2", [("x", '_coconut_typevar_A_0'), ("y", '_coconut_typevar_A_0')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #135 (line in Coconut source)
        __slots__ = ()  #135 (line in Coconut source)
@deriving(Representable)  #134 (line in Coconut source)
class V2(_coconut_data_fields_V2[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_A_0]):  #135 (line in Coconut source)
    __slots__ = ()  #135 (line in Coconut source)
    _coconut_is_data = True  #135 (line in Coconut source)
    __match_args__ = ('x', 'y')  #135 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #135 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #135 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #135 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #135 (line in Coconut source)
    def __eq__(self, other):  #135 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #135 (line in Coconut source)
    def __hash__(self):  #135 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #135 (line in Coconut source)
    if not TYPE_CHECKING:  #135 (line in Coconut source)
        x: _coconut_typevar_A_0  #135 (line in Coconut source)
        y: _coconut_typevar_A_0  #135 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #135 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #135 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #135 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #135 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #135 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (x, y,) = _coconut.data_field_getters(2)  #135 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #135 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('x', 'y'))  #135 (line in Coconut source)


v = V2(1, 2)  #138 (line in Coconut source)


def test_index() -> None:  #141 (line in Coconut source)
    assert (index(v, "x"), index(v, "y")) == (1, 2)  #142 (line in Coconut source)
    assert index((_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ())), 2) == 3  #143 (line in Coconut source)
    assert index(Identity(5), ()) == 5 == index(Sum(5), ())  #144 (line in Coconut source)
    assert (index(3 + 4j, False), index(3 + 4j, True)) == (3, 4)  #145 (line in Coconut source)
    assert index(Compose(V2(V2(1, 2), V2(3, 4))), ("x", "y")) == 2  #146 (line in Coconut source)
    assert index(Pair(v, V2(3, 4)), Right("x")) == 3  #147 (line in Coconut source)
    assert [index(w(v), "y") for w in (Reverse, Backwards, IdentityT)] == [2, 2, 2]  #148 (line in Coconut source)
    assert index(ReaderT(lambda e: V2(e, e * 2)), (5, "y")) == 10  #149 (line in Coconut source)
    assert index(TracedT(V2((_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ())), (_coconut_complex_partial(_coconut.operator.add, {1: 2}, 2, ())))), (5, "y")) == 7  #150 (line in Coconut source)
    assert (isinstance)(raised(lambda: index([1,], 0)), TypeError)  #151 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_index)  #141 (line in Coconut source)


def test_tabulate() -> None:  #154 (line in Coconut source)
    assert tabulate(V2, ident) == V2("x", "y") == tabulate(v, ident) == askRep(v)  #155 (line in Coconut source)
    assert tabulate(abs, str)(3) == "3"  #156 (line in Coconut source)
    assert tabulate(Identity, str) == Identity("()") == tabulate(Identity(1), str)  #157 (line in Coconut source)
    assert tabulate(complex, lambda x: 2.0 if x else 1.0) == 1 + 2j  #158 (line in Coconut source)
    assert tabulate(Proxy, str) == Proxy()  #159 (line in Coconut source)
    grid = Compose(V2(v, v))  #160 (line in Coconut source)
    assert askRep(grid) == Compose(  #161 (line in Coconut source)
        V2(V2(("x", "x"), ("x", "y")), V2(("y", "x"), ("y", "y"))))  #162 (line in Coconut source)
    assert askRep(Pair(v, Identity(0))) == Pair(  #164 (line in Coconut source)
        V2(Left("x"), Left("y")), Identity(Right(())))  #165 (line in Coconut source)
    assert runReaderT(askRep(ReaderT(const(v))), 5) == V2((5, "x"), (5, "y"))  #167 (line in Coconut source)
# what's tabulated is what's at each position
    likes = [  #169 (line in Coconut source)
        (v, ["x", "y"]),  #170 (line in Coconut source)
        (grid, [("x", "y"), ("y", "x")]),  #171 (line in Coconut source)
        (1j, [True, False]),  #172 (line in Coconut source)
        (abs, [1, 2])]  #173 (line in Coconut source)
    assert all(  #175 (line in Coconut source)
        (index(tabulate(like, hash), i) == hash(i)  #176 (line in Coconut source)
        for like, positions in likes  #177 (line in Coconut source)
        for i in positions))  #178 (line in Coconut source)
    assert (isinstance)(raised(lambda: tabulate(Compose, ident)), TypeError)  #180 (line in Coconut source)
    assert (isinstance)(raised(lambda: tabulate([1,], ident)), TypeError)  #181 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_tabulate)  #154 (line in Coconut source)


def test_streams() -> None:  #184 (line in Coconut source)
# (a Cofree of a Representable functor has a path from its root as its position)
    @_coconut_tco  #186 (line in Coconut source)
    def numbered(n: int) -> Cofree:  #186 (line in Coconut source)
        return _coconut_tail_call_of(Cofree.lazy)(  #186 (line in Coconut source)
            n, lambda: V2(numbered(2 * n), numbered(2 * n + 1)))  #187 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(numbered, None, lambda: {"int": lambda: int, "Cofree": lambda: Cofree})  #186 (line in Coconut source)


    tree = numbered(1)  #189 (line in Coconut source)
    assert index(tree, ()) == 1  #190 (line in Coconut source)
    assert index(tree, ("x", "y", "y")) == 11  #191 (line in Coconut source)
    assert index(tabulate(tree, "".join), ("x", "y", "y")) == "xyy"  #192 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_streams)  #184 (line in Coconut source)


def test_rep_functions() -> None:  #195 (line in Coconut source)
    assert fmapRep((_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ())), v) == V2(2, 3)  #196 (line in Coconut source)
    assert pureRep(V2, 0) == V2(0, 0)  #197 (line in Coconut source)
    assert apRep(V2((_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ())), (_coconut_complex_partial(_coconut.operator.mul, {1: 10}, 2, ()))), v) == V2(2, 20)  #198 (line in Coconut source)
    assert bindRep(v, lambda x: V2(x, x * 10)) == V2(1, 20)  #199 (line in Coconut source)
    assert mfixRep(V2, lambda rec: V2(1, 2)) == v  #200 (line in Coconut source)
    counts = mfixRep(  #201 (line in Coconut source)
        V2,  #202 (line in Coconut source)
        lambda rec: V2(lambda n: rec()(n - 1) + 1 if n else 0, lambda n: rec()(n - 1) + 2 if n else 0))  #203 (line in Coconut source)
    assert (counts.x(5), counts.y(5)) == (5, 10)  #205 (line in Coconut source)
    assert mzipRep(v, V2("a", "b")) == V2((1, "a"), (2, "b"))  #206 (line in Coconut source)
    assert mzipWithRep((_coconut.operator.add), v, v) == V2(2, 4)  #207 (line in Coconut source)
    assert liftR3(lambda a, b, c: a + b * c, v, v, v) == V2(2, 6)  #208 (line in Coconut source)
    assert localRep(lambda i: "y" if i == "x" else "x", v) == V2(2, 1)  #209 (line in Coconut source)
    assert imapRep((_coconut_comma_op), v) == V2(("x", 1), ("y", 2))  #210 (line in Coconut source)
    assert ifoldMapRep(lambda i, x: [(i, x),], v) == [("x", 1), ("y", 2)]  #211 (line in Coconut source)
    assert itraverseRep(lambda i, x: Just(i * x), v) == Just(V2("x", "yy"))  #212 (line in Coconut source)
# (the positions of a function are numbers, which can be added)
    ahead = extendRepBy((_coconut.operator.add), lambda f: f(1) - f(0), lambda x: x * x)  #214 (line in Coconut source)
    assert [ahead(n) for n in range(4)] == [1, 3, 5, 7]  #215 (line in Coconut source)
    assert duplicateRepBy((_coconut.operator.add), (_coconut_complex_partial(_coconut.operator.mul, {1: 2}, 2, ())))(3)(4) == 14  #216 (line in Coconut source)
    assert extractRepBy(3, (_coconut_complex_partial(_coconut.operator.mul, {1: 2}, 2, ()))) == 6  #217 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_rep_functions)  #195 (line in Coconut source)


def test_distribute() -> None:  #220 (line in Coconut source)
    assert distribute([v, V2(3, 4)]) == V2([1, 3], [2, 4])  #221 (line in Coconut source)
    assert distribute([(_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ())), (_coconut_complex_partial(_coconut.operator.mul, {1: 2}, 2, ()))])(5) == [6, 10]  #222 (line in Coconut source)
    assert distribute(Just(v)) == V2(Just(1), Just(2))  #223 (line in Coconut source)
    assert distribute([], like=v) == V2([], [])  #224 (line in Coconut source)
    assert distribute(lambda n: V2(n, n + 1), like=V2).y(5) == 6  #225 (line in Coconut source)
    assert (isinstance)(raised(lambda: distribute([])), TypeError)  #226 (line in Coconut source)
    assert collect(lambda x: V2(x, -x), [1, 2]) == V2([1, 2], [-1, -2])  #227 (line in Coconut source)
    assert cotraverse(sum, [v, V2(3, 4)]) == V2(4, 6)  #228 (line in Coconut source)
    assert fmapCollect((_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ())), v) == V2(2, 3)  #229 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_distribute)  #220 (line in Coconut source)


def test_tabulated() -> None:  #232 (line in Coconut source)
    from prelude.Control.Lens import review  #233 (line in Coconut source)
    from prelude.Control.Lens import view  #233 (line in Coconut source)

    assert view(tabulated(V2), len) == V2(1, 1)  #235 (line in Coconut source)
    assert review(tabulated(V2), v)("y") == 2  #236 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_tabulated)  #232 (line in Coconut source)


def test_co() -> None:  #239 (line in Coconut source)
    assert liftA2((_coconut.operator.add), Co(v), Co(V2(3, 4))) == Co(V2(4, 6))  #240 (line in Coconut source)
    assert liftA2((_coconut_comma_op), Co(v), pure(5)) == Co(V2((1, 5), (2, 5)))  #241 (line in Coconut source)

    @do  #243 (line in Coconut source)
    async def diagonal() -> Co:  #244 (line in Coconut source)
        x = await Co(v)  #245 (line in Coconut source)
        y = await Co(V2(x, x * 10))  #246 (line in Coconut source)
        return pure((x, y))  #247 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(diagonal, None, lambda: {"Co": lambda: Co})  #243 (line in Coconut source)


    assert diagonal() == Co(V2((1, 1), (2, 20)))  #249 (line in Coconut source)
    assert index(Co(v), "x") == 1  #250 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_co)  #239 (line in Coconut source)


def test_store() -> None:  #253 (line in Coconut source)
    w = store(V2, ord, "x")  #254 (line in Coconut source)
    assert runStore(w) == (V2(120, 121), "x")  #255 (line in Coconut source)
    assert (pos(w), extract(w), peek("y", w), peeks(lambda _: "y", w)) == ("x", 120, 121, 121)  #256 (line in Coconut source)
    assert extract(seek("y", w)) == 121 == extract(seeks(lambda _: "y", w))  #257 (line in Coconut source)
    assert experiment(lambda i: [i, "y"], w) == [120, 121]  #258 (line in Coconut source)
    assert runStore(extend(lambda u: (pos(u), extract(u)), w)) == (  #259 (line in Coconut source)
        V2(("x", 120), ("y", 121)), "x")  #260 (line in Coconut source)
    assert extract(duplicate(w)) == w == fmap(extract, duplicate(w))  #262 (line in Coconut source)
    assert extract(fmap(str, w)) == "120"  #263 (line in Coconut source)
    assert extract(storeT(Identity(v), "y")) == 2  #264 (line in Coconut source)

# each position is worked out once, however many times it's looked at
    seen = unIO(newIORef(0))  #267 (line in Coconut source)
    kept = extend(lambda u: (unIO(modifyIORef(seen, (_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ())))), extract(u))[1], w)  #268 (line in Coconut source)
    assert [extract(kept), peek("y", kept), extract(kept)] == [120, 121, 120]  #269 (line in Coconut source)
    assert unIO(readIORef(seen)) == 2  #270 (line in Coconut source)


# Codensity:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_store)  #253 (line in Coconut source)


def test_codensity() -> None:  #276 (line in Coconut source)
    log = unIO(newIORef([]))  #277 (line in Coconut source)

    @_coconut_tco  #279 (line in Coconut source)
    def note(x: str) -> IO[Unit]:  #279 (line in Coconut source)
        return _coconut_tail_call_of(modifyIORef)(log, (_coconut_complex_partial(_coconut.operator.add, {1: [x,]}, 2, ())))  #279 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(note, None, lambda: {"str": lambda: str, "IO": lambda: IO, "Unit": lambda: Unit})  #279 (line in Coconut source)


    @_coconut_tco  #281 (line in Coconut source)
    def using(name: str) -> Codensity:  #281 (line in Coconut source)
        return _coconut_tail_call_of(Codensity)(  #281 (line in Coconut source)
            lambda k: (after)((seq)(note("open " + name), k(name)), note("close " + name)))  #282 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(using, None, lambda: {"str": lambda: str, "Codensity": lambda: Codensity})  #281 (line in Coconut source)


    @do  #285 (line in Coconut source)
    async def both() -> Codensity:  #286 (line in Coconut source)
        a = await using("a")  #287 (line in Coconut source)
        b = await using("b")  #288 (line in Coconut source)
        return pure(a + b)  #289 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(both, None, lambda: {"Codensity": lambda: Codensity})  #285 (line in Coconut source)


    assert unIO(lowerCodensity(both())) == "ab"  #291 (line in Coconut source)
    assert unIO(readIORef(log)) == ["open a", "open b", "close b", "close a"]  #292 (line in Coconut source)
    assert runCodensity(Codensity(lambda k: k(1)), lambda x: Just(x + 1)) == Just(2)  #293 (line in Coconut source)
    assert (  #294 (line in Coconut source)
        runCodensity(  #295 (line in Coconut source)
            ranToCodensity(codensityToRan(Codensity(lambda k: k(1)))), lambda x: Just(x + 1))  #296 (line in Coconut source)
        == Just(2))  #298 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_codensity)  #276 (line in Coconut source)


@_coconut_tco  #302 (line in Coconut source)
def seq(x: IO, y: IO) -> IO:  #302 (line in Coconut source)
    return _coconut_tail_call_of(x.__bind__)(lambda _: y)  #302 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(seq)  #302 (line in Coconut source)


@_coconut_tco  #305 (line in Coconut source)
def after(x: IO, y: IO) -> IO:  #305 (line in Coconut source)
    return _coconut_tail_call_of(x.__bind__)(lambda a: y.__bind__(lambda _: pure(a)))  #305 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(after)  #305 (line in Coconut source)


def test_codensity_control() -> None:  #308 (line in Coconut source)
    @do  #309 (line in Coconut source)
    async def doubled() -> Codensity:  #310 (line in Coconut source)
        x = await shift(lambda k: Codensity(lambda j: (bind)((alt)(((asTypeOf)(k(1), [])), k(2)), j)))  #311 (line in Coconut source)
        return pure(x * 10)  #312 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(doubled, None, lambda: {"Codensity": lambda: Codensity})  #309 (line in Coconut source)


    assert ((asTypeOf)(lowerCodensity(reset(doubled())), [])) == [10, 20]  #314 (line in Coconut source)
    wrapped = wrapCodensity(lambda m: (alt)(m, Just("other"))).__bind__(  #315 (line in Coconut source)
        lambda _: Codensity(const(nothing)))  #316 (line in Coconut source)
    assert lowerCodensity(wrapped) == Just("other")  #318 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_codensity_control)  #308 (line in Coconut source)


class Say(_coconut.typing.NamedTuple("Say", [("text", 'str'), ("then", 'T.Any')])):  #321 (line in Coconut source)
    __slots__ = ()  #321 (line in Coconut source)
    _coconut_is_data = True  #321 (line in Coconut source)
    __match_args__ = ('text', 'then')  #321 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #321 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #321 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #321 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #321 (line in Coconut source)
    def __eq__(self, other):  #321 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #321 (line in Coconut source)
    def __hash__(self):  #321 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #321 (line in Coconut source)
    if not TYPE_CHECKING:  #321 (line in Coconut source)
        text: str  #321 (line in Coconut source)
        then: T.Any  #321 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #321 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #321 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #321 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #321 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #321 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (text, then,) = _coconut.data_field_getters(2)  #321 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #321 (line in Coconut source)

    def __fmap__(self, func: _coconut.typing.Callable[[T.Any], T.Any]) -> Say:  #322 (line in Coconut source)
        return Say(self.text, func(self.then))  #322 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('text', 'then'))  #322 (line in Coconut source)

def test_improve() -> None:  #325 (line in Coconut source)
    @_coconut_tco  #326 (line in Coconut source)
    def say(text: str) -> Codensity:  #326 (line in Coconut source)
        return _coconut_tail_call_of(Codensity)(lambda k: liftF(Say(text, ())).__bind__(k))  #326 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(say, None, lambda: {"str": lambda: str, "Codensity": lambda: Codensity})  #326 (line in Coconut source)


    many = reduce(lambda m, n: m.__bind__(lambda _: say(str(n))), range(50), say("start"))  #328 (line in Coconut source)
    texts = iter(lambda s: [s.text, *s.then], fmap(const([]), improve(many)))  #329 (line in Coconut source)
    assert texts == ["start", *map(str, range(50))]  #330 (line in Coconut source)


# Yoneda and Coyoneda:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_improve)  #325 (line in Coconut source)


def test_yoneda() -> None:  #336 (line in Coconut source)
    m = liftYoneda([1, 2])  #337 (line in Coconut source)
    assert lowerYoneda(fmap(str, fmap((_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ())), m))) == ["2", "3"]  #338 (line in Coconut source)
    assert runYoneda(m, str) == ["1", "2"]  #339 (line in Coconut source)
    assert m == liftYoneda([1, 2]) and m != liftYoneda([1,])  #340 (line in Coconut source)
    assert m.__bind__(lambda x: liftYoneda([x, x])) == liftYoneda([1, 1, 2, 2])  #341 (line in Coconut source)
    assert liftA2((_coconut.operator.add), m, liftYoneda([10,])) == liftYoneda([11, 12])  #342 (line in Coconut source)
    assert (  #343 (line in Coconut source)
        alt(m, liftYoneda([3,]))  #344 (line in Coconut source)
        == liftYoneda([1, 2, 3])  #345 (line in Coconut source)
        == alt(liftYoneda([1, 2, 3]), empty))  #346 (line in Coconut source)
    assert list(toList(m)) == [1, 2]  #348 (line in Coconut source)
    assert traverse(lambda x: Just(x + 1), m) == Just(liftYoneda([2, 3]))  #349 (line in Coconut source)
    assert maxF(m, liftYoneda([5,])) == liftYoneda([5,]) and minF(m, liftYoneda([5,])) == m  #350 (line in Coconut source)
    assert extract(liftYoneda(Env(1, 2))) == 2  #351 (line in Coconut source)
    assert (  #352 (line in Coconut source)
        index(liftYoneda(v), "x") == 1  #353 (line in Coconut source)
        and tabulate(liftYoneda(v), ident) == liftYoneda(V2("x", "y")))  #354 (line in Coconut source)
    assert repr(m) == "liftYoneda([1, 2])"  #356 (line in Coconut source)
    assert ranToYoneda(yonedaToRan(m)) == m and gran(fmap(Identity, yonedaToRan(m))) == [  #357 (line in Coconut source)
        1, 2]  #358 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_yoneda)  #336 (line in Coconut source)


def test_coyoneda() -> None:  #362 (line in Coconut source)
    m = liftCoyoneda([1, 2])  #363 (line in Coconut source)
    assert lowerCoyoneda(fmap(str, fmap((_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ())), m))) == ["2", "3"]  #364 (line in Coconut source)
    assert m == liftCoyoneda([1, 2]) and fmap((_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ())), m) == liftCoyoneda([2, 3])  #365 (line in Coconut source)
    assert m.__bind__(lambda x: liftCoyoneda([x, x])) == liftCoyoneda([1, 1, 2, 2])  #366 (line in Coconut source)
    assert liftA2((_coconut.operator.add), m, liftCoyoneda([10,])) == liftCoyoneda([11, 12])  #367 (line in Coconut source)
    assert list(toList(fmap(str, m))) == ["1", "2"]  #368 (line in Coconut source)
    assert traverse(lambda x: Just(x + 1), fmap((_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ())), m)) == Just(liftCoyoneda([3, 4]))  #369 (line in Coconut source)
    assert extract(fmap(str, liftCoyoneda(Env(1, 2)))) == "2"  #370 (line in Coconut source)
    assert lowerCoyoneda(hoistCoyoneda(tuple, fmap(str, m))) == ("1", "2")  #371 (line in Coconut source)
    assert index(fmap(str, liftCoyoneda(v)), "x") == "1"  #372 (line in Coconut source)
    assert lanToCoyoneda(coyonedaToLan(fmap(str, m))) == liftCoyoneda(["1", "2"])  #373 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_coyoneda)  #362 (line in Coconut source)


class Ask():  #376 (line in Coconut source)
    """An instruction with no Functor instance."""  #377 (line in Coconut source)


def test_free_coyoneda() -> None:  #380 (line in Coconut source)
    @do  #381 (line in Coconut source)
    async def twice():  #382 (line in Coconut source)
        x = await liftF(liftCoyoneda(Ask()))  #383 (line in Coconut source)
        y = await liftF(liftCoyoneda(Ask()))  #384 (line in Coconut source)
        return pure(x + y)  #385 (line in Coconut source)


    @_coconut_tco  #387 (line in Coconut source)
    def answer(m: Coyoneda) -> Maybe:  #387 (line in Coconut source)
        return _coconut_tail_call_of(Just)(m.func(21))  #387 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(answer, None, lambda: {"Coyoneda": lambda: Coyoneda, "Maybe": lambda: Maybe})  #387 (line in Coconut source)


    assert foldFree(answer, twice()) == Just(42)  #389 (line in Coconut source)


# Day convolution:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_free_coyoneda)  #380 (line in Coconut source)


def test_day() -> None:  #395 (line in Coconut source)
    d = Day([1, 2], Just(10), (_coconut.operator.add))  #396 (line in Coconut source)
    assert elim1(intro1([1,])) == [1,] == elim2(intro2([1,]))  #397 (line in Coconut source)
    assert (  #398 (line in Coconut source)
        dap(Day([1, 2], [10,], (_coconut.operator.add))) == [11, 12] == dap(swapped(Day([1, 2], [10,], (_coconut.operator.add)))))  #399 (line in Coconut source)
    assert dap(day([(_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ())),], [1, 2])) == [2, 3]  #401 (line in Coconut source)
    assert dap(fmap(str, Day([1, 2], [10,], (_coconut.operator.add)))) == ["11", "12"]  #402 (line in Coconut source)
    assert dap(trans2(lambda m: [m.x,], d)) == [11, 12]  #403 (line in Coconut source)
    assert dap(trans1(lambda xs: Just(xs[0]), d)) == Just(11)  #404 (line in Coconut source)
    triple = Day([1,], Day([2,], [3,], (_coconut_comma_op)), (_coconut_comma_op))  #405 (line in Coconut source)
    assert assoc(triple).left.left == [1,] and disassoc(assoc(triple)).right.right == [3,]  #406 (line in Coconut source)
    assert dap(trans1(dap, assoc(triple))) == [(1, (2, 3)),]  #407 (line in Coconut source)
    w = Day(Env(1, 2), Identity(3), (_coconut.operator.add))  #408 (line in Coconut source)
    assert extract(w) == 5 == extract(extend(extract, w))  #409 (line in Coconut source)
    r = Day(v, V2(10, 20), (_coconut.operator.add))  #410 (line in Coconut source)
    assert index(r, ("x", "y")) == 21 and index(tabulate(r, "".join), ("x", "y")) == "xy"  #411 (line in Coconut source)
    assert dap(liftA2((_coconut_comma_op), Day([1,], [2,], (_coconut.operator.add)), Day([3,], [4,], (_coconut.operator.mul)))) == [(3, 12),]  #412 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_day)  #395 (line in Coconut source)


def test_curried() -> None:  #415 (line in Coconut source)
    assert lowerCurried(liftCurried([1, 2])) == [1, 2]  #416 (line in Coconut source)
    assert lowerCurried(fmap(str, liftCurried([1, 2]))) == ["1", "2"]  #417 (line in Coconut source)
    assert lowerCurried(rap(liftCurried([(_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ())),]), liftCurried([1, 2]))) == [2, 3]  #418 (line in Coconut source)
    assert applied(Day([1, 2], liftCurried([10,]), (_coconut.operator.add))) == [11, 12]  #419 (line in Coconut source)
    assert dap(unapplied([1,]).runCurried([(_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ())),])) == [2,]  #420 (line in Coconut source)
    assert lowerCurried(toCurried(dap, [1, 2])) == [1, 2]  #421 (line in Coconut source)
    assert fromCurried(liftCurried, Day([1,], [2,], (_coconut.operator.add))) == [3,]  #422 (line in Coconut source)


# Kan extensions:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_curried)  #415 (line in Coconut source)


def test_ran() -> None:  #428 (line in Coconut source)
# Ran Identity h a is h a
    m = toRan(_coconut_lambda_partial(fmap, ((lambda _coconut_obj: _coconut_obj.runIdentity) if TYPE_CHECKING else _coconut.operator.attrgetter("runIdentity"))), [1, 2])  #430 (line in Coconut source)
    assert gran(fmap(Identity, m)) == [1, 2]  #431 (line in Coconut source)
    assert m.runRan(lambda x: Identity(x + 1)) == [2, 3]  #432 (line in Coconut source)
    assert fromRan(lambda xs: toRan(_coconut_lambda_partial(fmap, ((lambda _coconut_obj: _coconut_obj.runIdentity) if TYPE_CHECKING else _coconut.operator.attrgetter("runIdentity"))), xs), [Identity(1),]) == [1,]  #433 (line in Coconut source)
    nested = Ran(lambda f: Ran(lambda g: [g(f(1).runIdentity).runIdentity,]))  #434 (line in Coconut source)
    assert composeRan(nested).runRan(lambda x: Compose(Identity(Identity(x)))) == [1,]  #435 (line in Coconut source)
    assert decomposeRan(composeRan(nested)).runRan(Identity).runRan(Identity) == [1,]  #436 (line in Coconut source)
# and of a Representable functor, it's a position with a value
    r = repToRan("y", 5)  #438 (line in Coconut source)
    assert ranToRep(V2, r) == ("y", 5)  #439 (line in Coconut source)
    assert ranToComposedRep(V2, composedRepToRan([("x", 1), ("y", 2)])) == [  #440 (line in Coconut source)
        ("x", 1), ("y", 2)]  #441 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_ran)  #428 (line in Coconut source)


def test_lan() -> None:  #445 (line in Coconut source)
    m = fmap((((lambda _coconut_obj: _coconut_obj.runIdentity) if TYPE_CHECKING else _coconut.operator.attrgetter("runIdentity"))), glan([1, 2]))  #446 (line in Coconut source)
    assert toLan(_coconut_partial(fmap, Identity), m) == [1, 2]  #447 (line in Coconut source)
    assert fromLan(_coconut_partial(toLan, _coconut_partial(fmap, Identity)), [1,]) == [Identity(1),]  #448 (line in Coconut source)
    assert toLan(_coconut_partial(fmap, Identity), liftA2((_coconut.operator.add), m, m)) == [2, 3, 3, 4]  #449 (line in Coconut source)
    composed = composeLan(glan(glan([1,])))  #450 (line in Coconut source)
    assert composed.func(Compose(Identity(Identity(1)))) == Identity(Identity(1))  #451 (line in Coconut source)
    assert decomposeLan(composed).value.value == [1,]  #452 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_lan)  #445 (line in Coconut source)


def test_density() -> None:  #455 (line in Coconut source)
    d = liftDensity(Env(1, 2))  #456 (line in Coconut source)
    assert extract(d) == 2 == extract(extend(extract, d))  #457 (line in Coconut source)
    assert extract(fmap((_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ())), d)) == 3  #458 (line in Coconut source)
    assert extract(lanToDensity(densityToLan(d))) == 2  #459 (line in Coconut source)
    assert extract(liftA2((_coconut.operator.add), Density(sum, [1, 2]), Density(max, [4, 5]))) == 11  #460 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_density)  #455 (line in Coconut source)


def test_traced_table() -> None:  #463 (line in Coconut source)
    assert runTracedT(tabulate(TracedT(v), ident)).x(5) == (5, "x")  #464 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_traced_table)  #463 (line in Coconut source)
