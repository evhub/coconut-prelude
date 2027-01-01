#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xa1f2184e

# Compiled with Coconut version 3.4.0-post_dev137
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
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev137', '39', True)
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



if TYPE_CHECKING:  #7 (line in Coconut source)
    import typing as T  #7 (line in Coconut source)
else:  #7 (line in Coconut source)
    try:  #7 (line in Coconut source)
        T = _coconut.typing  #7 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #7 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #7 (line in Coconut source)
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
_coconut_star_import_0 = _coconut_star_import(_coconut.globals(), "prelude.Control.Monad.Combinators.Expr")  # NOQA (every name)  #20 (line in Coconut source)
from prelude.Control.Monad.Combinators.Expr import *  # NOQA (every name)  #20 (line in Coconut source)
_coconut_star_import_0.finish()  # NOQA (every name)  #20 (line in Coconut source)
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
from prelude.Data.List.NonEmpty import NonEmpty  #33 (line in Coconut source)
from prelude.base.do_notation import do  #34 (line in Coconut source)
from prelude.base.io import unIO  #35 (line in Coconut source)
from prelude.Text.Megaparsec import parse  #36 (line in Coconut source)
from prelude.Text.Megaparsec import eof  #36 (line in Coconut source)
from prelude.Text.Megaparsec import lazy  #36 (line in Coconut source)
from prelude.Text.Megaparsec import takeRest  #36 (line in Coconut source)
from prelude.Text.Megaparsec.Char import char  #37 (line in Coconut source)
from prelude.Text.Megaparsec.Char import digitChar  #37 (line in Coconut source)
from prelude.Text.Megaparsec.Char import letterChar  #37 (line in Coconut source)
from prelude.Text.Megaparsec.Error.Builder import err  #38 (line in Coconut source)
from prelude.Text.Megaparsec.Error.Builder import utok  #38 (line in Coconut source)
from prelude.Text.Megaparsec.Error.Builder import ueof  #38 (line in Coconut source)
from prelude.Text.Megaparsec.Error.Builder import etok  #38 (line in Coconut source)
from prelude.Text.Megaparsec.Error.Builder import elabel  #38 (line in Coconut source)
from prelude.Text.Megaparsec.Error.Builder import eeof  #38 (line in Coconut source)


def prs(p: T.Any, s: str) -> T.Any:  #41 (line in Coconut source)
    _coconut_where_result_0 = parse((_coconut_op_U3c_U2a)(p, eof), "", s)  #43 (line in Coconut source)


    return _coconut_where_result_0.x if (isinstance)(_coconut_where_result_0, Right) else _coconut_where_result_0.x.bundleErrors.head  #42 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(prs)  #41 (line in Coconut source)


class _coconut_union_Node(_coconut.union_base):  #46 (line in Coconut source)
    __slots__ = ()  #46 (line in Coconut source)
    if TYPE_CHECKING:  #46 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[Val], _coconut.typing.Type[Neg], _coconut.typing.Type[Fac], _coconut.typing.Type[Bin], _coconut.typing.Type[If]], ...]]'  #46 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Node]]'  #46 (line in Coconut source)
    else:  #46 (line in Coconut source)
        _coconut_union_variants = ('Val', 'Neg', 'Fac', 'Bin', 'If')  #46 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_Node = _coconut.class_named(_coconut_py_str('Node'))(_coconut_union_Node)  #46 (line in Coconut source)
class Val(_coconut_union_Node, _coconut.NamedTuple("Val", [("x", 'int')]), _coconut.union_variant):  #47 (line in Coconut source)
    __slots__ = ()  #47 (line in Coconut source)
    _coconut_is_data = True  #47 (line in Coconut source)
    __match_args__ = ('x',)  #47 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #47 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #47 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #47 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #47 (line in Coconut source)
    def __eq__(self, other):  #47 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #47 (line in Coconut source)
    def __hash__(self):  #47 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #47 (line in Coconut source)
    if not TYPE_CHECKING:  #47 (line in Coconut source)
        x: int  #47 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #47 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #47 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #47 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #47 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #47 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (x,) = _coconut.data_field_getters(1)  #47 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #47 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('x',))  #47 (line in Coconut source)
class Neg(_coconut_union_Node, _coconut.NamedTuple("Neg", [("a", 'Node')]), _coconut.union_variant):  #48 (line in Coconut source)
    __slots__ = ()  #48 (line in Coconut source)
    _coconut_is_data = True  #48 (line in Coconut source)
    __match_args__ = ('a',)  #48 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #48 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #48 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #48 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #48 (line in Coconut source)
    def __eq__(self, other):  #48 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #48 (line in Coconut source)
    def __hash__(self):  #48 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #48 (line in Coconut source)
    if not TYPE_CHECKING:  #48 (line in Coconut source)
        a: Node  #48 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #48 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #48 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #48 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #48 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #48 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (a,) = _coconut.data_field_getters(1)  #48 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #48 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('a',))  #48 (line in Coconut source)
class Fac(_coconut_union_Node, _coconut.NamedTuple("Fac", [("a", 'Node')]), _coconut.union_variant):  #49 (line in Coconut source)
    __slots__ = ()  #49 (line in Coconut source)
    _coconut_is_data = True  #49 (line in Coconut source)
    __match_args__ = ('a',)  #49 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #49 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #49 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #49 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #49 (line in Coconut source)
    def __eq__(self, other):  #49 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #49 (line in Coconut source)
    def __hash__(self):  #49 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #49 (line in Coconut source)
    if not TYPE_CHECKING:  #49 (line in Coconut source)
        a: Node  #49 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #49 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #49 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #49 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #49 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #49 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (a,) = _coconut.data_field_getters(1)  #49 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #49 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('a',))  #49 (line in Coconut source)
class Bin(_coconut_union_Node, _coconut.NamedTuple("Bin", [("op", 'str'), ("a", 'Node'), ("b", 'Node')]), _coconut.union_variant):  #50 (line in Coconut source)
    __slots__ = ()  #50 (line in Coconut source)
    _coconut_is_data = True  #50 (line in Coconut source)
    __match_args__ = ('op', 'a', 'b')  #50 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #50 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #50 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #50 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #50 (line in Coconut source)
    def __eq__(self, other):  #50 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #50 (line in Coconut source)
    def __hash__(self):  #50 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #50 (line in Coconut source)
    if not TYPE_CHECKING:  #50 (line in Coconut source)
        op: str  #50 (line in Coconut source)
        a: Node  #50 (line in Coconut source)
        b: Node  #50 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #50 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #50 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #50 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #50 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #50 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (op, a, b,) = _coconut.data_field_getters(3)  #50 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #50 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('op', 'a', 'b'))  #50 (line in Coconut source)
class If(_coconut_union_Node, _coconut.NamedTuple("If", [("c", 'Node'), ("a", 'Node'), ("b", 'Node')]), _coconut.union_variant):  #51 (line in Coconut source)
    __slots__ = ()  #51 (line in Coconut source)
    _coconut_is_data = True  #51 (line in Coconut source)
    __match_args__ = ('c', 'a', 'b')  #51 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #51 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #51 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #51 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #51 (line in Coconut source)
    def __eq__(self, other):  #51 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #51 (line in Coconut source)
    def __hash__(self):  #51 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #51 (line in Coconut source)
    if not TYPE_CHECKING:  #51 (line in Coconut source)
        c: Node  #51 (line in Coconut source)
        a: Node  #51 (line in Coconut source)
        b: Node  #51 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #51 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #51 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #51 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #51 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #51 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (c, a, b,) = _coconut.data_field_getters(3)  #51 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #51 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('c', 'a', 'b'))  #51 (line in Coconut source)


if TYPE_CHECKING:  #46 (line in Coconut source)
    Node: _coconut.typing.TypeAlias = Val | Neg | Fac | Bin | If  #46 (line in Coconut source)
else:  #46 (line in Coconut source)
    _coconut_union_Node.__union_variants__ = (Val, Neg, Fac, Bin, If)  #46 (line in Coconut source)
    _coconut_union_Node.__union__ = _coconut_union_Node  #46 (line in Coconut source)
    Node = _coconut_union_Node  #46 (line in Coconut source)

levels = {"%": 0, "^": 1, "*": 2, "/": 2, "+": 3, "-": 3}  #54 (line in Coconut source)


if TYPE_CHECKING:  #57 (line in Coconut source)
    def level(node: Node) -> int:  #57 (line in Coconut source)
        """How loosely a node binds."""  #57 (line in Coconut source)

        if _coconut.isinstance(node, Bin):  #60 (line in Coconut source)
            op = node.op  #60 (line in Coconut source)
            return levels[op]  #60 (line in Coconut source)
        if _coconut.isinstance(node, If):  #61 (line in Coconut source)
            return 4  #61 (line in Coconut source)
        return 0  #62 (line in Coconut source)


else:  #57 (line in Coconut source)
    @_coconut_match_params('1 node', {"node": 'Node', "return": 'int'})  #57 (line in Coconut source)
    def level(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #57 (line in Coconut source)
        """How loosely a node binds."""  #57 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #57 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #57 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #57 (line in Coconut source)
        if not _coconut_match_check_0:  #60 (line in Coconut source)
            if _coconut_match_args_len == 1:  #60 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #60 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, Bin if TYPE_CHECKING or _coconut_type(Bin) is _coconut_type else _coconut_checkable(Bin)):  #60 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_temp_0 if _coconut_type(_coconut_match_temp_0) is Bin and _coconut.len(_coconut_match_temp_0) == 3 else _coconut_match_data_fields(_coconut_match_temp_0, Bin, 'Bin', 3)  #60 (line in Coconut source)
                    if _coconut_match_temp_1 is not None:  #60 (line in Coconut source)
                        _coconut_match_set_name_op = _coconut_match_temp_1[0]  #60 (line in Coconut source)
                        if not _coconut_match_kwargs:  #60 (line in Coconut source)
                            _coconut_match_check_0 = True  #60 (line in Coconut source)
            if _coconut_match_check_0:  #60 (line in Coconut source)
                op = _coconut_match_set_name_op  #60 (line in Coconut source)

                return levels[op]  #60 (line in Coconut source)

        if not _coconut_match_check_0:  #61 (line in Coconut source)
            if _coconut_match_args_len == 1:  #61 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0]  #61 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_2, If if TYPE_CHECKING or _coconut_type(If) is _coconut_type else _coconut_checkable(If)):  #61 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_temp_2 if _coconut_type(_coconut_match_temp_2) is If and _coconut.len(_coconut_match_temp_2) == 3 else _coconut_match_data_fields(_coconut_match_temp_2, If, 'If', 3)  #61 (line in Coconut source)
                    if _coconut_match_temp_3 is not None:  #61 (line in Coconut source)
                        if not _coconut_match_kwargs:  #61 (line in Coconut source)
                            _coconut_match_check_0 = True  #61 (line in Coconut source)
            if _coconut_match_check_0:  #61 (line in Coconut source)

                return 4  #61 (line in Coconut source)

        if not _coconut_match_check_0:  #62 (line in Coconut source)
            if _coconut_match_args_len == 1:  #62 (line in Coconut source)
                if not _coconut_match_kwargs:  #62 (line in Coconut source)
                    _coconut_match_check_0 = True  #62 (line in Coconut source)
            if _coconut_match_check_0:  #62 (line in Coconut source)

                return 0  #62 (line in Coconut source)



        if _coconut_match_check_0 is False:  #57 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def level', _coconut_match_args, _coconut_match_kwargs)  #57 (line in Coconut source)




def parens(s: str) -> str:  #65 (line in Coconut source)
    return f"({s})"  #65 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parens)  #65 (line in Coconut source)


if TYPE_CHECKING:  #68 (line in Coconut source)
    @_coconut_tco  #68 (line in Coconut source)
    def show_node(node: Node) -> str:  #68 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #68 (line in Coconut source)
            if _coconut.isinstance(node, Val) or _coconut.isinstance(node, Neg) or _coconut.isinstance(node, Fac) or _coconut.isinstance(node, Bin) or _coconut.isinstance(node, If):  #68 (line in Coconut source)
                pass  #68 (line in Coconut source)
            else:  #68 (line in Coconut source)
                _coconut.match_must_be_total(node)  #68 (line in Coconut source)
        if _coconut.isinstance(node, Val):  #70 (line in Coconut source)
            _coconut_case_x_0 = node.x  #70 (line in Coconut source)
            return str(_coconut_case_x_0)  #70 (line in Coconut source)
        if _coconut.isinstance(node, Neg):  #71 (line in Coconut source)
            _coconut_case_n_0 = node  #71 (line in Coconut source)
            _coconut_case_x_1 = node.a  #71 (line in Coconut source)
            return "-" + show_gt(_coconut_case_n_0, _coconut_case_x_1)  #71 (line in Coconut source)
        if _coconut.isinstance(node, Fac):  #72 (line in Coconut source)
            _coconut_case_n_1 = node  #72 (line in Coconut source)
            _coconut_case_x_2 = node.a  #72 (line in Coconut source)
            return show_gt(_coconut_case_n_1, _coconut_case_x_2) + "!"  #72 (line in Coconut source)
        if _coconut.isinstance(node, Bin):  #73 (line in Coconut source)
            _coconut_case_n_2 = node  #74 (line in Coconut source)
            op = node.op  #74 (line in Coconut source)
            _coconut_case_x_3 = node.a  #74 (line in Coconut source)
            _coconut_case_y_0 = node.b  #74 (line in Coconut source)
            return (show_ge(_coconut_case_n_2, _coconut_case_x_3) + op + show_ge(_coconut_case_n_2, _coconut_case_y_0) if op == "%"  #74 (line in Coconut source)
                else show_ge(_coconut_case_n_2, _coconut_case_x_3) + op + show_gt(_coconut_case_n_2, _coconut_case_y_0) if op == "^"  #75 (line in Coconut source)
                else show_gt(_coconut_case_n_2, _coconut_case_x_3) + op + show_ge(_coconut_case_n_2, _coconut_case_y_0))  #76 (line in Coconut source)
        if _coconut.isinstance(node, If):  #78 (line in Coconut source)
            _coconut_case_n_3 = node  #78 (line in Coconut source)
            c = node.c  #78 (line in Coconut source)
            _coconut_case_x_4 = node.a  #78 (line in Coconut source)
            _coconut_case_y_1 = node.b  #78 (line in Coconut source)
            return f"{show_ge(_coconut_case_n_3, c)}?{show_gt(_coconut_case_n_3, _coconut_case_x_4)}:{show_gt(_coconut_case_n_3, _coconut_case_y_1)}"  #78 (line in Coconut source)


        raise _coconut.NotImplementedError  #68 (line in Coconut source)
else:  #68 (line in Coconut source)
    @_coconut_tco  #68 (line in Coconut source)
    @_coconut_match_params('1 node', {"node": 'Node', "return": 'str'})  #68 (line in Coconut source)
    def show_node(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #68 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #68 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #68 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #68 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #68 (line in Coconut source)
        if not _coconut_match_check_1:  #70 (line in Coconut source)
            if _coconut_match_args_len == 1:  #70 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0]  #70 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_4, Val if TYPE_CHECKING or _coconut_type(Val) is _coconut_type else _coconut_checkable(Val)):  #70 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_temp_4 if _coconut_type(_coconut_match_temp_4) is Val and _coconut.len(_coconut_match_temp_4) == 1 else _coconut_match_data_fields(_coconut_match_temp_4, Val, 'Val', 1)  #70 (line in Coconut source)
                    if _coconut_match_temp_5 is not None:  #70 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_5[0]  #70 (line in Coconut source)
                        if not _coconut_match_kwargs:  #70 (line in Coconut source)
                            _coconut_match_check_1 = True  #70 (line in Coconut source)
            if _coconut_match_check_1:  #70 (line in Coconut source)
                x = _coconut_match_set_name_x  #70 (line in Coconut source)

                return _coconut_tail_call_of(str)(x)  #70 (line in Coconut source)

        if not _coconut_match_check_1:  #71 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #71 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("n" in _coconut_match_kwargs)):  #71 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("n")  #71 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_6, Neg if TYPE_CHECKING or _coconut_type(Neg) is _coconut_type else _coconut_checkable(Neg)):  #71 (line in Coconut source)
                    _coconut_match_set_name_n = _coconut_match_temp_6  #71 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_temp_6 if _coconut_type(_coconut_match_temp_6) is Neg and _coconut.len(_coconut_match_temp_6) == 1 else _coconut_match_data_fields(_coconut_match_temp_6, Neg, 'Neg', 1)  #71 (line in Coconut source)
                    if _coconut_match_temp_7 is not None:  #71 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_7[0]  #71 (line in Coconut source)
                        if not _coconut_match_kwargs:  #71 (line in Coconut source)
                            _coconut_match_check_1 = True  #71 (line in Coconut source)
            if _coconut_match_check_1:  #71 (line in Coconut source)
                n = _coconut_match_set_name_n  #71 (line in Coconut source)
                x = _coconut_match_set_name_x  #71 (line in Coconut source)

                return "-" + show_gt(n, x)  #71 (line in Coconut source)

        if not _coconut_match_check_1:  #72 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #72 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("n" in _coconut_match_kwargs)):  #72 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("n")  #72 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_8, Fac if TYPE_CHECKING or _coconut_type(Fac) is _coconut_type else _coconut_checkable(Fac)):  #72 (line in Coconut source)
                    _coconut_match_set_name_n = _coconut_match_temp_8  #72 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_temp_8 if _coconut_type(_coconut_match_temp_8) is Fac and _coconut.len(_coconut_match_temp_8) == 1 else _coconut_match_data_fields(_coconut_match_temp_8, Fac, 'Fac', 1)  #72 (line in Coconut source)
                    if _coconut_match_temp_9 is not None:  #72 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_9[0]  #72 (line in Coconut source)
                        if not _coconut_match_kwargs:  #72 (line in Coconut source)
                            _coconut_match_check_1 = True  #72 (line in Coconut source)
            if _coconut_match_check_1:  #72 (line in Coconut source)
                n = _coconut_match_set_name_n  #72 (line in Coconut source)
                x = _coconut_match_set_name_x  #72 (line in Coconut source)

                return show_gt(n, x) + "!"  #72 (line in Coconut source)

        if not _coconut_match_check_1:  #73 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #73 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("n" in _coconut_match_kwargs)):  #73 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("n")  #73 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_10, Bin if TYPE_CHECKING or _coconut_type(Bin) is _coconut_type else _coconut_checkable(Bin)):  #73 (line in Coconut source)
                    _coconut_match_set_name_n = _coconut_match_temp_10  #73 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut_match_temp_10 if _coconut_type(_coconut_match_temp_10) is Bin and _coconut.len(_coconut_match_temp_10) == 3 else _coconut_match_data_fields(_coconut_match_temp_10, Bin, 'Bin', 3)  #73 (line in Coconut source)
                    if _coconut_match_temp_11 is not None:  #73 (line in Coconut source)
                        _coconut_match_set_name_op = _coconut_match_temp_11[0]  #73 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_11[1]  #73 (line in Coconut source)
                        _coconut_match_set_name_y = _coconut_match_temp_11[2]  #73 (line in Coconut source)
                        if not _coconut_match_kwargs:  #73 (line in Coconut source)
                            _coconut_match_check_1 = True  #73 (line in Coconut source)
            if _coconut_match_check_1:  #73 (line in Coconut source)
                n = _coconut_match_set_name_n  #73 (line in Coconut source)
                op = _coconut_match_set_name_op  #73 (line in Coconut source)
                x = _coconut_match_set_name_x  #73 (line in Coconut source)
                y = _coconut_match_set_name_y  #73 (line in Coconut source)

                return (show_ge(n, x) + op + show_ge(n, y) if op == "%"  #74 (line in Coconut source)
                    else show_ge(n, x) + op + show_gt(n, y) if op == "^"  #75 (line in Coconut source)
                    else show_gt(n, x) + op + show_ge(n, y))  #76 (line in Coconut source)

        if not _coconut_match_check_1:  #78 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #78 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("n" in _coconut_match_kwargs)):  #78 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("n")  #78 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_12, If if TYPE_CHECKING or _coconut_type(If) is _coconut_type else _coconut_checkable(If)):  #78 (line in Coconut source)
                    _coconut_match_set_name_n = _coconut_match_temp_12  #78 (line in Coconut source)
                    _coconut_match_temp_13 = _coconut_match_temp_12 if _coconut_type(_coconut_match_temp_12) is If and _coconut.len(_coconut_match_temp_12) == 3 else _coconut_match_data_fields(_coconut_match_temp_12, If, 'If', 3)  #78 (line in Coconut source)
                    if _coconut_match_temp_13 is not None:  #78 (line in Coconut source)
                        _coconut_match_set_name_c = _coconut_match_temp_13[0]  #78 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_13[1]  #78 (line in Coconut source)
                        _coconut_match_set_name_y = _coconut_match_temp_13[2]  #78 (line in Coconut source)
                        if not _coconut_match_kwargs:  #78 (line in Coconut source)
                            _coconut_match_check_1 = True  #78 (line in Coconut source)
            if _coconut_match_check_1:  #78 (line in Coconut source)
                n = _coconut_match_set_name_n  #78 (line in Coconut source)
                c = _coconut_match_set_name_c  #78 (line in Coconut source)
                x = _coconut_match_set_name_x  #78 (line in Coconut source)
                y = _coconut_match_set_name_y  #78 (line in Coconut source)

                return f"{show_ge(n, c)}?{show_gt(n, x)}:{show_gt(n, y)}"  #78 (line in Coconut source)



        if _coconut_match_check_1 is False:  #68 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def show_node', _coconut_match_args, _coconut_match_kwargs)  #68 (line in Coconut source)




@_coconut_tco  #81 (line in Coconut source)
def show_gt(parent: Node, node: Node) -> str:  #81 (line in Coconut source)
    if level(node) > level(parent):  #82 (line in Coconut source)
        return _coconut_tail_call_of(show_cmp)(node)  #82 (line in Coconut source)
    return _coconut_tail_call_of(show_node)(node)  #82 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(show_gt)  #81 (line in Coconut source)


@_coconut_tco  #86 (line in Coconut source)
def show_ge(parent: Node, node: Node) -> str:  #86 (line in Coconut source)
    if level(node) >= level(parent):  #87 (line in Coconut source)
        return _coconut_tail_call_of(show_cmp)(node)  #87 (line in Coconut source)
    return _coconut_tail_call_of(show_node)(node)  #87 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(show_ge)  #86 (line in Coconut source)


@_coconut_tco  #91 (line in Coconut source)
def show_cmp(node: Node) -> str:  #91 (line in Coconut source)
    if level(node) == 0:  #92 (line in Coconut source)
        return _coconut_tail_call_of(show_node)(node)  #92 (line in Coconut source)
    return _coconut_tail_call_of(parens)(show_node(node))  #92 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(show_cmp)  #91 (line in Coconut source)


@_coconut_tco  #96 (line in Coconut source)
def random_node(gen: Random, size: int) -> Node:  #96 (line in Coconut source)
    if gen.random() < 0.1:  #97 (line in Coconut source)
        return Bin("%", random_term(gen, size // 2), random_term(gen, size // 2))  #97 (line in Coconut source)
    return _coconut_tail_call_of(random_term)(  #97 (line in Coconut source)
        gen, size)  #98 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(random_node)  #96 (line in Coconut source)


@_coconut_tco  #102 (line in Coconut source)
def random_term(gen: Random, size: int) -> Node:  #102 (line in Coconut source)
    @_coconut_tco  #103 (line in Coconut source)
    def _coconut_where_leaf_0():  #103 (line in Coconut source)
        return _coconut_tail_call_of(random_node)(gen, size // 2)  #104 (line in Coconut source)


    @_coconut_tco  #106 (line in Coconut source)
    def _coconut_where_plain_0():  #107 (line in Coconut source)
        if not size:  #107 (line in Coconut source)
            return _coconut_tail_call_of(Val)(gen.randrange(100))  #107 (line in Coconut source)
        return _coconut_tail_call_of(gen.choice([_coconut_partial(Bin, op) for op in "+-*/^"] + [_coconut_partial(If, _coconut_where_leaf_0()),]))(_coconut_where_leaf_0(), _coconut_where_leaf_0())  #108 (line in Coconut source)



    return _coconut_tail_call_of(gen.choice([Neg, Fac] + [ident,] * 7))(_coconut_where_plain_0())  #103 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(random_term)  #102 (line in Coconut source)


@_coconut_tco  #112 (line in Coconut source)
def binary(op: str) -> T.Any:  #112 (line in Coconut source)
    return _coconut_tail_call_of((_coconut_op_U3c_U24))(_coconut_partial(Bin, op), char(op))  #112 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(binary)  #112 (line in Coconut source)


table: T.Any = [  #115 (line in Coconut source)
    [Prefix((_coconut_op_U3c_U24)(Neg, char("-"))), Postfix((_coconut_op_U3c_U24)(Fac, char("!"))), InfixN(binary("%"))],  #116 (line in Coconut source)
    [InfixR(binary("^")),],  #117 (line in Coconut source)
    [InfixL(binary("*")), InfixL(binary("/"))],  #118 (line in Coconut source)
    [InfixL(binary("+")), InfixL(binary("-"))],  #119 (line in Coconut source)
    [TernR((_coconut_op_U3c_U24)(((_coconut_op_U3c_U24)(If, char(":"))), char("?"))),]]  #120 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #115 (line in Coconut source)
digits: T.Any = (fmap)(_coconut_base_compose("".join, (int, 0, False), (Val, 0, False)), C.some(digitChar))  #122 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #122 (line in Coconut source)
term: T.Any = (_coconut_op_U3c_U7c_U3e)(C.between(char("("), char(")"), lazy(lambda: expr)), digits)  #123 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #123 (line in Coconut source)
expr: T.Any = makeExprParser(term, table)  #124 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #124 (line in Coconut source)


def test_expressions() -> None:  #127 (line in Coconut source)
    gen = Random(0)  #128 (line in Coconut source)
    nodes = [random_node(gen, i % 40) for i in range(100)]  #129 (line in Coconut source)
    assert [prs(expr, show_node(node)) for node in nodes] == nodes  #130 (line in Coconut source)
    assert prs(expr, "-1!") == Fac(Neg(Val(1)))  #131 (line in Coconut source)
    long = prs(expr, "1" + "+1" * 2000)  #132 (line in Coconut source)
    assert (len)((list)((takewhile)(_coconut_complex_partial(isinstance, {1: Bin}, 2, ()), iterate(((lambda _coconut_obj: _coconut_obj.a) if TYPE_CHECKING else _coconut.operator.attrgetter("a")), long)))) == 2000  #133 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_expressions)  #127 (line in Coconut source)


def test_expression_errors() -> None:  #136 (line in Coconut source)
    start = (_coconut_op_U3c_U3e)((_coconut_op_U3c_U3e)(etok("-"), etok("(")), elabel("digit"))  #137 (line in Coconut source)
    unsigned = (_coconut_op_U3c_U3e)(etok("("), elabel("digit"))  #138 (line in Coconut source)
    ops = [etok(c) for c in "!%^*/+-?"]  #139 (line in Coconut source)
    operators = (_coconut_op_U3c_U3e)(reduce((_coconut_op_U3c_U3e), ops), eeof)  #140 (line in Coconut source)
    cases = [  #141 (line in Coconut source)
        ("", err(0, (_coconut_op_U3c_U3e)(ueof, start))),  #142 (line in Coconut source)
        ("-", err(1, (_coconut_op_U3c_U3e)(ueof, unsigned))),  #143 (line in Coconut source)
        ("(", err(1, (_coconut_op_U3c_U3e)(ueof, start))),  #144 (line in Coconut source)
        ("*", err(0, (_coconut_op_U3c_U3e)(utok("*"), start))),  #145 (line in Coconut source)
        ("1+", err(2, (_coconut_op_U3c_U3e)(ueof, start))),  #146 (line in Coconut source)
        ("(1)(2)", err(3, (_coconut_op_U3c_U3e)(utok("("), operators))),  #147 (line in Coconut source)
        ("1?2", err(3, (_coconut_op_U3c_U3e)((_coconut_op_U3c_U3e)((_coconut_op_U3c_U3e)(ueof, elabel("digit")), etok(":")), reduce((_coconut_op_U3c_U3e), ops)))), (  #148 (line in Coconut source)
            "1%2%3",  #150 (line in Coconut source)
            err(  #151 (line in Coconut source)
                3, (_coconut_op_U3c_U3e)((_coconut_op_U3c_U3e)((_coconut_op_U3c_U3e)(  #152 (line in Coconut source)
                utok("%"), elabel("digit")), eeof), reduce((_coconut_op_U3c_U3e), ops[:1] + ops[2:])))),  #153 (line in Coconut source)
        ("--1", err(1, (_coconut_op_U3c_U3e)(utok("-"), unsigned))),  #156 (line in Coconut source)
        ("1!!", err(2, (_coconut_op_U3c_U3e)((_coconut_op_U3c_U3e)(utok("!"), eeof), reduce((_coconut_op_U3c_U3e), ops[1:]))))]  #157 (line in Coconut source)
    assert [(s, prs(expr, s)) for s, _ in cases] == cases  #159 (line in Coconut source)
    bare = makeExprParser(term, [])  #160 (line in Coconut source)
    assert prs(bare, "(1)") == Val(1)  #161 (line in Coconut source)
    assert prs(bare, "1+2") == err(1, (_coconut_op_U3c_U3e)((_coconut_op_U3c_U3e)(utok("+"), elabel("digit")), eeof))  #162 (line in Coconut source)
    mixed = makeExprParser(term, [[InfixL(binary("-")), InfixR(binary("^"))],])  #163 (line in Coconut source)
    assert prs(mixed, "1^2^3") == Bin("^", Val(1), Bin("^", Val(2), Val(3)))  #164 (line in Coconut source)
    assert prs(mixed, "1-2^3") == err(  #165 (line in Coconut source)
        3, (_coconut_op_U3c_U3e)((_coconut_op_U3c_U3e)((_coconut_op_U3c_U3e)(utok("^"), elabel("digit")), etok("-")), eeof))  #166 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_expression_errors)  #136 (line in Coconut source)


def test_permutations() -> None:  #170 (line in Coconut source)
    abc = liftA3(  #171 (line in Coconut source)
        lambda *parts: "".join(parts),  #172 (line in Coconut source)
        toPermutationWithDefault("x", char("a")),  #173 (line in Coconut source)
        toPermutationWithDefault("y", char("b")),  #174 (line in Coconut source)
        toPermutationWithDefault("z", char("c")))  #175 (line in Coconut source)
    @_coconut_tco  #177 (line in Coconut source)
    def run(p, s):  #177 (line in Coconut source)
        return _coconut_tail_call_of(prs)(liftA2((_coconut_comma_op), p, takeRest), s)  #177 (line in Coconut source)

    cases = [  #178 (line in Coconut source)
        ("abc", ("abc", "")),  #179 (line in Coconut source)
        ("cab", ("abc", "")),  #180 (line in Coconut source)
        ("cba", ("abc", "")),  #181 (line in Coconut source)
        ("aab", ("ayz", "ab")),  #182 (line in Coconut source)
        ("bba", ("xbz", "ba")),  #183 (line in Coconut source)
        ("cac", ("ayc", "c")),  #184 (line in Coconut source)
        ("q", ("xyz", "q")),  #185 (line in Coconut source)
        ("", ("xyz", ""))]  #186 (line in Coconut source)
    assert [(s, run(runPermutation(abc), s)) for s, _ in cases] == cases  #188 (line in Coconut source)
    with_commas = intercalateEffect(char(","), abc)  #189 (line in Coconut source)
    comma_cases = [  #190 (line in Coconut source)
        ("a,c,b", ("abc", "")),  #191 (line in Coconut source)
        ("c,b,a", ("abc", "")),  #192 (line in Coconut source)
        ("aab", ("ayz", "ab")),  #193 (line in Coconut source)
        ("a,ba", ("abz", "a")),  #194 (line in Coconut source)
        (",", ("xyz", ","))]  #195 (line in Coconut source)
    assert [(s, run(with_commas, s)) for s, _ in comma_cases] == comma_cases  #197 (line in Coconut source)
    assert prs(with_commas, "a,") == err(2, (_coconut_op_U3c_U3e)((_coconut_op_U3c_U3e)(ueof, etok("b")), etok("c")))  #198 (line in Coconut source)
    assert prs(with_commas, "a,a") == err(2, (_coconut_op_U3c_U3e)((_coconut_op_U3c_U3e)(utok("a"), etok("b")), etok("c")))  #199 (line in Coconut source)
    both = liftA2((_coconut_comma_op), toPermutation(char("a")), toPermutation(char("b")))  #200 (line in Coconut source)
    assert prs(runPermutation(both), "ba") == ("a", "b")  #201 (line in Coconut source)
    assert prs(runPermutation(both), "") == err(0, (_coconut_op_U3c_U3e)(etok("a"), etok("b")))  #202 (line in Coconut source)
    assert prs(runPermutation(both), "bb") == err(1, etok("a"))  #203 (line in Coconut source)
    assert prs(intercalateEffect(char(","), both), "a") == err(1, etok(","))  #204 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_permutations)  #170 (line in Coconut source)


def test_nonempty() -> None:  #207 (line in Coconut source)
    comma = char(",")  #208 (line in Coconut source)
    assert prs(CN.some(digitChar), "12") == NonEmpty("1", ["2",])  #209 (line in Coconut source)
    assert prs(CN.sepBy1(letterChar, comma), "a,b") == NonEmpty("a", ["b",])  #210 (line in Coconut source)
    assert prs(CN.sepEndBy1(letterChar, comma), "a,b,") == NonEmpty("a", ["b",])  #211 (line in Coconut source)
    assert prs(CN.endBy1(letterChar, comma), "a,b,") == NonEmpty("a", ["b",])  #212 (line in Coconut source)
    assert prs(CN.someTill(letterChar, comma), "ab,") == NonEmpty("a", ["b",])  #213 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_nonempty)  #207 (line in Coconut source)


def test_in_other_monads() -> None:  #216 (line in Coconut source)
    """The combinators work in anything with <|>, such as STM."""  #217 (line in Coconut source)

    @do  #219 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"TVar": lambda: not TYPE_CHECKING and TVar, "int": lambda: not TYPE_CHECKING and int, "STM": lambda: not TYPE_CHECKING and STM})  #220 (line in Coconut source)
    async def countdown(var: TVar[int]) -> STM[int]:  #220 (line in Coconut source)
        n = await readTVar(var)  #221 (line in Coconut source)
        await check(n > 0)  #222 (line in Coconut source)
        await writeTVar(var, n - 1)  #223 (line in Coconut source)
        return pure(n)  #224 (line in Coconut source)


    @do  #226 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"IO": lambda: not TYPE_CHECKING and IO, "T": lambda: not TYPE_CHECKING and T})  #227 (line in Coconut source)
    async def counts() -> IO[T.Any]:  #227 (line in Coconut source)
        var = await newTVarIO(5)  #228 (line in Coconut source)
        pair = await atomically(C.count(2, countdown(var)))  #229 (line in Coconut source)
        some_more = await atomically(C.count_(1, 2, countdown(var)))  #230 (line in Coconut source)
        everything = await atomically(C.many(countdown(var)))  #231 (line in Coconut source)
        nothing_left = await atomically(C.option(0, countdown(var)))  #232 (line in Coconut source)
        return pure((pair, some_more, everything, nothing_left))  #233 (line in Coconut source)


    assert unIO(counts()) == ([5, 4], [3, 2], [1,], 0)  #235 (line in Coconut source)
    assert C.choice([nothing, Just(1), Just(2)]) == Just(1)  #236 (line in Coconut source)
    assert C.eitherP(nothing, Just(1)) == Just(Right(1))  #237 (line in Coconut source)
    assert C.count(2, Just(1)) == Just([1, 1])  #238 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_in_other_monads)  #216 (line in Coconut source)
