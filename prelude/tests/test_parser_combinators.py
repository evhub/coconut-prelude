#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x460fd3de

# Compiled with Coconut version 3.4.0-post_dev35
# This file was compiled from ../../prelude-source/tests/test_parser_combinators.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Tests for Control.Monad.Combinators, its Expr and NonEmpty modules, and
Control.Monad.Permutations, many of them from the parser-combinators
package's own test suite.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
import os as _coconut_os
_coconut_header_info = ('3.4.0-post_dev35', '39', True)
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
if _coconut_pop_path:
    _coconut_sys.path.pop(0)
    _coconut_loaded_header = _coconut_sys.modules.get('__coconut__')
    if _coconut_loaded_header is not None:
        _coconut_headers = _coconut_sys.__dict__.setdefault("_coconut_headers", {})
        _coconut_headers.setdefault(getattr(_coconut_loaded_header, "_coconut_header_info", None), _coconut_loaded_header)
        _coconut_headers.setdefault(_coconut_os.path.dirname(getattr(_coconut_loaded_header, "__file__", None) or ""), _coconut_loaded_header)
if _coconut_other_header is not None:
    _coconut_sys.modules['__coconut__'] = _coconut_other_header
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



if TYPE_CHECKING:  #7 (line in Coconut source)
    import typing as T  #7 (line in Coconut source)
else:  #7 (line in Coconut source)
    try:  #7 (line in Coconut source)
        T = _coconut.typing  #7 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #7 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #7 (line in Coconut source)
from random import Random  #8 (line in Coconut source)

from prelude import IO  #10 (line in Coconut source)
from prelude import Just  #10 (line in Coconut source)
from prelude import nothing  #10 (line in Coconut source)
from prelude import Right  #10 (line in Coconut source)
from prelude import fmap  #10 (line in Coconut source)
from prelude import pure  #10 (line in Coconut source)
from prelude import liftA2  #10 (line in Coconut source)
from prelude import _coconut_op_U3c_U3e  #10 (line in Coconut source)
from prelude import _coconut_op_U3c_U7c_U3e  #10 (line in Coconut source)
from prelude import _coconut_op_U3c_U24  #10 (line in Coconut source)
from prelude import _coconut_op_U3c_U2a  #10 (line in Coconut source)
from prelude.Control.Applicative import liftA3  #17 (line in Coconut source)
import prelude.Control.Monad.Combinators as C  #18 (line in Coconut source)
import prelude.Control.Monad.Combinators.NonEmpty as CN  #19 (line in Coconut source)
from prelude.Control.Monad.Combinators.Expr import *  # NOQA (every name)  #20 (line in Coconut source)
from prelude.Control.Monad.Permutations import runPermutation  #21 (line in Coconut source)
from prelude.Control.Monad.Permutations import intercalateEffect  #21 (line in Coconut source)
from prelude.Control.Monad.Permutations import toPermutation  #21 (line in Coconut source)
from prelude.Control.Monad.Permutations import toPermutationWithDefault  #21 (line in Coconut source)
from prelude.Control.Concurrent.STM import STM  #24 (line in Coconut source)
from prelude.Control.Concurrent.STM import TVar  #24 (line in Coconut source)
from prelude.Control.Concurrent.STM import atomically  #24 (line in Coconut source)
from prelude.Control.Concurrent.STM import newTVarIO  #24 (line in Coconut source)
from prelude.Control.Concurrent.STM import readTVar  #24 (line in Coconut source)
from prelude.Control.Concurrent.STM import writeTVar  #24 (line in Coconut source)
from prelude.Control.Concurrent.STM import check  #24 (line in Coconut source)
from prelude.Data.List.NonEmpty import NonEmpty  #25 (line in Coconut source)
from prelude.base.do_notation import do  #26 (line in Coconut source)
from prelude.base.io import unIO  #27 (line in Coconut source)
from prelude.Text.Megaparsec import parse  #28 (line in Coconut source)
from prelude.Text.Megaparsec import eof  #28 (line in Coconut source)
from prelude.Text.Megaparsec import lazy  #28 (line in Coconut source)
from prelude.Text.Megaparsec import takeRest  #28 (line in Coconut source)
from prelude.Text.Megaparsec.Char import char  #29 (line in Coconut source)
from prelude.Text.Megaparsec.Char import digitChar  #29 (line in Coconut source)
from prelude.Text.Megaparsec.Char import letterChar  #29 (line in Coconut source)
from prelude.Text.Megaparsec.Error.Builder import err  #30 (line in Coconut source)
from prelude.Text.Megaparsec.Error.Builder import utok  #30 (line in Coconut source)
from prelude.Text.Megaparsec.Error.Builder import ueof  #30 (line in Coconut source)
from prelude.Text.Megaparsec.Error.Builder import etok  #30 (line in Coconut source)
from prelude.Text.Megaparsec.Error.Builder import elabel  #30 (line in Coconut source)
from prelude.Text.Megaparsec.Error.Builder import eeof  #30 (line in Coconut source)


def prs(p: T.Any, s: str) -> T.Any:  #33 (line in Coconut source)
    _coconut_where_result_0 = parse((_coconut_op_U3c_U2a)(p, eof), "", s)  #35 (line in Coconut source)


    return _coconut_where_result_0.x if (isinstance)(_coconut_where_result_0, Right) else _coconut_where_result_0.x.bundleErrors.head  #34 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(prs)  #33 (line in Coconut source)


class _coconut_union_Node(_coconut.union_base):  #38 (line in Coconut source)
    __slots__ = ()  #38 (line in Coconut source)
    if TYPE_CHECKING:  #38 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[Val], _coconut.typing.Type[Neg], _coconut.typing.Type[Fac], _coconut.typing.Type[Bin], _coconut.typing.Type[If]], ...]]'  #38 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Node]]'  #38 (line in Coconut source)
    else:  #38 (line in Coconut source)
        _coconut_union_variants = ('Val', 'Neg', 'Fac', 'Bin', 'If')  #38 (line in Coconut source)
_coconut.class_named(_coconut_py_str('Node'))(_coconut_union_Node)  #38 (line in Coconut source)
class Val(_coconut_union_Node, _coconut.typing.NamedTuple("Val", [("x", 'int')]), _coconut.union_variant):  #39 (line in Coconut source)
    __slots__ = ()  #39 (line in Coconut source)
    _coconut_is_data = True  #39 (line in Coconut source)
    __match_args__ = ('x',)  #39 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #39 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #39 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #39 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #39 (line in Coconut source)
    def __eq__(self, other):  #39 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #39 (line in Coconut source)
    def __hash__(self):  #39 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #39 (line in Coconut source)
    if not TYPE_CHECKING:  #39 (line in Coconut source)
        x: int  #39 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #39 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #39 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #39 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #39 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #39 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (x,) = _coconut.data_field_getters(1)  #39 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #39 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('x',))  #39 (line in Coconut source)
class Neg(_coconut_union_Node, _coconut.typing.NamedTuple("Neg", [("a", 'Node')]), _coconut.union_variant):  #40 (line in Coconut source)
    __slots__ = ()  #40 (line in Coconut source)
    _coconut_is_data = True  #40 (line in Coconut source)
    __match_args__ = ('a',)  #40 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #40 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #40 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #40 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #40 (line in Coconut source)
    def __eq__(self, other):  #40 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #40 (line in Coconut source)
    def __hash__(self):  #40 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #40 (line in Coconut source)
    if not TYPE_CHECKING:  #40 (line in Coconut source)
        a: Node  #40 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #40 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #40 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #40 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #40 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #40 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (a,) = _coconut.data_field_getters(1)  #40 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #40 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('a',))  #40 (line in Coconut source)
class Fac(_coconut_union_Node, _coconut.typing.NamedTuple("Fac", [("a", 'Node')]), _coconut.union_variant):  #41 (line in Coconut source)
    __slots__ = ()  #41 (line in Coconut source)
    _coconut_is_data = True  #41 (line in Coconut source)
    __match_args__ = ('a',)  #41 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #41 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #41 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #41 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #41 (line in Coconut source)
    def __eq__(self, other):  #41 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #41 (line in Coconut source)
    def __hash__(self):  #41 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #41 (line in Coconut source)
    if not TYPE_CHECKING:  #41 (line in Coconut source)
        a: Node  #41 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #41 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #41 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #41 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #41 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #41 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (a,) = _coconut.data_field_getters(1)  #41 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #41 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('a',))  #41 (line in Coconut source)
class Bin(_coconut_union_Node, _coconut.typing.NamedTuple("Bin", [("op", 'str'), ("a", 'Node'), ("b", 'Node')]), _coconut.union_variant):  #42 (line in Coconut source)
    __slots__ = ()  #42 (line in Coconut source)
    _coconut_is_data = True  #42 (line in Coconut source)
    __match_args__ = ('op', 'a', 'b')  #42 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #42 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #42 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #42 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #42 (line in Coconut source)
    def __eq__(self, other):  #42 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #42 (line in Coconut source)
    def __hash__(self):  #42 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #42 (line in Coconut source)
    if not TYPE_CHECKING:  #42 (line in Coconut source)
        op: str  #42 (line in Coconut source)
        a: Node  #42 (line in Coconut source)
        b: Node  #42 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #42 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #42 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #42 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #42 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #42 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (op, a, b,) = _coconut.data_field_getters(3)  #42 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #42 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('op', 'a', 'b'))  #42 (line in Coconut source)
class If(_coconut_union_Node, _coconut.typing.NamedTuple("If", [("c", 'Node'), ("a", 'Node'), ("b", 'Node')]), _coconut.union_variant):  #43 (line in Coconut source)
    __slots__ = ()  #43 (line in Coconut source)
    _coconut_is_data = True  #43 (line in Coconut source)
    __match_args__ = ('c', 'a', 'b')  #43 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #43 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #43 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #43 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #43 (line in Coconut source)
    def __eq__(self, other):  #43 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #43 (line in Coconut source)
    def __hash__(self):  #43 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #43 (line in Coconut source)
    if not TYPE_CHECKING:  #43 (line in Coconut source)
        c: Node  #43 (line in Coconut source)
        a: Node  #43 (line in Coconut source)
        b: Node  #43 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #43 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #43 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #43 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #43 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #43 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (c, a, b,) = _coconut.data_field_getters(3)  #43 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #43 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('c', 'a', 'b'))  #43 (line in Coconut source)


if TYPE_CHECKING:  #38 (line in Coconut source)
    Node = Val | Neg | Fac | Bin | If  #38 (line in Coconut source)
else:  #38 (line in Coconut source)
    _coconut_union_Node.__union_variants__ = (Val, Neg, Fac, Bin, If)  #38 (line in Coconut source)
    _coconut_union_Node.__union__ = _coconut_union_Node  #38 (line in Coconut source)
    Node = _coconut_union_Node  #38 (line in Coconut source)

levels = {"%": 0, "^": 1, "*": 2, "/": 2, "+": 3, "-": 3}  #46 (line in Coconut source)


if TYPE_CHECKING:  #49 (line in Coconut source)
    def level(node: Node) -> int:  #49 (line in Coconut source)
        """How loosely a node binds."""  #49 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #49 (line in Coconut source)
else:  #49 (line in Coconut source)
    @_coconut_match_params('1 node', {"node": 'Node', "return": 'int'})  #49 (line in Coconut source)
    def level(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #49 (line in Coconut source)
        """How loosely a node binds."""  #49 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #49 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #49 (line in Coconut source)

        if TYPE_CHECKING:  #49 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #49 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #49 (line in Coconut source)
        if not _coconut_match_check_0:  #52 (line in Coconut source)
            if TYPE_CHECKING:  #52 (line in Coconut source)
                _coconut_match_set_name_op = _coconut_sentinel  #52 (line in Coconut source)
                op = _coconut_sentinel  #52 (line in Coconut source)
            if _coconut_match_args_len == 1:  #52 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #52 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, Bin):  #52 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_temp_0 if _coconut_type(_coconut_match_temp_0) is Bin and _coconut.len(_coconut_match_temp_0) == 3 else _coconut_match_data_fields(_coconut_match_temp_0, Bin, 'Bin', 3)  #52 (line in Coconut source)
                    if _coconut_match_temp_1 is not None:  #52 (line in Coconut source)
                        _coconut_match_set_name_op = _coconut_match_temp_1[0]  #52 (line in Coconut source)
                        if not _coconut_match_kwargs:  #52 (line in Coconut source)
                            _coconut_match_check_0 = True  #52 (line in Coconut source)
            if _coconut_match_check_0:  #52 (line in Coconut source)
                op = _coconut_match_set_name_op  #52 (line in Coconut source)

                return levels[op]  #52 (line in Coconut source)

        if not _coconut_match_check_0:  #53 (line in Coconut source)
            if TYPE_CHECKING:  #53 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #53 (line in Coconut source)
            if _coconut_match_args_len == 1:  #53 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0]  #53 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_2, If):  #53 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_temp_2 if _coconut_type(_coconut_match_temp_2) is If and _coconut.len(_coconut_match_temp_2) == 3 else _coconut_match_data_fields(_coconut_match_temp_2, If, 'If', 3)  #53 (line in Coconut source)
                    if _coconut_match_temp_3 is not None:  #53 (line in Coconut source)
                        if not _coconut_match_kwargs:  #53 (line in Coconut source)
                            _coconut_match_check_0 = True  #53 (line in Coconut source)
            if _coconut_match_check_0:  #53 (line in Coconut source)

                return 4  #53 (line in Coconut source)

        if not _coconut_match_check_0:  #54 (line in Coconut source)
            if TYPE_CHECKING:  #54 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #54 (line in Coconut source)
            if _coconut_match_args_len == 1:  #54 (line in Coconut source)
                if not _coconut_match_kwargs:  #54 (line in Coconut source)
                    _coconut_match_check_0 = True  #54 (line in Coconut source)
            if _coconut_match_check_0:  #54 (line in Coconut source)

                return 0  #54 (line in Coconut source)



        if _coconut_match_check_0 is False:  #49 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def level:', _coconut_match_args, _coconut_match_kwargs)  #49 (line in Coconut source)




def parens(s: str) -> str:  #57 (line in Coconut source)
    return f"({s})"  #57 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parens)  #57 (line in Coconut source)


if TYPE_CHECKING:  #60 (line in Coconut source)
    @_coconut_tco  #60 (line in Coconut source)
    def show_node(node: Node) -> str:  #60 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #60 (line in Coconut source)
    def _coconut_case_def_exhaustiveness_check_0_0(node: Node) -> None:  #60 (line in Coconut source)
        if _coconut.isinstance(node, Val) or _coconut.isinstance(node, Neg) or _coconut.isinstance(node, Fac) or _coconut.isinstance(node, Bin) or _coconut.isinstance(node, If):  #60 (line in Coconut source)
            pass  #60 (line in Coconut source)
        else:  #60 (line in Coconut source)
            _coconut.match_must_be_total(node)  #60 (line in Coconut source)

else:  #60 (line in Coconut source)
    @_coconut_tco  #60 (line in Coconut source)
    @_coconut_match_params('1 node', {"node": 'Node', "return": 'str'})  #61 (line in Coconut source)
    def show_node(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #60 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #60 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #60 (line in Coconut source)

        if TYPE_CHECKING:  #60 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #60 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #60 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #60 (line in Coconut source)
        if not _coconut_match_check_1:  #62 (line in Coconut source)
            if TYPE_CHECKING:  #62 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #62 (line in Coconut source)
                x = _coconut_sentinel  #62 (line in Coconut source)
            if _coconut_match_args_len == 1:  #62 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0]  #62 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_4, Val):  #62 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_temp_4 if _coconut_type(_coconut_match_temp_4) is Val and _coconut.len(_coconut_match_temp_4) == 1 else _coconut_match_data_fields(_coconut_match_temp_4, Val, 'Val', 1)  #62 (line in Coconut source)
                    if _coconut_match_temp_5 is not None:  #62 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_5[0]  #62 (line in Coconut source)
                        if not _coconut_match_kwargs:  #62 (line in Coconut source)
                            _coconut_match_check_1 = True  #62 (line in Coconut source)
            if _coconut_match_check_1:  #62 (line in Coconut source)
                x = _coconut_match_set_name_x  #62 (line in Coconut source)

                return _coconut_tail_call_of(str)(x)  #62 (line in Coconut source)

        if not _coconut_match_check_1:  #63 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #63 (line in Coconut source)
            if TYPE_CHECKING:  #63 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #63 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_sentinel  #63 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #63 (line in Coconut source)
                n = _coconut_sentinel  #63 (line in Coconut source)
                x = _coconut_sentinel  #63 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("n" in _coconut_match_kwargs)):  #63 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("n")  #63 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_6, Neg):  #63 (line in Coconut source)
                    _coconut_match_set_name_n = _coconut_match_temp_6  #63 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_temp_6 if _coconut_type(_coconut_match_temp_6) is Neg and _coconut.len(_coconut_match_temp_6) == 1 else _coconut_match_data_fields(_coconut_match_temp_6, Neg, 'Neg', 1)  #63 (line in Coconut source)
                    if _coconut_match_temp_7 is not None:  #63 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_7[0]  #63 (line in Coconut source)
                        if not _coconut_match_kwargs:  #63 (line in Coconut source)
                            _coconut_match_check_1 = True  #63 (line in Coconut source)
            if _coconut_match_check_1:  #63 (line in Coconut source)
                n = _coconut_match_set_name_n  #63 (line in Coconut source)
                x = _coconut_match_set_name_x  #63 (line in Coconut source)

                return "-" + show_gt(n, x)  #63 (line in Coconut source)

        if not _coconut_match_check_1:  #64 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #64 (line in Coconut source)
            if TYPE_CHECKING:  #64 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #64 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_sentinel  #64 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #64 (line in Coconut source)
                n = _coconut_sentinel  #64 (line in Coconut source)
                x = _coconut_sentinel  #64 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("n" in _coconut_match_kwargs)):  #64 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("n")  #64 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_8, Fac):  #64 (line in Coconut source)
                    _coconut_match_set_name_n = _coconut_match_temp_8  #64 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_temp_8 if _coconut_type(_coconut_match_temp_8) is Fac and _coconut.len(_coconut_match_temp_8) == 1 else _coconut_match_data_fields(_coconut_match_temp_8, Fac, 'Fac', 1)  #64 (line in Coconut source)
                    if _coconut_match_temp_9 is not None:  #64 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_9[0]  #64 (line in Coconut source)
                        if not _coconut_match_kwargs:  #64 (line in Coconut source)
                            _coconut_match_check_1 = True  #64 (line in Coconut source)
            if _coconut_match_check_1:  #64 (line in Coconut source)
                n = _coconut_match_set_name_n  #64 (line in Coconut source)
                x = _coconut_match_set_name_x  #64 (line in Coconut source)

                return show_gt(n, x) + "!"  #64 (line in Coconut source)

        if not _coconut_match_check_1:  #65 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #65 (line in Coconut source)
            if TYPE_CHECKING:  #65 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #65 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_sentinel  #65 (line in Coconut source)
                _coconut_match_set_name_op = _coconut_sentinel  #65 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #65 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_sentinel  #65 (line in Coconut source)
                n = _coconut_sentinel  #65 (line in Coconut source)
                op = _coconut_sentinel  #65 (line in Coconut source)
                x = _coconut_sentinel  #65 (line in Coconut source)
                y = _coconut_sentinel  #65 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("n" in _coconut_match_kwargs)):  #65 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("n")  #65 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_10, Bin):  #65 (line in Coconut source)
                    _coconut_match_set_name_n = _coconut_match_temp_10  #65 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut_match_temp_10 if _coconut_type(_coconut_match_temp_10) is Bin and _coconut.len(_coconut_match_temp_10) == 3 else _coconut_match_data_fields(_coconut_match_temp_10, Bin, 'Bin', 3)  #65 (line in Coconut source)
                    if _coconut_match_temp_11 is not None:  #65 (line in Coconut source)
                        _coconut_match_set_name_op = _coconut_match_temp_11[0]  #65 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_11[1]  #65 (line in Coconut source)
                        _coconut_match_set_name_y = _coconut_match_temp_11[2]  #65 (line in Coconut source)
                        if not _coconut_match_kwargs:  #65 (line in Coconut source)
                            _coconut_match_check_1 = True  #65 (line in Coconut source)
            if _coconut_match_check_1:  #65 (line in Coconut source)
                n = _coconut_match_set_name_n  #65 (line in Coconut source)
                op = _coconut_match_set_name_op  #65 (line in Coconut source)
                x = _coconut_match_set_name_x  #65 (line in Coconut source)
                y = _coconut_match_set_name_y  #65 (line in Coconut source)

                return (show_ge(n, x) + op + show_ge(n, y) if op == "%"  #66 (line in Coconut source)
                    else show_ge(n, x) + op + show_gt(n, y) if op == "^"  #67 (line in Coconut source)
                    else show_gt(n, x) + op + show_ge(n, y))  #68 (line in Coconut source)

        if not _coconut_match_check_1:  #70 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #70 (line in Coconut source)
            if TYPE_CHECKING:  #70 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #70 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_sentinel  #70 (line in Coconut source)
                _coconut_match_set_name_c = _coconut_sentinel  #70 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #70 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_sentinel  #70 (line in Coconut source)
                n = _coconut_sentinel  #70 (line in Coconut source)
                c = _coconut_sentinel  #70 (line in Coconut source)
                x = _coconut_sentinel  #70 (line in Coconut source)
                y = _coconut_sentinel  #70 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("n" in _coconut_match_kwargs)):  #70 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("n")  #70 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_12, If):  #70 (line in Coconut source)
                    _coconut_match_set_name_n = _coconut_match_temp_12  #70 (line in Coconut source)
                    _coconut_match_temp_13 = _coconut_match_temp_12 if _coconut_type(_coconut_match_temp_12) is If and _coconut.len(_coconut_match_temp_12) == 3 else _coconut_match_data_fields(_coconut_match_temp_12, If, 'If', 3)  #70 (line in Coconut source)
                    if _coconut_match_temp_13 is not None:  #70 (line in Coconut source)
                        _coconut_match_set_name_c = _coconut_match_temp_13[0]  #70 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_13[1]  #70 (line in Coconut source)
                        _coconut_match_set_name_y = _coconut_match_temp_13[2]  #70 (line in Coconut source)
                        if not _coconut_match_kwargs:  #70 (line in Coconut source)
                            _coconut_match_check_1 = True  #70 (line in Coconut source)
            if _coconut_match_check_1:  #70 (line in Coconut source)
                n = _coconut_match_set_name_n  #70 (line in Coconut source)
                c = _coconut_match_set_name_c  #70 (line in Coconut source)
                x = _coconut_match_set_name_x  #70 (line in Coconut source)
                y = _coconut_match_set_name_y  #70 (line in Coconut source)

                return f"{show_ge(n, c)}?{show_gt(n, x)}:{show_gt(n, y)}"  #70 (line in Coconut source)



        if _coconut_match_check_1 is False:  #60 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def show_node:', _coconut_match_args, _coconut_match_kwargs)  #60 (line in Coconut source)




@_coconut_tco  #73 (line in Coconut source)
def show_gt(parent: Node, node: Node) -> str:  #73 (line in Coconut source)
    if level(node) > level(parent):  #73 (line in Coconut source)
        return _coconut_tail_call_of(show_cmp)(node)  #73 (line in Coconut source)
    return _coconut_tail_call_of(show_node)(node)  #73 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(show_gt)  #73 (line in Coconut source)


@_coconut_tco  #76 (line in Coconut source)
def show_ge(parent: Node, node: Node) -> str:  #76 (line in Coconut source)
    if level(node) >= level(parent):  #76 (line in Coconut source)
        return _coconut_tail_call_of(show_cmp)(node)  #76 (line in Coconut source)
    return _coconut_tail_call_of(show_node)(node)  #76 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(show_ge)  #76 (line in Coconut source)


@_coconut_tco  #79 (line in Coconut source)
def show_cmp(node: Node) -> str:  #79 (line in Coconut source)
    if level(node) == 0:  #79 (line in Coconut source)
        return _coconut_tail_call_of(show_node)(node)  #79 (line in Coconut source)
    return _coconut_tail_call_of(parens)(show_node(node))  #79 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(show_cmp)  #79 (line in Coconut source)


@_coconut_tco  #82 (line in Coconut source)
def random_node(gen: Random, size: int) -> Node:  #82 (line in Coconut source)
    if gen.random() < 0.1:  #83 (line in Coconut source)
        return Bin("%", random_term(gen, size // 2), random_term(gen, size // 2))  #83 (line in Coconut source)
    return _coconut_tail_call_of(random_term)(  #83 (line in Coconut source)
        gen, size)  #84 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(random_node)  #82 (line in Coconut source)


@_coconut_tco  #88 (line in Coconut source)
def random_term(gen: Random, size: int) -> Node:  #88 (line in Coconut source)
    @_coconut_tco  #89 (line in Coconut source)
    def _coconut_where_leaf_0():  #89 (line in Coconut source)
        return _coconut_tail_call_of(random_node)(gen, size // 2)  #90 (line in Coconut source)

    @_coconut_tco  #91 (line in Coconut source)
    def _coconut_where_plain_0():  #92 (line in Coconut source)
        if not size:  #92 (line in Coconut source)
            return _coconut_tail_call_of(Val)(gen.randrange(100))  #92 (line in Coconut source)
        return _coconut_tail_call_of(gen.choice([_coconut_partial(Bin, op) for op in "+-*/^"] + [_coconut_partial(If, _coconut_where_leaf_0()),]))(_coconut_where_leaf_0(), _coconut_where_leaf_0())  #93 (line in Coconut source)



    return _coconut_tail_call_of(gen.choice([Neg, Fac] + [ident,] * 7))(_coconut_where_plain_0())  #89 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(random_term)  #88 (line in Coconut source)


@_coconut_tco  #97 (line in Coconut source)
def binary(op: str) -> T.Any:  #97 (line in Coconut source)
    return _coconut_tail_call_of((_coconut_op_U3c_U24))(_coconut_partial(Bin, op), char(op))  #97 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(binary)  #97 (line in Coconut source)


table: T.Any = [  #100 (line in Coconut source)
    [Prefix((_coconut_op_U3c_U24)(Neg, char("-"))), Postfix((_coconut_op_U3c_U24)(Fac, char("!"))), InfixN(binary("%"))],  #101 (line in Coconut source)
    [InfixR(binary("^")),],  #102 (line in Coconut source)
    [InfixL(binary("*")), InfixL(binary("/"))],  #103 (line in Coconut source)
    [InfixL(binary("+")), InfixL(binary("-"))],  #104 (line in Coconut source)
    [TernR((_coconut_op_U3c_U24)(((_coconut_op_U3c_U24)(If, char(":"))), char("?"))),]]  #105 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #100 (line in Coconut source)
digits: T.Any = (fmap)(_coconut_base_compose("".join, (int, 0, False), (Val, 0, False)), C.some(digitChar))  #107 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #107 (line in Coconut source)
term: T.Any = (_coconut_op_U3c_U7c_U3e)(C.between(char("("), char(")"), lazy(lambda: expr)), digits)  #108 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #108 (line in Coconut source)
expr: T.Any = makeExprParser(term, table)  #109 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #109 (line in Coconut source)


def test_expressions() -> None:  #112 (line in Coconut source)
    gen = Random(0)  #113 (line in Coconut source)
    nodes = [random_node(gen, i % 40) for i in range(100)]  #114 (line in Coconut source)
    assert [prs(expr, show_node(node)) for node in nodes] == nodes  #115 (line in Coconut source)
    assert prs(expr, "-1!") == Fac(Neg(Val(1)))  #116 (line in Coconut source)
    long = prs(expr, "1" + "+1" * 2000)  #117 (line in Coconut source)
    assert (len)((list)((takewhile)(_coconut_complex_partial(isinstance, {1: Bin}, 2, ()), iterate(((lambda _coconut_obj: _coconut_obj.a) if TYPE_CHECKING else _coconut.operator.attrgetter("a")), long)))) == 2000  #118 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_expressions)  #112 (line in Coconut source)


def test_expression_errors() -> None:  #121 (line in Coconut source)
    start = (_coconut_op_U3c_U3e)((_coconut_op_U3c_U3e)(etok("-"), etok("(")), elabel("digit"))  #122 (line in Coconut source)
    unsigned = (_coconut_op_U3c_U3e)(etok("("), elabel("digit"))  #123 (line in Coconut source)
    ops = [etok(c) for c in "!%^*/+-?"]  #124 (line in Coconut source)
    operators = (_coconut_op_U3c_U3e)(reduce((_coconut_op_U3c_U3e), ops), eeof)  #125 (line in Coconut source)
    cases = [  #126 (line in Coconut source)
        ("", err(0, (_coconut_op_U3c_U3e)(ueof, start))),  #127 (line in Coconut source)
        ("-", err(1, (_coconut_op_U3c_U3e)(ueof, unsigned))),  #128 (line in Coconut source)
        ("(", err(1, (_coconut_op_U3c_U3e)(ueof, start))),  #129 (line in Coconut source)
        ("*", err(0, (_coconut_op_U3c_U3e)(utok("*"), start))),  #130 (line in Coconut source)
        ("1+", err(2, (_coconut_op_U3c_U3e)(ueof, start))),  #131 (line in Coconut source)
        ("(1)(2)", err(3, (_coconut_op_U3c_U3e)(utok("("), operators))),  #132 (line in Coconut source)
        ("1?2", err(3, (_coconut_op_U3c_U3e)((_coconut_op_U3c_U3e)((_coconut_op_U3c_U3e)(ueof, elabel("digit")), etok(":")), reduce((_coconut_op_U3c_U3e), ops)))),  #133 (line in Coconut source)
        ("1%2%3", err(3, (_coconut_op_U3c_U3e)((_coconut_op_U3c_U3e)((_coconut_op_U3c_U3e)(utok("%"), elabel("digit")), eeof), reduce((_coconut_op_U3c_U3e), ops[:1] + ops[2:])))),  #134 (line in Coconut source)
        ("--1", err(1, (_coconut_op_U3c_U3e)(utok("-"), unsigned))),  #135 (line in Coconut source)
        ("1!!", err(2, (_coconut_op_U3c_U3e)((_coconut_op_U3c_U3e)(utok("!"), eeof), reduce((_coconut_op_U3c_U3e), ops[1:]))))]  #136 (line in Coconut source)
    assert [(s, prs(expr, s)) for s, _ in cases] == cases  #138 (line in Coconut source)
    bare = makeExprParser(term, [])  #139 (line in Coconut source)
    assert prs(bare, "(1)") == Val(1)  #140 (line in Coconut source)
    assert prs(bare, "1+2") == err(1, (_coconut_op_U3c_U3e)((_coconut_op_U3c_U3e)(utok("+"), elabel("digit")), eeof))  #141 (line in Coconut source)
    mixed = makeExprParser(term, [[InfixL(binary("-")), InfixR(binary("^"))],])  #142 (line in Coconut source)
    assert prs(mixed, "1^2^3") == Bin("^", Val(1), Bin("^", Val(2), Val(3)))  #143 (line in Coconut source)
    assert prs(mixed, "1-2^3") == err(3, (_coconut_op_U3c_U3e)((_coconut_op_U3c_U3e)((_coconut_op_U3c_U3e)(utok("^"), elabel("digit")), etok("-")), eeof))  #144 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_expression_errors)  #121 (line in Coconut source)


def test_permutations() -> None:  #147 (line in Coconut source)
    abc = liftA3(  #148 (line in Coconut source)
        lambda *parts: "".join(parts),  #149 (line in Coconut source)
        toPermutationWithDefault("x", char("a")),  #150 (line in Coconut source)
        toPermutationWithDefault("y", char("b")),  #151 (line in Coconut source)
        toPermutationWithDefault("z", char("c")))  #152 (line in Coconut source)
    @_coconut_tco  #154 (line in Coconut source)
    def run(p, s):  #154 (line in Coconut source)
        return _coconut_tail_call_of(prs)(liftA2((_coconut_comma_op), p, takeRest), s)  #154 (line in Coconut source)

    cases = [  #155 (line in Coconut source)
        ("abc", ("abc", "")), ("cab", ("abc", "")), ("cba", ("abc", "")), ("aab", ("ayz", "ab")),  #156 (line in Coconut source)
        ("bba", ("xbz", "ba")), ("cac", ("ayc", "c")), ("q", ("xyz", "q")), ("", ("xyz", ""))]  #157 (line in Coconut source)
    assert [(s, run(runPermutation(abc), s)) for s, _ in cases] == cases  #159 (line in Coconut source)
    with_commas = intercalateEffect(char(","), abc)  #160 (line in Coconut source)
    comma_cases = [  #161 (line in Coconut source)
        ("a,c,b", ("abc", "")),  #162 (line in Coconut source)
        ("c,b,a", ("abc", "")),  #163 (line in Coconut source)
        ("aab", ("ayz", "ab")),  #164 (line in Coconut source)
        ("a,ba", ("abz", "a")),  #165 (line in Coconut source)
        (",", ("xyz", ","))]  #166 (line in Coconut source)
    assert [(s, run(with_commas, s)) for s, _ in comma_cases] == comma_cases  #168 (line in Coconut source)
    assert prs(with_commas, "a,") == err(2, (_coconut_op_U3c_U3e)((_coconut_op_U3c_U3e)(ueof, etok("b")), etok("c")))  #169 (line in Coconut source)
    assert prs(with_commas, "a,a") == err(2, (_coconut_op_U3c_U3e)((_coconut_op_U3c_U3e)(utok("a"), etok("b")), etok("c")))  #170 (line in Coconut source)
    both = liftA2((_coconut_comma_op), toPermutation(char("a")), toPermutation(char("b")))  #171 (line in Coconut source)
    assert prs(runPermutation(both), "ba") == ("a", "b")  #172 (line in Coconut source)
    assert prs(runPermutation(both), "") == err(0, (_coconut_op_U3c_U3e)(etok("a"), etok("b")))  #173 (line in Coconut source)
    assert prs(runPermutation(both), "bb") == err(1, etok("a"))  #174 (line in Coconut source)
    assert prs(intercalateEffect(char(","), both), "a") == err(1, etok(","))  #175 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_permutations)  #147 (line in Coconut source)


def test_nonempty() -> None:  #178 (line in Coconut source)
    comma = char(",")  #179 (line in Coconut source)
    assert prs(CN.some(digitChar), "12") == NonEmpty("1", ["2",])  #180 (line in Coconut source)
    assert prs(CN.sepBy1(letterChar, comma), "a,b") == NonEmpty("a", ["b",])  #181 (line in Coconut source)
    assert prs(CN.sepEndBy1(letterChar, comma), "a,b,") == NonEmpty("a", ["b",])  #182 (line in Coconut source)
    assert prs(CN.endBy1(letterChar, comma), "a,b,") == NonEmpty("a", ["b",])  #183 (line in Coconut source)
    assert prs(CN.someTill(letterChar, comma), "ab,") == NonEmpty("a", ["b",])  #184 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_nonempty)  #178 (line in Coconut source)


def test_in_other_monads() -> None:  #187 (line in Coconut source)
    """The combinators work in anything with <|>, such as STM."""  #188 (line in Coconut source)

    @do  #190 (line in Coconut source)
    async def countdown(var: TVar[int]) -> STM[int]:  #191 (line in Coconut source)
        n = await readTVar(var)  #192 (line in Coconut source)
        await check(n > 0)  #193 (line in Coconut source)
        await writeTVar(var, n - 1)  #194 (line in Coconut source)
        return pure(n)  #195 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(countdown, None, lambda: {"TVar": lambda: TVar, "int": lambda: int, "STM": lambda: STM})  #190 (line in Coconut source)


    @do  #197 (line in Coconut source)
    async def counts() -> IO[T.Any]:  #198 (line in Coconut source)
        var = await newTVarIO(5)  #199 (line in Coconut source)
        pair = await atomically(C.count(2, countdown(var)))  #200 (line in Coconut source)
        some_more = await atomically(C.count_(1, 2, countdown(var)))  #201 (line in Coconut source)
        everything = await atomically(C.many(countdown(var)))  #202 (line in Coconut source)
        nothing_left = await atomically(C.option(0, countdown(var)))  #203 (line in Coconut source)
        return pure((pair, some_more, everything, nothing_left))  #204 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(counts, None, lambda: {"IO": lambda: IO, "T": lambda: T})  #197 (line in Coconut source)


    assert unIO(counts()) == ([5, 4], [3, 2], [1,], 0)  #206 (line in Coconut source)
    assert C.choice([nothing, Just(1), Just(2)]) == Just(1)  #207 (line in Coconut source)
    assert C.eitherP(nothing, Just(1)) == Just(Right(1))  #208 (line in Coconut source)
    assert C.count(2, Just(1)) == Just([1, 1])  #209 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_in_other_monads)  #187 (line in Coconut source)
