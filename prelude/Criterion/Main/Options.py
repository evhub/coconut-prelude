#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x751093ad

# Compiled with Coconut version 3.4.0-post_dev142
# This file was compiled from ../../../prelude-source/Criterion/Main/Options.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Criterion.Main.Options: what a program of benchmarks can be asked to do.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev142', '39', True)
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
            # (pickling what the header defines needs the name that other processes can import it by)
            _coconut_module_name = ".".join((__name__ if "__path__" in globals() else __name__.rpartition(".")[0]).split(".")[:-2])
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



if TYPE_CHECKING:  #5 (line in Coconut source)
    import typing as T  #5 (line in Coconut source)
else:  #5 (line in Coconut source)
    try:  #5 (line in Coconut source)
        T = _coconut.typing  #5 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #5 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #5 (line in Coconut source)

from prelude import _coconut_op_U3c_U24_U3e  # NOQA (operators)  #7 (line in Coconut source)
from prelude import _coconut_op_U3c_U2a_U3e  # NOQA (operators)  #7 (line in Coconut source)
from prelude import _coconut_op_U3c_U7c_U3e  # NOQA (operators)  #7 (line in Coconut source)
from prelude import _coconut_op_U3c_U2a_U2a_U3e  # NOQA (operators)  #7 (line in Coconut source)
from prelude import _coconut_op_U3c_U3e  # NOQA (operators)  #7 (line in Coconut source)
from prelude.base.classes import fmap  #8 (line in Coconut source)
from prelude.base.classes import asTypeOf  #8 (line in Coconut source)
from prelude.base.classes import liftA2  #8 (line in Coconut source)
from prelude.base.classes import mempty  #8 (line in Coconut source)
from prelude.base.classes import pure  #8 (line in Coconut source)
from prelude.base.deriving import Bounded  #9 (line in Coconut source)
from prelude.base.deriving import deriving  #9 (line in Coconut source)
from prelude.base.deriving import Enum  #9 (line in Coconut source)
from prelude.base.deriving import Ord  #9 (line in Coconut source)
from prelude.base.deriving import Read  #9 (line in Coconut source)
from prelude.base.types import Either  #10 (line in Coconut source)
from prelude.base.types import Just  #10 (line in Coconut source)
from prelude.base.types import Left  #10 (line in Coconut source)
from prelude.base.types import Maybe  #10 (line in Coconut source)
from prelude.base.types import Right  #10 (line in Coconut source)
from prelude.base.types import maybe  #10 (line in Coconut source)
from prelude.Control.Applicative import many  #11 (line in Coconut source)
from prelude.Control.Applicative import optional  #11 (line in Coconut source)
from prelude.Criterion.Analysis import validateAccessors  #12 (line in Coconut source)
from prelude.Criterion.IO import critVersion  #13 (line in Coconut source)
from prelude.Criterion.Types import Config  #14 (line in Coconut source)
from prelude.Criterion.Types import Verbosity  #14 (line in Coconut source)
from prelude.Criterion.Types import measureAccessors  #14 (line in Coconut source)
from prelude.Criterion.Types import measureKeys  #14 (line in Coconut source)
from prelude.base.enum import fromEnum  #15 (line in Coconut source)
from prelude.base.enum import toEnum  #15 (line in Coconut source)
from prelude.Options.Applicative import Parser  #16 (line in Coconut source)
from prelude.Options.Applicative import ParserInfo  #16 (line in Coconut source)
from prelude.Options.Applicative import ReadM  #16 (line in Coconut source)
from prelude.Options.Applicative import auto  #16 (line in Coconut source)
from prelude.Options.Applicative import eitherReader  #16 (line in Coconut source)
from prelude.Options.Applicative import flag_  #16 (line in Coconut source)
from prelude.Options.Applicative import footerDoc  #16 (line in Coconut source)
from prelude.Options.Applicative import fullDesc  #16 (line in Coconut source)
from prelude.Options.Applicative import header  #16 (line in Coconut source)
from prelude.Options.Applicative import help  #16 (line in Coconut source)
from prelude.Options.Applicative import helper  #16 (line in Coconut source)
from prelude.Options.Applicative import info  #16 (line in Coconut source)
from prelude.Options.Applicative import long  #16 (line in Coconut source)
from prelude.Options.Applicative import metavar  #16 (line in Coconut source)
from prelude.Options.Applicative import option  #16 (line in Coconut source)
from prelude.Options.Applicative import short  #16 (line in Coconut source)
from prelude.Options.Applicative import strArgument  #16 (line in Coconut source)
from prelude.Options.Applicative import strOption  #16 (line in Coconut source)
from prelude.Options.Applicative import value  #16 (line in Coconut source)
from prelude.Options.Applicative.Help.Chunk import tabulate  #37 (line in Coconut source)
from prelude.Prettyprinter import Doc  #38 (line in Coconut source)
from prelude.Prettyprinter import pretty  #38 (line in Coconut source)
from prelude.Prettyprinter import vsep  #38 (line in Coconut source)
from prelude.Statistics.Types import mkCL  #39 (line in Coconut source)
from prelude.Text.Read import readMaybe  #40 (line in Coconut source)
from prelude.util import curried  #41 (line in Coconut source)


@deriving(Ord, Bounded, Enum, Read)  #44 (line in Coconut source)
@_coconut.class_named(_coconut_py_str('MatchType'))  #45 (line in Coconut source)
class _coconut_union_MatchType(_coconut.union_base):  #45 (line in Coconut source)
    """
    data MatchType = Prefix | Glob | Pattern | IPattern
    -- how to look for a benchmark: by the start of its name, by a pattern
    --  with wildcards, or by any part of it, whatever its case if it's
    --  IPattern
    """  #51 (line in Coconut source)
    __slots__ = ()  #45 (line in Coconut source)
    if TYPE_CHECKING:  #45 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[Prefix], _coconut.typing.Type[Glob], _coconut.typing.Type[Pattern], _coconut.typing.Type[IPattern]], ...]]'  #45 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_MatchType]]'  #45 (line in Coconut source)
    else:  #45 (line in Coconut source)
        _coconut_union_variants = ('Prefix', 'Glob', 'Pattern', 'IPattern')  #45 (line in Coconut source)
class Prefix(_coconut_union_MatchType, _coconut.collections.namedtuple("Prefix", ()), _coconut.union_variant):  #52 (line in Coconut source)
    __slots__ = ()  #52 (line in Coconut source)
    _coconut_is_data = True  #52 (line in Coconut source)
    __match_args__ = ()  #52 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #52 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #52 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #52 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #52 (line in Coconut source)
    def __eq__(self, other):  #52 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #52 (line in Coconut source)
    def __hash__(self):  #52 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #52 (line in Coconut source)
    if not TYPE_CHECKING:  #52 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #52 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #52 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #52 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #52 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #52 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #52 (line in Coconut source)

class Glob(_coconut_union_MatchType, _coconut.collections.namedtuple("Glob", ()), _coconut.union_variant):  #53 (line in Coconut source)
    __slots__ = ()  #53 (line in Coconut source)
    _coconut_is_data = True  #53 (line in Coconut source)
    __match_args__ = ()  #53 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #53 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #53 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #53 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #53 (line in Coconut source)
    def __eq__(self, other):  #53 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #53 (line in Coconut source)
    def __hash__(self):  #53 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #53 (line in Coconut source)
    if not TYPE_CHECKING:  #53 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #53 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #53 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #53 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #53 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #53 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #53 (line in Coconut source)

class Pattern(_coconut_union_MatchType, _coconut.collections.namedtuple("Pattern", ()), _coconut.union_variant):  #54 (line in Coconut source)
    __slots__ = ()  #54 (line in Coconut source)
    _coconut_is_data = True  #54 (line in Coconut source)
    __match_args__ = ()  #54 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #54 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #54 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #54 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #54 (line in Coconut source)
    def __eq__(self, other):  #54 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #54 (line in Coconut source)
    def __hash__(self):  #54 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #54 (line in Coconut source)
    if not TYPE_CHECKING:  #54 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #54 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #54 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #54 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #54 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #54 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #54 (line in Coconut source)

class IPattern(_coconut_union_MatchType, _coconut.collections.namedtuple("IPattern", ()), _coconut.union_variant):  #55 (line in Coconut source)
    __slots__ = ()  #55 (line in Coconut source)
    _coconut_is_data = True  #55 (line in Coconut source)
    __match_args__ = ()  #55 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #55 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #55 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #55 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #55 (line in Coconut source)
    def __eq__(self, other):  #55 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #55 (line in Coconut source)
    def __hash__(self):  #55 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #55 (line in Coconut source)
    if not TYPE_CHECKING:  #55 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #55 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #55 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #55 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #55 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #55 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #55 (line in Coconut source)



if TYPE_CHECKING:  #45 (line in Coconut source)
    MatchType: _coconut.typing.TypeAlias = Prefix | Glob | Pattern | IPattern  #45 (line in Coconut source)
else:  #45 (line in Coconut source)
    _coconut_union_MatchType.__union_variants__ = (Prefix, Glob, Pattern, IPattern)  #45 (line in Coconut source)
    _coconut_union_MatchType.__union__ = _coconut_union_MatchType  #45 (line in Coconut source)
    MatchType = _coconut_union_MatchType  #45 (line in Coconut source)

class _coconut_union_Mode(_coconut.union_base):  #58 (line in Coconut source)
    """
    data Mode
      = List | Version | RunIters Config Int64 MatchType [String]
      | Run Config MatchType [String]
    """  #63 (line in Coconut source)
    __slots__ = ()  #58 (line in Coconut source)
    if TYPE_CHECKING:  #58 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[List], _coconut.typing.Type[Version], _coconut.typing.Type[RunIters], _coconut.typing.Type[Run]], ...]]'  #58 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Mode]]'  #58 (line in Coconut source)
    else:  #58 (line in Coconut source)
        _coconut_union_variants = ('List', 'Version', 'RunIters', 'Run')  #58 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_Mode = _coconut.class_named(_coconut_py_str('Mode'))(_coconut_union_Mode)  #58 (line in Coconut source)
class List(_coconut_union_Mode, _coconut.collections.namedtuple("List", ()), _coconut.union_variant):  #64 (line in Coconut source)
    __slots__ = ()  #64 (line in Coconut source)
    _coconut_is_data = True  #64 (line in Coconut source)
    __match_args__ = ()  #64 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #64 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #64 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #64 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #64 (line in Coconut source)
    def __eq__(self, other):  #64 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #64 (line in Coconut source)
    def __hash__(self):  #64 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #64 (line in Coconut source)
    if not TYPE_CHECKING:  #64 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #64 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #64 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #64 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #64 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #64 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #64 (line in Coconut source)

class Version(_coconut_union_Mode, _coconut.collections.namedtuple("Version", ()), _coconut.union_variant):  #65 (line in Coconut source)
    __slots__ = ()  #65 (line in Coconut source)
    _coconut_is_data = True  #65 (line in Coconut source)
    __match_args__ = ()  #65 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #65 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #65 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #65 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #65 (line in Coconut source)
    def __eq__(self, other):  #65 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #65 (line in Coconut source)
    def __hash__(self):  #65 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #65 (line in Coconut source)
    if not TYPE_CHECKING:  #65 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #65 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #65 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #65 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #65 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #65 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #65 (line in Coconut source)

class RunIters(_coconut_union_Mode, _coconut.NamedTuple("RunIters", [("config", 'Config'), ("iters", 'int'), ("matchType", 'MatchType'), ("names", 'T.List[str]')]), _coconut.union_variant):  #66 (line in Coconut source)
    __slots__ = ()  #66 (line in Coconut source)
    _coconut_is_data = True  #66 (line in Coconut source)
    __match_args__ = ('config', 'iters', 'matchType', 'names')  #66 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #66 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #66 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #66 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #66 (line in Coconut source)
    def __eq__(self, other):  #66 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #66 (line in Coconut source)
    def __hash__(self):  #66 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #66 (line in Coconut source)
    if not TYPE_CHECKING:  #66 (line in Coconut source)
        config: Config  #66 (line in Coconut source)
        iters: int  #66 (line in Coconut source)
        matchType: MatchType  #66 (line in Coconut source)
        names: T.List[str]  #66 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #66 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #66 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #66 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #66 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #66 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (config, iters, matchType, names,) = _coconut.data_field_getters(4)  #66 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #66 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('config', 'iters', 'matchType', 'names'))  #66 (line in Coconut source)
class Run(_coconut_union_Mode, _coconut.NamedTuple("Run", [("config", 'Config'), ("matchType", 'MatchType'), ("names", 'T.List[str]')]), _coconut.union_variant):  #67 (line in Coconut source)
    __slots__ = ()  #67 (line in Coconut source)
    _coconut_is_data = True  #67 (line in Coconut source)
    __match_args__ = ('config', 'matchType', 'names')  #67 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #67 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #67 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #67 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #67 (line in Coconut source)
    def __eq__(self, other):  #67 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #67 (line in Coconut source)
    def __hash__(self):  #67 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #67 (line in Coconut source)
    if not TYPE_CHECKING:  #67 (line in Coconut source)
        config: Config  #67 (line in Coconut source)
        matchType: MatchType  #67 (line in Coconut source)
        names: T.List[str]  #67 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #67 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #67 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #67 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #67 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #67 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (config, matchType, names,) = _coconut.data_field_getters(3)  #67 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #67 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('config', 'matchType', 'names'))  #67 (line in Coconut source)


#: defaultConfig :: Config
if TYPE_CHECKING:  #58 (line in Coconut source)
    Mode: _coconut.typing.TypeAlias = List | Version | RunIters | Run  #58 (line in Coconut source)
else:  #58 (line in Coconut source)
    _coconut_union_Mode.__union_variants__ = (List, Version, RunIters, Run)  #58 (line in Coconut source)
    _coconut_union_Mode.__union__ = _coconut_union_Mode  #58 (line in Coconut source)
    Mode = _coconut_union_Mode  #58 (line in Coconut source)

defaultConfig = Config()  #71 (line in Coconut source)

#: versionInfo :: String
versionInfo = f"built with criterion {critVersion}"  #74 (line in Coconut source)


def config(defaults: Config) -> Parser[Config]:  #77 (line in Coconut source)
    """
    config :: Config -> Parser Config
    """  #80 (line in Coconut source)
    def _coconut_lambda_builder_0(_coconut_lambda_locals_0, _coconut_lambda_refs_0):  #86 (line in Coconut source)
        if TYPE_CHECKING:  #86 (line in Coconut source)
            name = parser = _coconut.typing.cast(_coconut.typing.Any, None)  #87 (line in Coconut source)
        else:  #86 (line in Coconut source)
            try: name = _coconut_lambda_locals_0['name'] if 'name' in _coconut_lambda_locals_0 else _coconut_lambda_refs_0()[0]()  #86 (line in Coconut source)
            except _coconut.NameError: pass  #86 (line in Coconut source)
            try: parser = _coconut_lambda_locals_0['parser'] if 'parser' in _coconut_lambda_locals_0 else _coconut_lambda_refs_0()[1]()  #86 (line in Coconut source)
            except _coconut.NameError: pass  #86 (line in Coconut source)
        if TYPE_CHECKING:  #86 (line in Coconut source)
            _coconut_lambda_0 = (lambda x: ({name: x}))  #87 (line in Coconut source)
        else:  #87 (line in Coconut source)
            def _coconut_lambda_0(x):  #87 (line in Coconut source)
                return {name: x}  #87 (line in Coconut source)

        return _coconut_lambda_0  #87 (line in Coconut source)
    _coconut_where_options_0 = [  #86 (line in Coconut source)
        fmap((((lambda x: ({name: x})) if TYPE_CHECKING else _coconut_lambda_builder_0(_coconut.locals(), TYPE_CHECKING or (lambda: (lambda: name, lambda: parser, ))))), parser) for name, parser in _options(defaults)]  #87 (line in Coconut source)


    @_coconut_tco  #81 (line in Coconut source)
    def _coconut_lambda_1(c: Config, changes: T.Any):  #82 (line in Coconut source)
        return _coconut_tail_call_of(c._replace)(**changes)  #82 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_1, None,  #81 (line in Coconut source)
        lambda: {"Config": lambda: Config, "T": lambda: T})  #82 (line in Coconut source)



    return reduce(  #81 (line in Coconut source)
        _coconut_partial(liftA2, _coconut_lambda_1),  #82 (line in Coconut source)
        _coconut_where_options_0, (asTypeOf)(pure(defaults), _coconut_where_options_0[0]))  #84 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(config)  #77 (line in Coconut source)


def _options(defaults: Config) -> _coconut.typing.Sequence[(_coconut.typing.Tuple[str, Parser[T.Any]])]:  #91 (line in Coconut source)
    return [("confInterval", option((fmap)(mkCL, _between(0.001, 0.999)), ((_coconut_op_U3c_U3e)((_coconut_op_U3c_U3e)((_coconut_op_U3c_U3e)((_coconut_op_U3c_U3e)(  #92 (line in Coconut source)
            long("ci"),  #93 (line in Coconut source)
            short("I")),  #94 (line in Coconut source)
            metavar("CI")),  #95 (line in Coconut source)
            value(defaults.confInterval)),  #96 (line in Coconut source)
            help("Confidence interval"))))),  #97 (line in Coconut source)
        ("timeLimit", option(_between(0.1, 86400.0), ((_coconut_op_U3c_U3e)((_coconut_op_U3c_U3e)((_coconut_op_U3c_U3e)((_coconut_op_U3c_U3e)(  #99 (line in Coconut source)
            long("time-limit"), short("L")), metavar("SECS")), value(defaults.timeLimit)),  #100 (line in Coconut source)
            help("Time limit to run a benchmark"))))),  #101 (line in Coconut source)
        ("resamples", option(_between(1, 1000000), ((_coconut_op_U3c_U3e)((_coconut_op_U3c_U3e)((_coconut_op_U3c_U3e)(  #103 (line in Coconut source)
            long("resamples"), metavar("COUNT")), value(defaults.resamples)),  #104 (line in Coconut source)
            help("Number of bootstrap resamples to perform"))))),  #105 (line in Coconut source)
        ("regressions",  #107 (line in Coconut source)
        (fmap)(lambda xs: xs or defaults.regressions,  #109 (line in Coconut source)
        many(option(eitherReader(_regression), ((_coconut_op_U3c_U3e)((_coconut_op_U3c_U3e)(  #107 (line in Coconut source)
            long("regress"), metavar("RESP:PRED..")), help("Regressions to perform"))))))), (  #108 (line in Coconut source)
            "rawDataFile",  #111 (line in Coconut source)
            _output(defaults.rawDataFile, (_coconut_op_U3c_U3e)(long("raw"), help("File to write raw data to")))), (  #112 (line in Coconut source)
            "reportFile",  #115 (line in Coconut source)
            _output(  #116 (line in Coconut source)
                defaults.reportFile, (_coconut_op_U3c_U3e)((_coconut_op_U3c_U3e)(  #117 (line in Coconut source)
                long("output"), short("o")), help("File to write report to")))), (  #118 (line in Coconut source)
            "csvFile",  #122 (line in Coconut source)
            _output(defaults.csvFile, (_coconut_op_U3c_U3e)(long("csv"), help("File to write CSV summary to")))), (  #123 (line in Coconut source)
            "jsonFile",  #126 (line in Coconut source)
            _output(  #127 (line in Coconut source)
                defaults.jsonFile, (_coconut_op_U3c_U3e)(long("json"), help("File to write JSON summary to")))), (  #128 (line in Coconut source)
            "junitFile",  #132 (line in Coconut source)
            _output(  #133 (line in Coconut source)
                defaults.junitFile, (_coconut_op_U3c_U3e)(long("junit"), help("File to write JUnit summary to")))),  #134 (line in Coconut source)
        ("verbosity",  #137 (line in Coconut source)
        (fmap)(lambda n: toEnum(n, Verbosity),  #142 (line in Coconut source)
        option(_between(0, 2), ((_coconut_op_U3c_U3e)((_coconut_op_U3c_U3e)((_coconut_op_U3c_U3e)((_coconut_op_U3c_U3e)(  #137 (line in Coconut source)
            long("verbosity"), short("v")), metavar("LEVEL")), value(  #138 (line in Coconut source)
                fromEnum(defaults.verbosity))),  #139 (line in Coconut source)
            help("Verbosity level")))))),  #141 (line in Coconut source)
        ("template", strOption((_coconut_op_U3c_U3e)((_coconut_op_U3c_U3e)((_coconut_op_U3c_U3e)((_coconut_op_U3c_U3e)(  #143 (line in Coconut source)
            long("template"), short("t")), metavar("FILE")), value(defaults.template)),  #144 (line in Coconut source)
            help("Template to use for report"))))]  #145 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_options)  #91 (line in Coconut source)


@_coconut_tco  #150 (line in Coconut source)
def _output(default: Maybe[str], mod: T.Any) -> Parser[Maybe[str]]:  #150 (line in Coconut source)
    return _coconut_tail_call_of(optional)(strOption((_coconut_op_U3c_U3e)((_coconut_op_U3c_U3e)(mod, metavar("FILE")), maybe(mempty, value, default))))  #151 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_output)  #150 (line in Coconut source)


@_coconut_tco  #154 (line in Coconut source)
def _between(low: T.Any, high: T.Any) -> ReadM[T.Any]:  #154 (line in Coconut source)
    """A number in a range, of the same type as its ends."""  #155 (line in Coconut source)
    @_coconut_tco  #156 (line in Coconut source)
    def _coconut_where_read_0(s: str) -> Either[str, T.Any]:  #157 (line in Coconut source)
        _coconut_case_match_to_0 = readMaybe(s, type(low))  #158 (line in Coconut source)
        if not TYPE_CHECKING:  #159 (line in Coconut source)
            _coconut_match_temp_0 = _coconut_sentinel  #159 (line in Coconut source)
        _coconut_case_match_check_0 = False  # type: _coconut.bool  #159 (line in Coconut source)
        if TYPE_CHECKING:  #159 (line in Coconut source)
            _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #159 (line in Coconut source)
            _coconut_match_set_name_x = _coconut.unmatched  #159 (line in Coconut source)
            x = _coconut.unmatched  #159 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #159 (line in Coconut source)
            _coconut_match_temp_0 = _coconut_match_fields(_coconut_case_match_to_0, Just, 'Just', 1)  # type: _coconut_matched_fields  #159 (line in Coconut source)
            if _coconut_match_temp_0 is not None:  #159 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_0[0]  #159 (line in Coconut source)
                _coconut_case_match_check_0 = True  #159 (line in Coconut source)
        if _coconut_case_match_check_0:  #159 (line in Coconut source)
            x = _coconut_match_set_name_x  #159 (line in Coconut source)
        if _coconut_case_match_check_0 and not (low <= x <= high):  #159 (line in Coconut source)
            _coconut_case_match_check_0 = False  #159 (line in Coconut source)

        if _coconut_case_match_check_0 is True:  #159 (line in Coconut source)
            if TYPE_CHECKING:  #159 (line in Coconut source)
                assert low <= x <= high  #159 (line in Coconut source)
            return _coconut_tail_call_of(Right)(x)  #160 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #161 (line in Coconut source)
            if TYPE_CHECKING:  #161 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #161 (line in Coconut source)
                _coconut_match_set_name_y = _coconut.unmatched  #161 (line in Coconut source)
                y = _coconut.unmatched  #161 (line in Coconut source)
            if (not TYPE_CHECKING and _coconut_match_temp_0 is _coconut_case_match_to_0 or _coconut.isinstance(_coconut_case_match_to_0, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just))):  #161 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_fields(_coconut_case_match_to_0, Just, 'Just', 1) if TYPE_CHECKING or _coconut_match_temp_0 is not _coconut_case_match_to_0 else _coconut_case_match_to_0  # type: _coconut_matched_fields  #161 (line in Coconut source)
                if _coconut_match_temp_1 is not None:  #161 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_1[0]  #161 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #161 (line in Coconut source)
            if _coconut_case_match_check_0:  #161 (line in Coconut source)
                y = _coconut_match_set_name_y  #161 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #161 (line in Coconut source)
                return _coconut_tail_call_of(Left)(f"{y} is outside range {(low, high)}")  #162 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #163 (line in Coconut source)
            return _coconut_tail_call_of(Left)(f"{s!r} is not a number")  #164 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_where_read_0, None, lambda: {"str": lambda: str, "Either": lambda: Either, "T": lambda: T})  #157 (line in Coconut source)


    return _coconut_tail_call_of(eitherReader)(_coconut_where_read_0)  #156 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_between)  #154 (line in Coconut source)


@_coconut_tco  #167 (line in Coconut source)
def _regression(s: str) -> Either[str, (_coconut.typing.Tuple[T.List[str], str])]:  #167 (line in Coconut source)
    """RESPONDER:PREDICTOR,PREDICTOR"""  #168 (line in Coconut source)
    responder, _, rest = s.partition(":")  #169 (line in Coconut source)
    predictors = rest.replace(",", " ").split()  #170 (line in Coconut source)
    if not responder:  #172 (line in Coconut source)
        return _coconut_tail_call_of(Left)("no responder specified")  #172 (line in Coconut source)
    if not rest:  #174 (line in Coconut source)
        return _coconut_tail_call_of(Left)(  #172 (line in Coconut source)
                "no predictors specified")  #173 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(  #175 (line in Coconut source)
            const((predictors, responder.strip())),  #176 (line in Coconut source)
        validateAccessors(  #175 (line in Coconut source)
            predictors, responder.strip()))  #176 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_regression)  #167 (line in Coconut source)


@_coconut_tco  #181 (line in Coconut source)
def _match_type(s: str) -> Either[str, MatchType]:  #181 (line in Coconut source)
    _coconut_case_match_to_1 = [t for name, t in _match_types if name.startswith(s.lower())]  #182 (line in Coconut source)
    _coconut_case_match_check_1 = False  # type: _coconut.bool  #183 (line in Coconut source)
    if TYPE_CHECKING:  #183 (line in Coconut source)
        _coconut_match_set_name_found = _coconut.unmatched  #183 (line in Coconut source)
        found = _coconut.unmatched  #183 (line in Coconut source)
    if (not TYPE_CHECKING and _coconut_type(_coconut_case_match_to_1) in _coconut_iterable_types or _coconut.isinstance(_coconut_case_match_to_1, _coconut.abc.Iterable) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_1, "ndim", 1) != 0)):  #183 (line in Coconut source)
        _coconut_match_temp_2 = _coconut.tuple(_coconut.itertools.islice(_coconut_case_match_to_1, 1))  #183 (line in Coconut source)
        if _coconut.len(_coconut_match_temp_2) >= 1:  #183 (line in Coconut source)
            _coconut_match_set_name_found = _coconut_match_temp_2[0]  #183 (line in Coconut source)
            _coconut_case_match_check_1 = True  #183 (line in Coconut source)
    if _coconut_case_match_check_1:  #183 (line in Coconut source)
        found = _coconut_match_set_name_found  #183 (line in Coconut source)
    if _coconut_case_match_check_1 is True:  #183 (line in Coconut source)
        return _coconut_tail_call_of(Right)(found)  #184 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #185 (line in Coconut source)
        return _coconut_tail_call_of(Left)(  #186 (line in Coconut source)
            f'{s!r} is not a known match type. Try "prefix", "pattern", "ipattern" or "glob".')  #187 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_match_type)  #181 (line in Coconut source)


_match_types: _coconut.typing.Sequence[(_coconut.typing.Tuple[str, MatchType])] = [  #191 (line in Coconut source)
    ("pfx", Prefix()),  #192 (line in Coconut source)
    ("prefix", Prefix()),  #193 (line in Coconut source)
    ("glob", Glob()),  #194 (line in Coconut source)
    ("pattern", Pattern()),  #195 (line in Coconut source)
    ("ipattern", IPattern())]  #196 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #191 (line in Coconut source)


@_coconut_tco  #200 (line in Coconut source)
def parseWith(defaults: Config) -> Parser[Mode]:  #200 (line in Coconut source)
    """
    parseWith :: Config -> Parser Mode
    """  #203 (line in Coconut source)
    @_coconut_tco  #204 (line in Coconut source)
    def _coconut_where_mode_0(c: Config,  #225 (line in Coconut source)
        iters: Maybe[int],  #226 (line in Coconut source)
        match_type: MatchType,  #227 (line in Coconut source)
        names: T.List[str]  #228 (line in Coconut source)
        ) -> Mode:  #229 (line in Coconut source)
        return _coconut_tail_call_of(maybe)(  #230 (line in Coconut source)
            Run(c, match_type, names), lambda n: RunIters(c, n, match_type, names), iters)  #231 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_where_mode_0, None,  #224 (line in Coconut source)
        lambda: {"Config": lambda: Config,  #225 (line in Coconut source)
        "Maybe": lambda: Maybe, "int": lambda: int,  #226 (line in Coconut source)
        "MatchType": lambda: MatchType,  #227 (line in Coconut source)
        "T": lambda: T, "str": lambda: str,  #228 (line in Coconut source)
        "Mode": lambda: Mode})  #229 (line in Coconut source)


    @_coconut_tco  #234 (line in Coconut source)
    def _coconut_where_flag_true_0(name: str, description: str, mod: T.Any) -> Parser[T.Any]:  #234 (line in Coconut source)
        return _coconut_tail_call_of(flag_)((), (_coconut_op_U3c_U3e)((_coconut_op_U3c_U3e)(long(name), mod), help(description)))  #235 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_where_flag_true_0, None, lambda: {"str": lambda: str, "T": lambda: T, "Parser": lambda: Parser})  #234 (line in Coconut source)


    return _coconut_tail_call_of((_coconut_op_U3c_U7c_U3e))((_coconut_op_U3c_U7c_U3e)(((_coconut_op_U3c_U2a_U3e)((_coconut_op_U3c_U2a_U3e)((_coconut_op_U3c_U2a_U3e)((_coconut_op_U3c_U24_U3e)(  #204 (line in Coconut source)
            curried(_coconut_where_mode_0), config(defaults)),  #206 (line in Coconut source)
            optional(option(auto, ((_coconut_op_U3c_U3e)((_coconut_op_U3c_U3e)((_coconut_op_U3c_U3e)(  #207 (line in Coconut source)
                long("iters"),  #208 (line in Coconut source)
                short("n")),  #209 (line in Coconut source)
                metavar("ITERS")),  #210 (line in Coconut source)
                help("Run benchmarks, don't analyse")))))),  #211 (line in Coconut source)
            option(eitherReader(_match_type), ((_coconut_op_U3c_U3e)((_coconut_op_U3c_U3e)((_coconut_op_U3c_U3e)((_coconut_op_U3c_U3e)(  #213 (line in Coconut source)
                long("match"), short("m")), metavar("MATCH")), value(Prefix())),  #214 (line in Coconut source)
                help(  #215 (line in Coconut source)
                    'How to match benchmark names ("prefix", "glob", "pattern", or "ipattern")'))))),  #216 (line in Coconut source)
            many(strArgument(metavar("NAME..."))))),  #219 (line in Coconut source)
        fmap(const(List()), _coconut_where_flag_true_0("list", "List benchmarks", short("l")))),  #221 (line in Coconut source)
        fmap(const(Version()), _coconut_where_flag_true_0("version", "Show version info", mempty)))  #222 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseWith)  #200 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #238 (line in Coconut source)

@_coconut_tco  #241 (line in Coconut source)
def describeWith(parser: Parser[_coconut_typevar_A_0]) -> ParserInfo[_coconut_typevar_A_0]:  #238 (line in Coconut source)
    """
    describeWith :: Parser a -> ParserInfo a
    """  #241 (line in Coconut source)
    return _coconut_tail_call_of(info)((_coconut_op_U3c_U2a_U2a_U3e)(parser, helper), ((_coconut_op_U3c_U3e)((_coconut_op_U3c_U3e)(  #242 (line in Coconut source)
        header(f"Microbenchmark suite - {versionInfo}"),  #243 (line in Coconut source)
        fullDesc),  #244 (line in Coconut source)
        footerDoc(Just(_regression_help)))))  #245 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(describeWith)  #238 (line in Coconut source)


@_coconut_tco  #249 (line in Coconut source)
def describe(defaults: Config) -> ParserInfo[Mode]:  #249 (line in Coconut source)
    """
    describe :: Config -> ParserInfo Mode
    """  #252 (line in Coconut source)
    return _coconut_tail_call_of(describeWith)(parseWith(defaults))  #253 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(describe)  #249 (line in Coconut source)


_regression_help: Doc = vsep([  #256 (line in Coconut source)
    pretty("Regression metrics (for use with --regress):"),  #257 (line in Coconut source)
    *tabulate(  #258 (line in Coconut source)
        24, [(pretty(name), pretty(measureAccessors[name][1])) for name in measureKeys]  #259 (line in Coconut source)
    ).unChunk])  #260 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #256 (line in Coconut source)


__all__ = [  #264 (line in Coconut source)
    "MatchType",  #265 (line in Coconut source)
    "Mode",  #266 (line in Coconut source)
    "defaultConfig",  #267 (line in Coconut source)
    "versionInfo",  #268 (line in Coconut source)
    "config",  #269 (line in Coconut source)
    "parseWith",  #270 (line in Coconut source)
    "describeWith",  #271 (line in Coconut source)
    "describe",  #272 (line in Coconut source)
    "Prefix",  #273 (line in Coconut source)
    "Glob",  #274 (line in Coconut source)
    "Pattern",  #275 (line in Coconut source)
    "IPattern",  #276 (line in Coconut source)
    "List",  #277 (line in Coconut source)
    "Version",  #278 (line in Coconut source)
    "RunIters",  #279 (line in Coconut source)
    "Run"]  #280 (line in Coconut source)
