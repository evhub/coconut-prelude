#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x9c0b8063

# Compiled with Coconut version 3.4.0-post_dev37
# This file was compiled from ../../prelude-source/tests/test_free_comonad.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""The free and comonad packages' other modules, and deriving Functor, Foldable, and Traversable."""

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

import prelude.Control.Alternative.Free as Alt  #5 (line in Coconut source)
import prelude.Control.Applicative.Trans.Free as ApT  #6 (line in Coconut source)
import prelude.Control.Monad.Free.Ap as FreeAp  #7 (line in Coconut source)
from prelude.Control.Monad.Free import Church  #8 (line in Coconut source)
import prelude.Control.Monad.Trans.Free as FreeT  #9 (line in Coconut source)
from prelude import alt  #10 (line in Coconut source)
from prelude import ap  #10 (line in Coconut source)
from prelude import asTypeOf  #10 (line in Coconut source)
from prelude import bind  #10 (line in Coconut source)
from prelude import deriving  #10 (line in Coconut source)
from prelude import empty  #10 (line in Coconut source)
from prelude import fmap  #10 (line in Coconut source)
from prelude import Foldable  #10 (line in Coconut source)
from prelude import Functor  #10 (line in Coconut source)
from prelude import Just  #10 (line in Coconut source)
from prelude import Left  #10 (line in Coconut source)
from prelude import liftA2  #10 (line in Coconut source)
from prelude import nothing  #10 (line in Coconut source)
from prelude import pure  #10 (line in Coconut source)
from prelude import Right  #10 (line in Coconut source)
from prelude import sequenceA  #10 (line in Coconut source)
from prelude import show  #10 (line in Coconut source)
from prelude import toList  #10 (line in Coconut source)
from prelude import Traversable  #10 (line in Coconut source)
from prelude import traverse  #10 (line in Coconut source)
from prelude.Control.Applicative.Free import runAp_  #14 (line in Coconut source)
from prelude.Control.Comonad import cfix  #15 (line in Coconut source)
from prelude.Control.Comonad import extend  #15 (line in Coconut source)
from prelude.Control.Comonad import extract  #15 (line in Coconut source)
from prelude.Control.Comonad import kfix  #15 (line in Coconut source)
from prelude.Control.Comonad.Cofree import Cofree  #16 (line in Coconut source)
from prelude.Control.Comonad.Cofree import coiter  #16 (line in Coconut source)
from prelude.Control.Comonad.Cofree import telescoped  #16 (line in Coconut source)
from prelude.Control.Comonad.Cofree import telescoped_  #16 (line in Coconut source)
from prelude.Control.Comonad.Cofree import unwrap  #16 (line in Coconut source)
from prelude.Control.Comonad.Env import Env  #17 (line in Coconut source)
from prelude.Control.Comonad.Env import EnvT  #17 (line in Coconut source)
from prelude.Control.Comonad.Env import ask  #17 (line in Coconut source)
from prelude.Control.Comonad.Env import asks  #17 (line in Coconut source)
from prelude.Control.Comonad.Env import lowerEnvT  #17 (line in Coconut source)
from prelude.Control.Comonad.Store import Store  #18 (line in Coconut source)
from prelude.Control.Comonad.Store import StoreT  #18 (line in Coconut source)
from prelude.Control.Comonad.Store import experiment  #18 (line in Coconut source)
from prelude.Control.Comonad.Store import lowerPeek  #18 (line in Coconut source)
from prelude.Control.Comonad.Store import lowerPos  #18 (line in Coconut source)
from prelude.Control.Comonad.Store import peek  #18 (line in Coconut source)
from prelude.Control.Comonad.Store import peeks  #18 (line in Coconut source)
from prelude.Control.Comonad.Store import pos  #18 (line in Coconut source)
from prelude.Control.Comonad.Traced import Traced  #19 (line in Coconut source)
from prelude.Control.Comonad.Traced import trace  #19 (line in Coconut source)
from prelude.Control.Comonad.Traced import traces  #19 (line in Coconut source)
from prelude.Control.Comonad.Trans.Class import cohoist  #20 (line in Coconut source)
from prelude.Control.Comonad.Trans.Class import lower  #20 (line in Coconut source)
from prelude.Control.Comonad.Trans.Cofree import CofreeF  #21 (line in Coconut source)
from prelude.Control.Comonad.Trans.Cofree import CofreeT  #21 (line in Coconut source)
from prelude.Control.Comonad.Trans.Cofree import cofree  #21 (line in Coconut source)
from prelude.Control.Comonad.Trans.Cofree import coiterT  #21 (line in Coconut source)
from prelude.Control.Comonad.Trans.Cofree import headF  #21 (line in Coconut source)
from prelude.Control.Comonad.Trans.Cofree import runCofree  #21 (line in Coconut source)
from prelude.Control.Comonad.Trans.Cofree import tailF  #21 (line in Coconut source)
from prelude.Control.Comonad.Trans.Cofree import transCofreeT  #21 (line in Coconut source)
from prelude.Control.Comonad.Trans.Coiter import runCoiter  #31 (line in Coconut source)
from prelude.Control.Comonad.Trans.Coiter import unfold as unfoldT  #32 (line in Coconut source)
from prelude.Control.Comonad.Trans.Identity import IdentityT  #33 (line in Coconut source)
from prelude.Control.Lens import ix  #34 (line in Coconut source)
from prelude.Control.Lens import over  #34 (line in Coconut source)
from prelude.Control.Lens import view  #34 (line in Coconut source)
from prelude.Control.Monad.Free import FreeMonad  #35 (line in Coconut source)
from prelude.Control.Monad.Free import foldFree  #35 (line in Coconut source)
from prelude.Control.Monad.Free.Class import wrapT  #36 (line in Coconut source)
from prelude.Control.Monad.Free.TH import makeFree  #37 (line in Coconut source)
from prelude.Control.Monad.Free.TH import makeFreeCon  #37 (line in Coconut source)
from prelude.Control.Monad.State import StateT  #38 (line in Coconut source)
from prelude.Control.Monad.State import evalStateT  #38 (line in Coconut source)
from prelude.Control.Monad.State import get  #38 (line in Coconut source)
from prelude.Control.Monad.State import put  #38 (line in Coconut source)
from prelude.Control.Monad.State import evalState  #39 (line in Coconut source)
from prelude.Control.Monad.Trans.Iter import iter as iterOnce  #40 (line in Coconut source)
from prelude.Control.Monad.Trans.Iter import runIter  #41 (line in Coconut source)
from prelude.Data.Functor.Identity import Identity  #42 (line in Coconut source)
from prelude.Data.Functor.Composition import compose  #43 (line in Coconut source)
from prelude.Data.Functor.Composition import decompose  #43 (line in Coconut source)
from prelude.Data.List.NonEmpty import NonEmpty  #44 (line in Coconut source)
from prelude.Data.Tree import Node  #45 (line in Coconut source)
from prelude.base.do_notation import do  #46 (line in Coconut source)
from prelude.tests.helpers import raised  #47 (line in Coconut source)


# deriving:


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #54 (line in Coconut source)
@deriving(Functor, Foldable, Traversable)  #53 (line in Coconut source)
@_coconut.class_named(_coconut_py_str('Search'))  #54 (line in Coconut source)
class _coconut_union_Search(_coconut.union_base, _coconut.typing.Generic[_coconut_typevar_A_0]):  #54 (line in Coconut source)
    __slots__ = ()  #54 (line in Coconut source)
    if TYPE_CHECKING:  #54 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Type[_coconut_union_Search[_coconut.typing.Any]], ...]]'  #54 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Search[_coconut.typing.Any]]]'  #54 (line in Coconut source)
    else:  #54 (line in Coconut source)
        _coconut_union_variants = ('Leaf', 'Branch')  #54 (line in Coconut source)
class Leaf(_coconut_union_Search[_coconut_typevar_A_0], _coconut.collections.namedtuple("Leaf", ()), _coconut.union_variant):  #55 (line in Coconut source)
    __slots__ = ()  #55 (line in Coconut source)
    _coconut_is_data = True  #55 (line in Coconut source)
    __match_args__ = ()  #55 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #55 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #55 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #55 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #55 (line in Coconut source)
    def __eq__(self, other):  #55 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #55 (line in Coconut source)
    def __hash__(self):  #55 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #55 (line in Coconut source)
    if not TYPE_CHECKING:  #55 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #55 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #55 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #55 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #55 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #55 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #55 (line in Coconut source)

if TYPE_CHECKING:  #56 (line in Coconut source)
    class _coconut_data_fields_Branch(_coconut.typing.Tuple['Search[_coconut_typevar_A_0]', '_coconut_typevar_A_0', 'Search[_coconut_typevar_A_0]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #56 (line in Coconut source)
        __match_args__ = ('left', 'value', 'right')  #56 (line in Coconut source)
        def __new__(cls, left: 'Search[_coconut_typevar_A_0]', value: '_coconut_typevar_A_0', right: 'Search[_coconut_typevar_A_0]'):  #56 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #56 (line in Coconut source)
        @_coconut.property  #56 (line in Coconut source)
        def left(self) -> 'Search[_coconut_typevar_A_0]':  #56 (line in Coconut source)
            raise _coconut.NotImplementedError()  #56 (line in Coconut source)
        @_coconut.property  #56 (line in Coconut source)
        def value(self) -> '_coconut_typevar_A_0':  #56 (line in Coconut source)
            raise _coconut.NotImplementedError()  #56 (line in Coconut source)
        @_coconut.property  #56 (line in Coconut source)
        def right(self) -> 'Search[_coconut_typevar_A_0]':  #56 (line in Coconut source)
            raise _coconut.NotImplementedError()  #56 (line in Coconut source)
else:  #56 (line in Coconut source)
    class _coconut_data_fields_Branch(_coconut.typing.NamedTuple("Branch", [("left", 'Search[_coconut_typevar_A_0]'), ("value", '_coconut_typevar_A_0'), ("right", 'Search[_coconut_typevar_A_0]')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #56 (line in Coconut source)
        __slots__ = ()  #56 (line in Coconut source)
class Branch(_coconut_union_Search[_coconut_typevar_A_0], _coconut_data_fields_Branch[_coconut_typevar_A_0], _coconut.union_variant):  #56 (line in Coconut source)
    __slots__ = ()  #56 (line in Coconut source)
    _coconut_is_data = True  #56 (line in Coconut source)
    __match_args__ = ('left', 'value', 'right')  #56 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #56 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #56 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #56 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #56 (line in Coconut source)
    def __eq__(self, other):  #56 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #56 (line in Coconut source)
    def __hash__(self):  #56 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #56 (line in Coconut source)
    if not TYPE_CHECKING:  #56 (line in Coconut source)
        left: Search[_coconut_typevar_A_0]  #56 (line in Coconut source)
        value: _coconut_typevar_A_0  #56 (line in Coconut source)
        right: Search[_coconut_typevar_A_0]  #56 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #56 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #56 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #56 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #56 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #56 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (left, value, right,) = _coconut.data_field_getters(3)  #56 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #56 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('left', 'value', 'right'))  #56 (line in Coconut source)


if TYPE_CHECKING:  #54 (line in Coconut source)
    Search = _coconut.typing.Union[Leaf[_coconut_typevar_A_0], Branch[_coconut_typevar_A_0]]  #54 (line in Coconut source)
else:  #54 (line in Coconut source)
    _coconut_union_Search.__union_variants__ = (Leaf, Branch)  #54 (line in Coconut source)
    _coconut_union_Search.__union__ = _coconut_union_Search  #54 (line in Coconut source)
    Search = _coconut_union_Search  #54 (line in Coconut source)

_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #59 (line in Coconut source)
if TYPE_CHECKING:  #59 (line in Coconut source)
    Pairs = _coconut.TypeAliasType("Pairs", '_coconut.typing.Sequence[(_coconut.typing.Tuple[_coconut_typevar_A_1, str])]', type_params=(_coconut_typevar_A_1,))  # type: _coconut.typing.TypeAlias  #59 (line in Coconut source)
else:  #59 (line in Coconut source)
    Pairs = _coconut_type_alias('Pairs', '_coconut.typing.Sequence[(_coconut.typing.Tuple[_coconut_typevar_A_1, str])]', _coconut.globals(), None, None, (_coconut_typevar_A_1,))  #59 (line in Coconut source)



_coconut_typevar_E_0 = _coconut.typing.TypeVar("_coconut_typevar_E_0", infer_variance=True)  #63 (line in Coconut source)
_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #63 (line in Coconut source)
if TYPE_CHECKING:  #63 (line in Coconut source)
    class _coconut_data_fields_Many(_coconut.typing.Tuple['str', '_coconut_typevar_A_2', '_coconut.typing.Iterable[_coconut_typevar_A_2]', 'T.Dict[str, T.List[_coconut_typevar_A_2]]', 'Pairs[_coconut_typevar_A_2]', '_coconut.typing.Optional[_coconut_typevar_A_2]', '_coconut_typevar_E_0', '_coconut.typing.Callable[[_coconut_typevar_E_0], _coconut.typing.Sequence[_coconut_typevar_A_2]]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_E_0, _coconut_typevar_A_2]):  #63 (line in Coconut source)
        __match_args__ = ('label', 'one', 'several', 'nested', 'pairs', 'maybe', 'env', 'run')  #63 (line in Coconut source)
        def __new__(cls,  #63 (line in Coconut source)
            label: 'str',  #64 (line in Coconut source)
            one: '_coconut_typevar_A_2',  #65 (line in Coconut source)
            several: '_coconut.typing.Iterable[_coconut_typevar_A_2]',  #66 (line in Coconut source)
            nested: 'T.Dict[str, T.List[_coconut_typevar_A_2]]',  #67 (line in Coconut source)
            pairs: 'Pairs[_coconut_typevar_A_2]',  #68 (line in Coconut source)
            maybe: '_coconut.typing.Optional[_coconut_typevar_A_2]',  #69 (line in Coconut source)
            env: '_coconut_typevar_E_0',  #70 (line in Coconut source)
            run: '_coconut.typing.Callable[[_coconut_typevar_E_0], _coconut.typing.Sequence[_coconut_typevar_A_2]]'):  #71 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #63 (line in Coconut source)
        @_coconut.property  #63 (line in Coconut source)
        def label(self) -> 'str':  #63 (line in Coconut source)
            raise _coconut.NotImplementedError()  #63 (line in Coconut source)
        @_coconut.property  #63 (line in Coconut source)
        def one(self) -> '_coconut_typevar_A_2':  #63 (line in Coconut source)
            raise _coconut.NotImplementedError()  #63 (line in Coconut source)
        @_coconut.property  #63 (line in Coconut source)
        def several(self) -> '_coconut.typing.Iterable[_coconut_typevar_A_2]':  #63 (line in Coconut source)
            raise _coconut.NotImplementedError()  #63 (line in Coconut source)
        @_coconut.property  #63 (line in Coconut source)
        def nested(self) -> 'T.Dict[str, T.List[_coconut_typevar_A_2]]':  #63 (line in Coconut source)
            raise _coconut.NotImplementedError()  #63 (line in Coconut source)
        @_coconut.property  #63 (line in Coconut source)
        def pairs(self) -> 'Pairs[_coconut_typevar_A_2]':  #63 (line in Coconut source)
            raise _coconut.NotImplementedError()  #63 (line in Coconut source)
        @_coconut.property  #63 (line in Coconut source)
        def maybe(self) -> '_coconut.typing.Optional[_coconut_typevar_A_2]':  #63 (line in Coconut source)
            raise _coconut.NotImplementedError()  #63 (line in Coconut source)
        @_coconut.property  #63 (line in Coconut source)
        def env(self) -> '_coconut_typevar_E_0':  #63 (line in Coconut source)
            raise _coconut.NotImplementedError()  #63 (line in Coconut source)
        @_coconut.property  #63 (line in Coconut source)
        def run(self) -> '_coconut.typing.Callable[[_coconut_typevar_E_0], _coconut.typing.Sequence[_coconut_typevar_A_2]]':  #63 (line in Coconut source)
            raise _coconut.NotImplementedError()  #63 (line in Coconut source)
else:  #63 (line in Coconut source)
    class _coconut_data_fields_Many(_coconut.typing.NamedTuple("Many", [("label", 'str'), ("one", '_coconut_typevar_A_2'), ("several", '_coconut.typing.Iterable[_coconut_typevar_A_2]'), ("nested", 'T.Dict[str, T.List[_coconut_typevar_A_2]]'), ("pairs", 'Pairs[_coconut_typevar_A_2]'), ("maybe", '_coconut.typing.Optional[_coconut_typevar_A_2]'), ("env", '_coconut_typevar_E_0'), ("run", '_coconut.typing.Callable[[_coconut_typevar_E_0], _coconut.typing.Sequence[_coconut_typevar_A_2]]')]), _coconut.typing.Generic[_coconut_typevar_E_0, _coconut_typevar_A_2]):  #63 (line in Coconut source)
        __slots__ = ()  #63 (line in Coconut source)
@deriving(Functor, Foldable)  #62 (line in Coconut source)
class Many(_coconut_data_fields_Many[_coconut_typevar_E_0, _coconut_typevar_A_2], _coconut.typing.Generic[_coconut_typevar_E_0, _coconut_typevar_A_2]):  #63 (line in Coconut source)
    __slots__ = ()  #63 (line in Coconut source)
    _coconut_is_data = True  #63 (line in Coconut source)
    __match_args__ = ('label', 'one', 'several', 'nested', 'pairs', 'maybe', 'env', 'run')  #63 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #63 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #63 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #63 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #63 (line in Coconut source)
    def __eq__(self, other):  #63 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #63 (line in Coconut source)
    def __hash__(self):  #63 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #63 (line in Coconut source)
    if not TYPE_CHECKING:  #63 (line in Coconut source)
        label: str  #63 (line in Coconut source)
        one: _coconut_typevar_A_2  #63 (line in Coconut source)
        several: _coconut.typing.Iterable[_coconut_typevar_A_2]  #63 (line in Coconut source)
        nested: T.Dict[str, T.List[_coconut_typevar_A_2]]  #63 (line in Coconut source)
        pairs: Pairs[_coconut_typevar_A_2]  #63 (line in Coconut source)
        maybe: _coconut.typing.Optional[_coconut_typevar_A_2]  #63 (line in Coconut source)
        env: _coconut_typevar_E_0  #63 (line in Coconut source)
        run: _coconut.typing.Callable[[_coconut_typevar_E_0], _coconut.typing.Sequence[_coconut_typevar_A_2]]  #63 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #63 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #63 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #63 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #63 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #63 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (label, one, several, nested, pairs, maybe, env, run,) = _coconut.data_field_getters(8)  #63 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #63 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('label', 'one', 'several', 'nested', 'pairs', 'maybe', 'env', 'run'))  #63 (line in Coconut source)


@deriving(Functor)  #75 (line in Coconut source)
class Loose(_coconut.collections.namedtuple("Loose", ('x',))):  #76 (line in Coconut source)
    __slots__ = ()  #76 (line in Coconut source)
    _coconut_is_data = True  #76 (line in Coconut source)
    __match_args__ = ('x',)  #76 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #76 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #76 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #76 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #76 (line in Coconut source)
    def __eq__(self, other):  #76 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #76 (line in Coconut source)
    def __hash__(self):  #76 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #76 (line in Coconut source)
    if not TYPE_CHECKING:  #76 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #76 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #76 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #76 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #76 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #76 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (x,) = _coconut.data_field_getters(1)  #76 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #76 (line in Coconut source)



_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #80 (line in Coconut source)
if TYPE_CHECKING:  #80 (line in Coconut source)
    class _coconut_data_fields_Backwards(_coconut.typing.Tuple['_coconut.typing.Callable[[_coconut_typevar_A_3], int]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_3]):  #80 (line in Coconut source)
        __match_args__ = ('takes',)  #80 (line in Coconut source)
        def __new__(cls, takes: '_coconut.typing.Callable[[_coconut_typevar_A_3], int]'):  #80 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #80 (line in Coconut source)
        @_coconut.property  #80 (line in Coconut source)
        def takes(self) -> '_coconut.typing.Callable[[_coconut_typevar_A_3], int]':  #80 (line in Coconut source)
            raise _coconut.NotImplementedError()  #80 (line in Coconut source)
else:  #80 (line in Coconut source)
    class _coconut_data_fields_Backwards(_coconut.typing.NamedTuple("Backwards", [("takes", '_coconut.typing.Callable[[_coconut_typevar_A_3], int]')]), _coconut.typing.Generic[_coconut_typevar_A_3]):  #80 (line in Coconut source)
        __slots__ = ()  #80 (line in Coconut source)
@deriving(Functor)  #79 (line in Coconut source)
class Backwards(_coconut_data_fields_Backwards[_coconut_typevar_A_3], _coconut.typing.Generic[_coconut_typevar_A_3]):  #80 (line in Coconut source)
    __slots__ = ()  #80 (line in Coconut source)
    _coconut_is_data = True  #80 (line in Coconut source)
    __match_args__ = ('takes',)  #80 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #80 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #80 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #80 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #80 (line in Coconut source)
    def __eq__(self, other):  #80 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #80 (line in Coconut source)
    def __hash__(self):  #80 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #80 (line in Coconut source)
    if not TYPE_CHECKING:  #80 (line in Coconut source)
        takes: _coconut.typing.Callable[[_coconut_typevar_A_3], int]  #80 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #80 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #80 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #80 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #80 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #80 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (takes,) = _coconut.data_field_getters(1)  #80 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #80 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('takes',))  #80 (line in Coconut source)


def test_deriving_functor() -> None:  #83 (line in Coconut source)
    tree: T.Any = Branch(Branch(Leaf(), 1, Leaf()), 2, Leaf())  #84 (line in Coconut source)
    assert fmap(str, tree) == Branch(Branch(Leaf(), "1", Leaf()), "2", Leaf())  #85 (line in Coconut source)
    assert (list)(toList(tree)) == [1, 2]  #86 (line in Coconut source)
    assert sum(toList(tree)) == 3  #87 (line in Coconut source)
    assert traverse((lambda x: Just(x + 1) if x < 5 else nothing), tree) == Just(fmap(_coconut_partial((_coconut.operator.add), 1), tree))  #88 (line in Coconut source)
    assert traverse((lambda x: Just(x) if x < 2 else nothing), tree) == nothing  #89 (line in Coconut source)
    assert (asTypeOf)(traverse(Just, Leaf()), nothing) == Just(Leaf())  #90 (line in Coconut source)

    many: T.Any = Many("a", 1, [2, 3], {"k": [4,]}, [(5, "five"),], None, 10, lambda e: [e, 6])  #92 (line in Coconut source)
    more = fmap(_coconut_partial((_coconut.operator.mul), 2), many)  #93 (line in Coconut source)
    assert more[:7] == ("a", 2, [4, 6], {"k": [8,]}, [(10, "five"),], None, 10)  #94 (line in Coconut source)
    assert more.run(1) == [2, 12]  #95 (line in Coconut source)
    assert (list)(toList(many)) == [1, 2, 3, 4, 5]  #96 (line in Coconut source)
    assert fmap(str, many._replace(maybe=7)).maybe == "7"  #97 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_deriving_functor)  #83 (line in Coconut source)


def test_deriving_errors() -> None:  #100 (line in Coconut source)
    assert "needs a type parameter" in str(raised(lambda: fmap(str, Loose(1))))  #101 (line in Coconut source)
    assert "can't derive" in str(raised(lambda: fmap(str, Backwards(lambda x: x))))  #102 (line in Coconut source)


# makeFree:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_deriving_errors)  #100 (line in Coconut source)


_coconut_typevar_Next_0 = _coconut.typing.TypeVar("_coconut_typevar_Next_0", infer_variance=True)  #108 (line in Coconut source)
class _coconut_union_Teletype(_coconut.union_base, _coconut.typing.Generic[_coconut_typevar_Next_0]):  #108 (line in Coconut source)
    __slots__ = ()  #108 (line in Coconut source)
    if TYPE_CHECKING:  #108 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Type[_coconut_union_Teletype[_coconut.typing.Any]], ...]]'  #108 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Teletype[_coconut.typing.Any]]]'  #108 (line in Coconut source)
    else:  #108 (line in Coconut source)
        _coconut_union_variants = ('GetLine', 'PutLine', 'Exit')  #108 (line in Coconut source)
_coconut.class_named(_coconut_py_str('Teletype'))(_coconut_union_Teletype)  #108 (line in Coconut source)
if TYPE_CHECKING:  #109 (line in Coconut source)
    class _coconut_data_fields_GetLine(_coconut.typing.Tuple['_coconut.typing.Callable[[str], _coconut_typevar_Next_0]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_Next_0]):  #109 (line in Coconut source)
        __match_args__ = ('cont',)  #109 (line in Coconut source)
        def __new__(cls, cont: '_coconut.typing.Callable[[str], _coconut_typevar_Next_0]'):  #109 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #109 (line in Coconut source)
        @_coconut.property  #109 (line in Coconut source)
        def cont(self) -> '_coconut.typing.Callable[[str], _coconut_typevar_Next_0]':  #109 (line in Coconut source)
            raise _coconut.NotImplementedError()  #109 (line in Coconut source)
else:  #109 (line in Coconut source)
    class _coconut_data_fields_GetLine(_coconut.typing.NamedTuple("GetLine", [("cont", '_coconut.typing.Callable[[str], _coconut_typevar_Next_0]')]), _coconut.typing.Generic[_coconut_typevar_Next_0]):  #109 (line in Coconut source)
        __slots__ = ()  #109 (line in Coconut source)
class GetLine(_coconut_union_Teletype[_coconut_typevar_Next_0], _coconut_data_fields_GetLine[_coconut_typevar_Next_0], _coconut.union_variant):  #109 (line in Coconut source)
    __slots__ = ()  #109 (line in Coconut source)
    _coconut_is_data = True  #109 (line in Coconut source)
    __match_args__ = ('cont',)  #109 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #109 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #109 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #109 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #109 (line in Coconut source)
    def __eq__(self, other):  #109 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #109 (line in Coconut source)
    def __hash__(self):  #109 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #109 (line in Coconut source)
    if not TYPE_CHECKING:  #109 (line in Coconut source)
        cont: _coconut.typing.Callable[[str], _coconut_typevar_Next_0]  #109 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #109 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #109 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #109 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #109 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #109 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (cont,) = _coconut.data_field_getters(1)  #109 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #109 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('cont',))  #109 (line in Coconut source)
if TYPE_CHECKING:  #110 (line in Coconut source)
    class _coconut_data_fields_PutLine(_coconut.typing.Tuple['str', '_coconut_typevar_Next_0'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_Next_0]):  #110 (line in Coconut source)
        __match_args__ = ('line', 'next')  #110 (line in Coconut source)
        def __new__(cls, line: 'str', next: '_coconut_typevar_Next_0'):  #110 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #110 (line in Coconut source)
        @_coconut.property  #110 (line in Coconut source)
        def line(self) -> 'str':  #110 (line in Coconut source)
            raise _coconut.NotImplementedError()  #110 (line in Coconut source)
        @_coconut.property  #110 (line in Coconut source)
        def next(self) -> '_coconut_typevar_Next_0':  #110 (line in Coconut source)
            raise _coconut.NotImplementedError()  #110 (line in Coconut source)
else:  #110 (line in Coconut source)
    class _coconut_data_fields_PutLine(_coconut.typing.NamedTuple("PutLine", [("line", 'str'), ("next", '_coconut_typevar_Next_0')]), _coconut.typing.Generic[_coconut_typevar_Next_0]):  #110 (line in Coconut source)
        __slots__ = ()  #110 (line in Coconut source)
class PutLine(_coconut_union_Teletype[_coconut_typevar_Next_0], _coconut_data_fields_PutLine[_coconut_typevar_Next_0], _coconut.union_variant):  #110 (line in Coconut source)
    __slots__ = ()  #110 (line in Coconut source)
    _coconut_is_data = True  #110 (line in Coconut source)
    __match_args__ = ('line', 'next')  #110 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #110 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #110 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #110 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #110 (line in Coconut source)
    def __eq__(self, other):  #110 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #110 (line in Coconut source)
    def __hash__(self):  #110 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #110 (line in Coconut source)
    if not TYPE_CHECKING:  #110 (line in Coconut source)
        line: str  #110 (line in Coconut source)
        next: _coconut_typevar_Next_0  #110 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #110 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #110 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #110 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #110 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #110 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (line, next,) = _coconut.data_field_getters(2)  #110 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #110 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('line', 'next'))  #110 (line in Coconut source)
class Exit(_coconut_union_Teletype[_coconut_typevar_Next_0], _coconut.collections.namedtuple("Exit", ()), _coconut.union_variant):  #111 (line in Coconut source)
    __slots__ = ()  #111 (line in Coconut source)
    _coconut_is_data = True  #111 (line in Coconut source)
    __match_args__ = ()  #111 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #111 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #111 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #111 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #111 (line in Coconut source)
    def __eq__(self, other):  #111 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #111 (line in Coconut source)
    def __hash__(self):  #111 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #111 (line in Coconut source)
    if not TYPE_CHECKING:  #111 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #111 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #111 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #111 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #111 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #111 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #111 (line in Coconut source)



if TYPE_CHECKING:  #108 (line in Coconut source)
    Teletype = _coconut.typing.Union[GetLine[_coconut_typevar_Next_0], PutLine[_coconut_typevar_Next_0], Exit[_coconut_typevar_Next_0]]  #108 (line in Coconut source)
else:  #108 (line in Coconut source)
    _coconut_union_Teletype.__union_variants__ = (GetLine, PutLine, Exit)  #108 (line in Coconut source)
    _coconut_union_Teletype.__union__ = _coconut_union_Teletype  #108 (line in Coconut source)
    Teletype = _coconut_union_Teletype  #108 (line in Coconut source)

getLine, putLine, exit_ = makeFree(Teletype)  #114 (line in Coconut source)


_coconut_typevar_Next_1 = _coconut.typing.TypeVar("_coconut_typevar_Next_1", infer_variance=True)  #117 (line in Coconut source)
if TYPE_CHECKING:  #117 (line in Coconut source)
    class _coconut_data_fields_Ask(_coconut.typing.Tuple['str', '_coconut.typing.Callable[[str, int], _coconut_typevar_Next_1]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_Next_1]):  #117 (line in Coconut source)
        __match_args__ = ('question', 'both')  #117 (line in Coconut source)
        def __new__(cls, question: 'str', both: '_coconut.typing.Callable[[str, int], _coconut_typevar_Next_1]'):  #117 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #117 (line in Coconut source)
        @_coconut.property  #117 (line in Coconut source)
        def question(self) -> 'str':  #117 (line in Coconut source)
            raise _coconut.NotImplementedError()  #117 (line in Coconut source)
        @_coconut.property  #117 (line in Coconut source)
        def both(self) -> '_coconut.typing.Callable[[str, int], _coconut_typevar_Next_1]':  #117 (line in Coconut source)
            raise _coconut.NotImplementedError()  #117 (line in Coconut source)
else:  #117 (line in Coconut source)
    class _coconut_data_fields_Ask(_coconut.typing.NamedTuple("Ask", [("question", 'str'), ("both", '_coconut.typing.Callable[[str, int], _coconut_typevar_Next_1]')]), _coconut.typing.Generic[_coconut_typevar_Next_1]):  #117 (line in Coconut source)
        __slots__ = ()  #117 (line in Coconut source)
class Ask(_coconut_data_fields_Ask[_coconut_typevar_Next_1], _coconut.typing.Generic[_coconut_typevar_Next_1]):  #117 (line in Coconut source)
    __slots__ = ()  #117 (line in Coconut source)
    _coconut_is_data = True  #117 (line in Coconut source)
    __match_args__ = ('question', 'both')  #117 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #117 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #117 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #117 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #117 (line in Coconut source)
    def __eq__(self, other):  #117 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #117 (line in Coconut source)
    def __hash__(self):  #117 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #117 (line in Coconut source)
    if not TYPE_CHECKING:  #117 (line in Coconut source)
        question: str  #117 (line in Coconut source)
        both: _coconut.typing.Callable[[str, int], _coconut_typevar_Next_1]  #117 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #117 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #117 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #117 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #117 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #117 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (question, both,) = _coconut.data_field_getters(2)  #117 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #117 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('question', 'both'))  #117 (line in Coconut source)


_coconut_typevar_Next_2 = _coconut.typing.TypeVar("_coconut_typevar_Next_2", infer_variance=True)  #120 (line in Coconut source)
if TYPE_CHECKING:  #120 (line in Coconut source)
    class _coconut_data_fields_Twice(_coconut.typing.Tuple['_coconut_typevar_Next_2', '_coconut_typevar_Next_2'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_Next_2]):  #120 (line in Coconut source)
        __match_args__ = ('x', 'y')  #120 (line in Coconut source)
        def __new__(cls, x: '_coconut_typevar_Next_2', y: '_coconut_typevar_Next_2'):  #120 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #120 (line in Coconut source)
        @_coconut.property  #120 (line in Coconut source)
        def x(self) -> '_coconut_typevar_Next_2':  #120 (line in Coconut source)
            raise _coconut.NotImplementedError()  #120 (line in Coconut source)
        @_coconut.property  #120 (line in Coconut source)
        def y(self) -> '_coconut_typevar_Next_2':  #120 (line in Coconut source)
            raise _coconut.NotImplementedError()  #120 (line in Coconut source)
else:  #120 (line in Coconut source)
    class _coconut_data_fields_Twice(_coconut.typing.NamedTuple("Twice", [("x", '_coconut_typevar_Next_2'), ("y", '_coconut_typevar_Next_2')]), _coconut.typing.Generic[_coconut_typevar_Next_2]):  #120 (line in Coconut source)
        __slots__ = ()  #120 (line in Coconut source)
class Twice(_coconut_data_fields_Twice[_coconut_typevar_Next_2], _coconut.typing.Generic[_coconut_typevar_Next_2]):  #120 (line in Coconut source)
    __slots__ = ()  #120 (line in Coconut source)
    _coconut_is_data = True  #120 (line in Coconut source)
    __match_args__ = ('x', 'y')  #120 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #120 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #120 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #120 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #120 (line in Coconut source)
    def __eq__(self, other):  #120 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #120 (line in Coconut source)
    def __hash__(self):  #120 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #120 (line in Coconut source)
    if not TYPE_CHECKING:  #120 (line in Coconut source)
        x: _coconut_typevar_Next_2  #120 (line in Coconut source)
        y: _coconut_typevar_Next_2  #120 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #120 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #120 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #120 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #120 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #120 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (x, y,) = _coconut.data_field_getters(2)  #120 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #120 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('x', 'y'))  #120 (line in Coconut source)


if TYPE_CHECKING:  #123 (line in Coconut source)
    @_coconut_tco  #123 (line in Coconut source)
    def on_state(fx: Teletype[T.Any]) -> T.Any:  #123 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #123 (line in Coconut source)
            if _coconut.isinstance(fx, GetLine) or _coconut.isinstance(fx, PutLine) or _coconut.isinstance(fx, Exit):  #123 (line in Coconut source)
                pass  #123 (line in Coconut source)
            else:  #123 (line in Coconut source)
                _coconut.match_must_be_total(fx)  #123 (line in Coconut source)
        if _coconut.isinstance(fx, GetLine):  #125 (line in Coconut source)
            cont = fx.cont  #125 (line in Coconut source)
            @_coconut_tco  #126 (line in Coconut source)
            @_coconut_match_params('1 _coconut_match_arg_0')  #126 (line in Coconut source)
            def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #126 (line in Coconut source)
                _coconut_match_check_0 = False  #126 (line in Coconut source)
                if TYPE_CHECKING:  #126 (line in Coconut source)
                    _coconut_match_set_name_given = _coconut_sentinel  #126 (line in Coconut source)
                    _coconut_match_set_name_said = _coconut_sentinel  #126 (line in Coconut source)
                    given = _coconut_sentinel  #126 (line in Coconut source)
                    said = _coconut_sentinel  #126 (line in Coconut source)
                _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #126 (line in Coconut source)

                _coconut_match_args_len = _coconut.len(_coconut_match_args)  #126 (line in Coconut source)
                if _coconut_match_args_len == 1:  #126 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_match_args[0]  #126 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list) or _coconut.isinstance(_coconut_match_temp_0, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_0) == 2):  #126 (line in Coconut source)
                        _coconut_match_set_name_given = _coconut_match_temp_0[0]  #126 (line in Coconut source)
                        _coconut_match_set_name_said = _coconut_match_temp_0[1]  #126 (line in Coconut source)
                        if not _coconut_match_kwargs:  #126 (line in Coconut source)
                            _coconut_match_check_0 = True  #126 (line in Coconut source)
                if _coconut_match_check_0:  #126 (line in Coconut source)
                    given = _coconut_match_set_name_given  #126 (line in Coconut source)
                    said = _coconut_match_set_name_said  #126 (line in Coconut source)
                if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_0, _coconut.str_like_types)):  #126 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'get `bind` ((def ((given, said)) => put((given[1:], said)) `bind` (_ => pure(cont(given[0])))))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #126 (line in Coconut source)
                if _coconut_match_check_0 is False:  #126 (line in Coconut source)
                    raise _coconut_FunctionMatchError('get `bind` ((def ((given, said)) => put((given[1:], said)) `bind` (_ => pure(cont(given[0])))))', _coconut_match_args, _coconut_match_kwargs)  #126 (line in Coconut source)
                return _coconut_tail_call_of((bind))(put((given[1:], said)), (lambda _: pure(cont(given[0]))))  #126 (line in Coconut source)

            return (bind)(get, ((_coconut_lambda_0)))  #126 (line in Coconut source)
        if _coconut.isinstance(fx, PutLine):  #127 (line in Coconut source)
            line = fx.line  #127 (line in Coconut source)
            rest = fx.next  #127 (line in Coconut source)
            @_coconut_tco  #128 (line in Coconut source)
            @_coconut_match_params('1 _coconut_match_arg_0')  #128 (line in Coconut source)
            def _coconut_lambda_1(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #128 (line in Coconut source)
                _coconut_match_check_1 = False  #128 (line in Coconut source)
                if TYPE_CHECKING:  #128 (line in Coconut source)
                    _coconut_match_set_name_given = _coconut_sentinel  #128 (line in Coconut source)
                    _coconut_match_set_name_said = _coconut_sentinel  #128 (line in Coconut source)
                    given = _coconut_sentinel  #128 (line in Coconut source)
                    said = _coconut_sentinel  #128 (line in Coconut source)
                _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #128 (line in Coconut source)

                _coconut_match_args_len = _coconut.len(_coconut_match_args)  #128 (line in Coconut source)
                if _coconut_match_args_len == 1:  #128 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_args[0]  #128 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list) or _coconut.isinstance(_coconut_match_temp_1, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_1) == 2):  #128 (line in Coconut source)
                        _coconut_match_set_name_given = _coconut_match_temp_1[0]  #128 (line in Coconut source)
                        _coconut_match_set_name_said = _coconut_match_temp_1[1]  #128 (line in Coconut source)
                        if not _coconut_match_kwargs:  #128 (line in Coconut source)
                            _coconut_match_check_1 = True  #128 (line in Coconut source)
                if _coconut_match_check_1:  #128 (line in Coconut source)
                    given = _coconut_match_set_name_given  #128 (line in Coconut source)
                    said = _coconut_match_set_name_said  #128 (line in Coconut source)
                if _coconut_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_1, _coconut.str_like_types)):  #128 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(PutLine(line, rest)) = get `bind` ((def ((given, said)) => put((given, said + [line])) `bind` (_ => pure(rest))))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #128 (line in Coconut source)
                if _coconut_match_check_1 is False:  #128 (line in Coconut source)
                    raise _coconut_FunctionMatchError('case(PutLine(line, rest)) = get `bind` ((def ((given, said)) => put((given, said + [line])) `bind` (_ => pure(rest))))', _coconut_match_args, _coconut_match_kwargs)  #128 (line in Coconut source)
                return _coconut_tail_call_of((bind))(put((given, said + [line,])), (lambda _: pure(rest)))  #128 (line in Coconut source)

            return (bind)(get, ((_coconut_lambda_1)))  #127 (line in Coconut source)
        if _coconut.isinstance(fx, Exit):  #128 (line in Coconut source)
            return pure(())  #128 (line in Coconut source)


        raise _coconut.NotImplementedError  #123 (line in Coconut source)
else:  #123 (line in Coconut source)
    @_coconut_tco  #123 (line in Coconut source)
    @_coconut_match_params('1 fx', {"fx": 'Teletype[T.Any]', "return": 'T.Any'})  #124 (line in Coconut source)
    def on_state(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #123 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #123 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #123 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #123 (line in Coconut source)
        if not _coconut_match_check_2:  #125 (line in Coconut source)
            if _coconut_match_args_len == 1:  #125 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0]  #125 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_2, GetLine):  #125 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_temp_2 if _coconut_type(_coconut_match_temp_2) is GetLine and _coconut.len(_coconut_match_temp_2) == 1 else _coconut_match_data_fields(_coconut_match_temp_2, GetLine, 'GetLine', 1)  #125 (line in Coconut source)
                    if _coconut_match_temp_3 is not None:  #125 (line in Coconut source)
                        _coconut_match_set_name_cont = _coconut_match_temp_3[0]  #125 (line in Coconut source)
                        if not _coconut_match_kwargs:  #125 (line in Coconut source)
                            _coconut_match_check_2 = True  #125 (line in Coconut source)
            if _coconut_match_check_2:  #125 (line in Coconut source)
                cont = _coconut_match_set_name_cont  #125 (line in Coconut source)

                @_coconut_tco  #126 (line in Coconut source)
                @_coconut_match_params('1 _coconut_match_arg_0')  #126 (line in Coconut source)
                def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #126 (line in Coconut source)
                    _coconut_match_check_0 = False  #126 (line in Coconut source)
                    if TYPE_CHECKING:  #126 (line in Coconut source)
                        _coconut_match_set_name_given = _coconut_sentinel  #126 (line in Coconut source)
                        _coconut_match_set_name_said = _coconut_sentinel  #126 (line in Coconut source)
                        given = _coconut_sentinel  #126 (line in Coconut source)
                        said = _coconut_sentinel  #126 (line in Coconut source)
                    _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #126 (line in Coconut source)

                    _coconut_match_args_len = _coconut.len(_coconut_match_args)  #126 (line in Coconut source)
                    if _coconut_match_args_len == 1:  #126 (line in Coconut source)
                        _coconut_match_temp_0 = _coconut_match_args[0]  #126 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list) or _coconut.isinstance(_coconut_match_temp_0, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_0) == 2):  #126 (line in Coconut source)
                            _coconut_match_set_name_given = _coconut_match_temp_0[0]  #126 (line in Coconut source)
                            _coconut_match_set_name_said = _coconut_match_temp_0[1]  #126 (line in Coconut source)
                            if not _coconut_match_kwargs:  #126 (line in Coconut source)
                                _coconut_match_check_0 = True  #126 (line in Coconut source)
                    if _coconut_match_check_0:  #126 (line in Coconut source)
                        given = _coconut_match_set_name_given  #126 (line in Coconut source)
                        said = _coconut_match_set_name_said  #126 (line in Coconut source)
                    if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_0, _coconut.str_like_types)):  #126 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'get `bind` ((def ((given, said)) => put((given[1:], said)) `bind` (_ => pure(cont(given[0])))))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #126 (line in Coconut source)
                    if _coconut_match_check_0 is False:  #126 (line in Coconut source)
                        raise _coconut_FunctionMatchError('get `bind` ((def ((given, said)) => put((given[1:], said)) `bind` (_ => pure(cont(given[0])))))', _coconut_match_args, _coconut_match_kwargs)  #126 (line in Coconut source)
                    return _coconut_tail_call_of((bind))(put((given[1:], said)), (lambda _: pure(cont(given[0]))))  #126 (line in Coconut source)

                return _coconut_tail_call_of((bind))(get, ((_coconut_lambda_0)))  #126 (line in Coconut source)

        if not _coconut_match_check_2:  #127 (line in Coconut source)
            if _coconut_match_args_len == 1:  #127 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0]  #127 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_4, PutLine):  #127 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_temp_4 if _coconut_type(_coconut_match_temp_4) is PutLine and _coconut.len(_coconut_match_temp_4) == 2 else _coconut_match_data_fields(_coconut_match_temp_4, PutLine, 'PutLine', 2)  #127 (line in Coconut source)
                    if _coconut_match_temp_5 is not None:  #127 (line in Coconut source)
                        _coconut_match_set_name_line = _coconut_match_temp_5[0]  #127 (line in Coconut source)
                        _coconut_match_set_name_rest = _coconut_match_temp_5[1]  #127 (line in Coconut source)
                        if not _coconut_match_kwargs:  #127 (line in Coconut source)
                            _coconut_match_check_2 = True  #127 (line in Coconut source)
            if _coconut_match_check_2:  #127 (line in Coconut source)
                line = _coconut_match_set_name_line  #127 (line in Coconut source)
                rest = _coconut_match_set_name_rest  #127 (line in Coconut source)

                @_coconut_tco  #128 (line in Coconut source)
                @_coconut_match_params('1 _coconut_match_arg_0')  #128 (line in Coconut source)
                def _coconut_lambda_1(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #128 (line in Coconut source)
                    _coconut_match_check_1 = False  #128 (line in Coconut source)
                    if TYPE_CHECKING:  #128 (line in Coconut source)
                        _coconut_match_set_name_given = _coconut_sentinel  #128 (line in Coconut source)
                        _coconut_match_set_name_said = _coconut_sentinel  #128 (line in Coconut source)
                        given = _coconut_sentinel  #128 (line in Coconut source)
                        said = _coconut_sentinel  #128 (line in Coconut source)
                    _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #128 (line in Coconut source)

                    _coconut_match_args_len = _coconut.len(_coconut_match_args)  #128 (line in Coconut source)
                    if _coconut_match_args_len == 1:  #128 (line in Coconut source)
                        _coconut_match_temp_1 = _coconut_match_args[0]  #128 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list) or _coconut.isinstance(_coconut_match_temp_1, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_1) == 2):  #128 (line in Coconut source)
                            _coconut_match_set_name_given = _coconut_match_temp_1[0]  #128 (line in Coconut source)
                            _coconut_match_set_name_said = _coconut_match_temp_1[1]  #128 (line in Coconut source)
                            if not _coconut_match_kwargs:  #128 (line in Coconut source)
                                _coconut_match_check_1 = True  #128 (line in Coconut source)
                    if _coconut_match_check_1:  #128 (line in Coconut source)
                        given = _coconut_match_set_name_given  #128 (line in Coconut source)
                        said = _coconut_match_set_name_said  #128 (line in Coconut source)
                    if _coconut_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_1, _coconut.str_like_types)):  #128 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(PutLine(line, rest)) = get `bind` ((def ((given, said)) => put((given, said + [line])) `bind` (_ => pure(rest))))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #128 (line in Coconut source)
                    if _coconut_match_check_1 is False:  #128 (line in Coconut source)
                        raise _coconut_FunctionMatchError('case(PutLine(line, rest)) = get `bind` ((def ((given, said)) => put((given, said + [line])) `bind` (_ => pure(rest))))', _coconut_match_args, _coconut_match_kwargs)  #128 (line in Coconut source)
                    return _coconut_tail_call_of((bind))(put((given, said + [line,])), (lambda _: pure(rest)))  #128 (line in Coconut source)

                return _coconut_tail_call_of((bind))(get, ((_coconut_lambda_1)))  #127 (line in Coconut source)

        if not _coconut_match_check_2:  #128 (line in Coconut source)
            if _coconut_match_args_len == 1:  #128 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[0]  #128 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_6, Exit):  #128 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_temp_6 if _coconut_type(_coconut_match_temp_6) is Exit and _coconut.len(_coconut_match_temp_6) == 0 else _coconut_match_data_fields(_coconut_match_temp_6, Exit, 'Exit', 0)  #128 (line in Coconut source)
                    if _coconut_match_temp_7 is not None:  #128 (line in Coconut source)
                        if not _coconut_match_kwargs:  #128 (line in Coconut source)
                            _coconut_match_check_2 = True  #128 (line in Coconut source)
            if _coconut_match_check_2:  #128 (line in Coconut source)

                return _coconut_tail_call_of(pure)(())  #128 (line in Coconut source)



        if _coconut_match_check_2 is False:  #123 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def on_state:', _coconut_match_args, _coconut_match_kwargs)  #123 (line in Coconut source)




def test_makeFree() -> None:  #131 (line in Coconut source)
    @do  #132 (line in Coconut source)
    async def greet() -> FreeMonad[T.Any]:  #133 (line in Coconut source)
        name = await getLine  #134 (line in Coconut source)
        await putLine(f"Hi, {name}!")  #135 (line in Coconut source)
        again = await getLine  #136 (line in Coconut source)
        return putLine(line=again)  #137 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(greet, None, lambda: {"FreeMonad": lambda: FreeMonad, "T": lambda: T})  #132 (line in Coconut source)


    program: T.Any = (bind)(foldFree(on_state, greet()), (lambda _: get))  #139 (line in Coconut source)
    assert evalState(program, (["Ann", "bye"], []))[1] == ["Hi, Ann!", "bye"]  #140 (line in Coconut source)
    assert "takes line" in str(raised(lambda: putLine()))  #141 (line in Coconut source)
    assert "takes line" in str(raised(lambda: putLine("a", "b")))  #142 (line in Coconut source)

    question = makeFree(Ask)  #144 (line in Coconut source)
    assert foldFree((lambda fx: Identity(fx.both(fx.question, 1))), question("?")) == Identity(("?", 1))  #145 (line in Coconut source)

    assert "more than one field" in str(raised(lambda: makeFreeCon(Twice)))  #147 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_makeFree)  #131 (line in Coconut source)


def test_makeFree_in_FreeT() -> None:  #150 (line in Coconut source)
    _, say, _ = makeFree(Teletype, FreeT.liftF)  #151 (line in Coconut source)
    twice: T.Any = (bind)(say("a"), (lambda _: say("b")))  #152 (line in Coconut source)
    assert FreeT.iter((lambda fx: [fx.line, *fx.next]), fmap(const([]), twice)) == ["a", "b"]  #153 (line in Coconut source)


# The other free monads and applicatives:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_makeFree_in_FreeT)  #150 (line in Coconut source)


class Fetch(_coconut.collections.namedtuple("Fetch", ('keys', 'cont'))):  #159 (line in Coconut source)
    __slots__ = ()  #159 (line in Coconut source)
    _coconut_is_data = True  #159 (line in Coconut source)
    __match_args__ = ('keys', 'cont')  #159 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #159 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #159 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #159 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #159 (line in Coconut source)
    def __eq__(self, other):  #159 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #159 (line in Coconut source)
    def __hash__(self):  #159 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #159 (line in Coconut source)
    if not TYPE_CHECKING:  #159 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #159 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #159 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #159 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #159 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #159 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (keys, cont,) = _coconut.data_field_getters(2)  #159 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #159 (line in Coconut source)

    def __fmap__(self, func: T.Any) -> Fetch:  #160 (line in Coconut source)
        return Fetch(self.keys, _coconut_base_compose(self.cont, (func, 0, False)))  #160 (line in Coconut source)


    def __ap__(self, other: Fetch) -> Fetch:  #162 (line in Coconut source)
        return Fetch(self.keys + other.keys, lambda found: self.cont(found)(other.cont(found)))  #163 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('keys', 'cont'))  #163 (line in Coconut source)

def _logged(keys: T.Any, others: T.Any, x: T.Any) -> T.Any:  #166 (line in Coconut source)
    return ([keys, *others], x)  #166 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_logged)  #166 (line in Coconut source)


def test_free_ap() -> None:  #169 (line in Coconut source)
    fetch: T.Any = lambda key: FreeAp.liftF(Fetch([key,], lambda found: found[key]))  #170 (line in Coconut source)
    db = {"a": "b", "b": "c", "c": "d"}  #171 (line in Coconut source)
    rounds: T.Any = lambda m: FreeAp.iter((lambda fx: _logged(fx.keys, *fx.cont(db))), fmap((lambda x: ([], x)), m))  #172 (line in Coconut source)
    assert rounds(liftA2((_coconut.operator.add), fetch("a"), fetch("b"))) == ([["a", "b"],], "bc")  #173 (line in Coconut source)
    assert rounds(sequenceA([fetch("a"), fetch("b"), pure("x"), fetch("c")])) == (  #174 (line in Coconut source)
        [["a", "b", "c"],], ["b", "c", "x", "d"])  #175 (line in Coconut source)

    @do  #178 (line in Coconut source)
    async def later() -> FreeAp.FreeAp[T.Any]:  #179 (line in Coconut source)
        key, other = await liftA2((lambda x, y: (x, y)), fetch("a"), fetch("a"))  #180 (line in Coconut source)
        return liftA2((_coconut.operator.add), fetch(key), fetch(other))  #181 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(later, None, lambda: {"FreeAp": lambda: FreeAp, "T": lambda: T})  #178 (line in Coconut source)


    assert rounds(later()) == ([["a", "a"], ["b", "b"]], "cc")  #183 (line in Coconut source)
    assert FreeAp.foldFree((lambda fx: Identity(fx.cont(db))), later()) == Identity("cc")  #184 (line in Coconut source)
    assert FreeAp.retract(FreeAp.wrap([FreeAp.liftF([1, 2]), FreeAp.liftF([3,])])) == [1, 2, 3]  #185 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_free_ap)  #169 (line in Coconut source)


def test_church() -> None:  #188 (line in Coconut source)
    program: T.Any = Church.F(lambda done, step: step(PutLine("hi", done(5))))  #189 (line in Coconut source)
    shown: T.Any = lambda fx: [fx.line, *fx.next]  #190 (line in Coconut source)
    assert Church.runF(program, (lambda x: [x,]), shown) == ["hi", 5]  #191 (line in Coconut source)
    both = (bind)(program, (lambda x: Church.liftF(PutLine("bye", x + 1))))  #192 (line in Coconut source)
    assert Church.iter(shown, fmap((lambda x: [x,]), both)) == ["hi", "bye", 6]  #193 (line in Coconut source)
    assert Church.runF(Church.toF(Church.fromF(both)), (lambda x: [x,]), shown) == ["hi", "bye", 6]  #194 (line in Coconut source)
    assert Church.foldF((lambda fx: Just(fx.next)), both) == Just(6)  #195 (line in Coconut source)
    assert Church.retract((bind)(Church.liftF([1, 2]), (lambda x: Church.liftF([x, x])))) == [1, 1, 2, 2]  #196 (line in Coconut source)
    assert Church.runF(Church.cutoff(1, both), (lambda x: [x,]), shown) == ["hi", nothing]  #197 (line in Coconut source)
    louder: T.Any = lambda fx: PutLine(fx.line + "!", fx.next)  #198 (line in Coconut source)
    assert Church.runF(Church.hoistF(louder, both), (lambda x: [x,]), shown) == ["hi!", "bye!", 6]  #199 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_church)  #188 (line in Coconut source)


def test_alternative() -> None:  #202 (line in Coconut source)
    given = {"v": 1, "name": "x"}  #203 (line in Coconut source)
    find: T.Any = lambda key: Just(given[key]) if key in given else nothing  #204 (line in Coconut source)
    verbose = (alt)((alt)(Alt.liftAlt("verbose"), Alt.liftAlt("v")), pure(0))  #205 (line in Coconut source)
    assert Alt.runAlt(find, verbose) == Just(1)  #206 (line in Coconut source)
    assert Alt.runAlt(find, (alt)(Alt.liftAlt("z"), pure(0))) == Just(0)  #207 (line in Coconut source)
    pair = (ap)(fmap((lambda x: lambda y: (x, y)), Alt.liftAlt("name")), verbose)  #208 (line in Coconut source)
    assert Alt.runAlt(find, pair) == Just(("x", 1))  #209 (line in Coconut source)
    assert Alt.runAlt(_coconut_base_compose(Alt.liftAlt, (const([1, 2]), 0, False)), pair) == [  #210 (line in Coconut source)
        (1, 1), (1, 2), (1, 1), (1, 2), (1, 0), (2, 1), (2, 2), (2, 1), (2, 2), (2, 0)]  #211 (line in Coconut source)
    assert Alt.runAlt(find, Alt.hoistAlt((lambda s: "name" if s == "a" else s), Alt.liftAlt("a"))) == Just("x")  #213 (line in Coconut source)
    assert (asTypeOf)(Alt.runAlt(find, (asTypeOf)(empty, verbose)), nothing) == nothing  #214 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_alternative)  #202 (line in Coconut source)


def test_applicative_transformer() -> None:  #217 (line in Coconut source)
    step: T.Any = (ap)(fmap((lambda x: lambda y: x + y), ApT.liftApT([1, 2])), ApT.liftApT([10,]))  #218 (line in Coconut source)
    assert ApT.runApT(ident, (((lambda _coconut_obj: _coconut_obj.runIdentity) if TYPE_CHECKING else _coconut.operator.attrgetter("runIdentity"))), step) == [11, 12]  #219 (line in Coconut source)
    around: T.Any = (ap)(fmap((lambda x: lambda y: x + y), ApT.liftApO(Just(1))), ApT.liftApT([10, 20]))  #220 (line in Coconut source)
    assert ApT.runApT(ident, (lambda m: m.x), around) == [11, 21]  #221 (line in Coconut source)
    assert ApT.runApT_((lambda xs: [len(xs),]), (lambda m: m.x), around) == [2,]  #222 (line in Coconut source)
    assert ApT.runApT(ident, (lambda m: m.x), ApT.hoistApT((lambda xs: xs[:1]), around)) == [11,]  #223 (line in Coconut source)
    joined = ApT.joinApT(around)  #224 (line in Coconut source)
    assert fmap((lambda m: runAp_((lambda xs: [xs,]), m)), joined) == Just([[10, 20],])  #225 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_applicative_transformer)  #217 (line in Coconut source)


def test_trans_free() -> None:  #228 (line in Coconut source)
    program: T.Any = (bind)(FreeT.liftF(PutLine("a", 1)), (lambda x: FreeT.liftF(PutLine("b", x + 1))))  #229 (line in Coconut source)
    assert FreeT.iter((lambda fx: [fx.line, *fx.next]), fmap((lambda x: [x,]), program)) == ["a", "b", 2]  #230 (line in Coconut source)
    assert FreeT.retract((bind)(FreeT.liftF([1, 2]), (lambda x: FreeT.liftF([x, x])))) == [1, 1, 2, 2]  #231 (line in Coconut source)
    assert (asTypeOf)(FreeT.iterM((lambda fx: fx.next), program), Just(0)) == Just(2)  #232 (line in Coconut source)
    again = FreeT.free(FreeT.runFree(program))  #233 (line in Coconut source)
    assert FreeT.iter((lambda fx: [fx.line, *fx.next]), fmap((lambda x: [x,]), again)) == ["a", "b", 2]  #234 (line in Coconut source)
    assert runIter(iterOnce(Left(5))) == Left(5)  #235 (line in Coconut source)
    assert (either_later)(runIter(iterOnce(Right(iterOnce(Left(5)))))) == Left(5)  #236 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_trans_free)  #228 (line in Coconut source)


if TYPE_CHECKING:  #239 (line in Coconut source)
    @_coconut_tco  #239 (line in Coconut source)
    def either_later(step: T.Any) -> T.Any:  #239 (line in Coconut source)

        _coconut_case_fields_0 = _coconut_match_fields(None, Right, 'Right', 1)  # type: _coconut_matched_fields  #241 (line in Coconut source)
        if _coconut.isinstance(step, Right):  #241 (line in Coconut source)
            m = _coconut.fields_of(Right)(step)[0]  #241 (line in Coconut source)
            return runIter(m)  #241 (line in Coconut source)
        return step  #242 (line in Coconut source)


else:  #239 (line in Coconut source)
    @_coconut_tco  #239 (line in Coconut source)
    @_coconut_match_params('0 step', {"step": 'T.Any', "return": 'T.Any'})  #240 (line in Coconut source)
    def either_later(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #239 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #239 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #239 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #239 (line in Coconut source)
        if not _coconut_match_check_3:  #241 (line in Coconut source)
            if _coconut_match_args_len == 1:  #241 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[0]  #241 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_8, Right):  #241 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_fields(_coconut_match_temp_8, Right, 'Right', 1)  # type: _coconut_matched_fields  #241 (line in Coconut source)
                    if _coconut_match_temp_9 is not None:  #241 (line in Coconut source)
                        _coconut_match_set_name_m = _coconut_match_temp_9[0]  #241 (line in Coconut source)
                        if not _coconut_match_kwargs:  #241 (line in Coconut source)
                            _coconut_match_check_3 = True  #241 (line in Coconut source)
            if _coconut_match_check_3:  #241 (line in Coconut source)
                m = _coconut_match_set_name_m  #241 (line in Coconut source)

                return _coconut_tail_call_of(runIter)(m)  #241 (line in Coconut source)

        if not _coconut_match_check_3:  #242 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("step" in _coconut_match_kwargs)):  #242 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("step")  #242 (line in Coconut source)
                _coconut_match_set_name_step = _coconut_match_temp_10  #242 (line in Coconut source)
                if not _coconut_match_kwargs:  #242 (line in Coconut source)
                    _coconut_match_check_3 = True  #242 (line in Coconut source)
            if _coconut_match_check_3:  #242 (line in Coconut source)
                step = _coconut_match_set_name_step  #242 (line in Coconut source)

                return step  #242 (line in Coconut source)



        if _coconut_match_check_3 is False:  #239 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def either_later:', _coconut_match_args, _coconut_match_kwargs)  #239 (line in Coconut source)




def test_wrapT() -> None:  #245 (line in Coconut source)
    @do  #246 (line in Coconut source)
    async def program() -> StateT[int, FreeMonad, int]:  #247 (line in Coconut source)
        n = await get  #248 (line in Coconut source)
        await put(n + 1)  #249 (line in Coconut source)
        return wrapT(PutLine("next", get))  #250 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(program, None, lambda: {"StateT": lambda: StateT, "int": lambda: int, "FreeMonad": lambda: FreeMonad})  #246 (line in Coconut source)


    assert (foldFree)(lambda fx: Just(fx.next), evalStateT(program(), 1)) == Just(2)  #252 (line in Coconut source)


# Comonads:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_wrapT)  #245 (line in Coconut source)


nats: T.Any = coiter((lambda n: Just(n + 1) if n < 3 else nothing), 0)  #258 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #258 (line in Coconut source)


def test_cofree() -> None:  #261 (line in Coconut source)
    assert unwrap(nats).x.head == 1  #262 (line in Coconut source)
    assert unwrap(NonEmpty(1, [2, 3])) == Just(NonEmpty(2, [3,]))  #263 (line in Coconut source)
    assert unwrap(NonEmpty(1, [])) == nothing  #264 (line in Coconut source)
    assert unwrap(Node(1, [Node(2, []),])) == [Node(2, []),]  #265 (line in Coconut source)
    assert unwrap(EnvT("e", NonEmpty(1, [2,]))) == Just(EnvT("e", NonEmpty(2, [])))  #266 (line in Coconut source)
    assert lower(nats) == Just(1)  #267 (line in Coconut source)

    tree: T.Any = Cofree("a", [Cofree("b", []), Cofree("c", [Cofree("d", []),])])  #269 (line in Coconut source)
    assert view(telescoped([ix(1), ix(0)]), tree) == "d"  #270 (line in Coconut source)
    assert view(telescoped([]), tree) == "a"  #271 (line in Coconut source)
    assert (list)(toList(over(telescoped([ix(1),]), str.upper, tree))) == ["a", "b", "C", "d"]  #272 (line in Coconut source)
    assert (list)(toList(over(telescoped_([ix(1),]), _coconut_partial(fmap, str.upper), tree))) == ["a", "b", "C", "D"]  #273 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_cofree)  #261 (line in Coconut source)


def test_cofreeT() -> None:  #276 (line in Coconut source)
    w: T.Any = cofree(CofreeF(1, [cofree(CofreeF(2, [])),]))  #277 (line in Coconut source)
    assert extract(w) == 1  #278 (line in Coconut source)
    assert headF(runCofree(w)) == 1  #279 (line in Coconut source)
    assert [extract(v) for v in tailF(runCofree(w))] == [2,]  #280 (line in Coconut source)
    assert [extract(v) for v in unwrap(w)] == [2,]  #281 (line in Coconut source)
    assert (list)(toList(fmap(_coconut_partial((_coconut.operator.mul), 10), w))) == [10, 20]  #282 (line in Coconut source)
    assert (list)((toList)(extend((lambda v: sum(toList(v))), w))) == [3, 2]  #283 (line in Coconut source)
    assert (fmap)(_coconut_base_compose(toList, (list, 0, False)), traverse((lambda x: Just(x + 1)), w)) == Just([2, 3])  #284 (line in Coconut source)
    assert lower(w) == Identity(1)  #285 (line in Coconut source)
    assert (list)(toList(transCofreeT((lambda ws: ws * 2), w))) == [1, 2, 2]  #286 (line in Coconut source)
    assert (list)(toList(cohoist(ident, w))) == [1, 2]  #287 (line in Coconut source)
    branching: T.Any = (bind)(w, (lambda x: cofree(CofreeF(x, [cofree(CofreeF(-x, [])),]))))  #288 (line in Coconut source)
    assert (list)(toList(branching)) == [1, -1, 2, -2]  #289 (line in Coconut source)
    counting: T.Any = coiterT((lambda v: [fmap(_coconut_complex_partial((_coconut_minus), {1: 1}, 2, ()), v),] if extract(v) > 0 else []), Env("e", 2))  #290 (line in Coconut source)
    assert isinstance(counting, CofreeT)  #291 (line in Coconut source)
    assert ask(counting) == "e"  #292 (line in Coconut source)
    assert extract(unwrap(unwrap(counting)[0])[0]) == 0  #293 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_cofreeT)  #276 (line in Coconut source)


def test_coiterT() -> None:  #296 (line in Coconut source)
    doubling: T.Any = unfoldT((lambda v: extract(v) * 2), Identity(1))  #297 (line in Coconut source)
    assert extract(doubling) == 1  #298 (line in Coconut source)
    x, rest = runCoiter(doubling)  #299 (line in Coconut source)
    assert (x, extract(rest), extract(unwrap(rest).runIdentity)) == (1, 2, 4)  #300 (line in Coconut source)
    assert extract(unwrap(fmap(str, doubling)).runIdentity) == "2"  #301 (line in Coconut source)
    assert lower(doubling) == Identity(1)  #302 (line in Coconut source)
    assert extract(unwrap(extend((lambda v: extract(v) + 1), doubling)).runIdentity) == 3  #303 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_coiterT)  #296 (line in Coconut source)


def test_comonad_classes() -> None:  #306 (line in Coconut source)
    inner = EnvT("env", Store(_coconut_partial((_coconut.operator.mul), 2), 5))  #307 (line in Coconut source)
    assert ask(inner) == "env"  #308 (line in Coconut source)
    assert asks(len, inner) == 3  #309 (line in Coconut source)
    assert pos(inner) == 5  #310 (line in Coconut source)
    assert peek(3, inner) == 6  #311 (line in Coconut source)
    assert peeks(_coconut_partial((_coconut.operator.add), 1), inner) == 12  #312 (line in Coconut source)
    assert experiment((lambda s: [s, s + 1]), inner) == [10, 12]  #313 (line in Coconut source)
    assert lowerPos(inner) == 5  #314 (line in Coconut source)
    assert lowerPeek(1, inner) == 2  #315 (line in Coconut source)
    assert pos(lowerEnvT(inner)) == 5  #316 (line in Coconut source)
    assert ask(StoreT(Env("e", _coconut_partial((_coconut.operator.mul), 2)), 1)) == "e"  #317 (line in Coconut source)
    traced: T.Any = EnvT("env", Traced(lambda m: len((asTypeOf)(m, ""))))  #318 (line in Coconut source)
    assert trace("abc", traced) == 3  #319 (line in Coconut source)
    assert traces((lambda n: "x" * (n + 1)), traced) == 1  #320 (line in Coconut source)
    assert "Comonad" in str(raised(lambda: ask(5)))  #321 (line in Coconut source)
    assert extract(IdentityT(Env("e", 1))) == 1  #322 (line in Coconut source)
    assert ask(IdentityT(Env("e", 1))) == "e"  #323 (line in Coconut source)
    assert extend(ask, IdentityT(Env("e", 1))) == IdentityT(Env("e", "e"))  #324 (line in Coconut source)
    assert decompose(compose([Just(1),])) == [Just(1),]  #325 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_comonad_classes)  #306 (line in Coconut source)


def test_fixes() -> None:  #328 (line in Coconut source)
# a spreadsheet, where each cell is computed from others:
    factorial: T.Any = Store((lambda n: lambda w: n * peeks(_coconut_complex_partial((_coconut_minus), {1: 1}, 2, ()), w) if n > 0 else 1), 5)  #330 (line in Coconut source)
    assert extract(kfix(factorial)) == 120  #331 (line in Coconut source)
    assert peek(3, kfix(factorial)) == 6  #332 (line in Coconut source)
    evens: T.Any = lambda w: 0 if pos(w) == 0 else peeks(_coconut_complex_partial((_coconut_minus), {1: 1}, 2, ()), w) + 2  #333 (line in Coconut source)
    assert peek(4, cfix(evens, Store(ident, 0))) == 8  #334 (line in Coconut source)
    assert show(CofreeF(1, [2,])) == "1 :< [2]"  #335 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_fixes)  #328 (line in Coconut source)
