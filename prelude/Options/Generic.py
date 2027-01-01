#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xd79ef02f

# Compiled with Coconut version 3.4.0-post_dev142
# This file was compiled from ../../prelude-source/Options/Generic.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Options.Generic (the optparse-generic package): a command line from a type.

    from prelude.Options.Generic import getRecord, Help, Short

    data Greet(
        name: T.Annotated[str, Help("Who to greet"), Short("n")],
        times: int = 1,
        loudly: bool = False,
        also: T.List[str] = [],
    )

    @do
    async def main() -> IO[Unit]:
        greet = await getRecord(Greet, "Greets someone")
        ...

    $ greet --name Ada --times 3 --loudly --also Alan --also Alonzo

A field is an option with its name (without any underscores at the end, so that
import_ is --import), and a Positional() one is an argument. Its default is its
own, or a Default("..."), to read as if it had been given. Haskell's types for
these change what's in the fields, so that they have to be unwrapped, but
T.Annotated doesn't.

Several types are special: a bool is a switch, a Maybe (or a str?) can be left
out, a list can be given any number of times (a NonEmpty at least once), and the
values of a Sum, Product, Any, All, First, or Last are put together.
A union's constructors are commands, called what they are but in lowercase, and
a tuple is of arguments. A field can be another record too, whose options are
then among the others, so that several commands can have some in common.

To make a type of your own readable, define __readField__, a static method that
gives a ReadM (and maybe __metavar__, which gives a str); or define
__parseRecord__, a static method that gives a whole Parser.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev142', '39', True)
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



import collections.abc as _abc  #38 (line in Coconut source)
import dataclasses as _dataclasses  #39 (line in Coconut source)
if TYPE_CHECKING:  #40 (line in Coconut source)
    import typing as T  #40 (line in Coconut source)
else:  #40 (line in Coconut source)
    try:  #40 (line in Coconut source)
        T = _coconut.typing  #40 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #40 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #40 (line in Coconut source)

from prelude.base.classes import asTypeOf  #42 (line in Coconut source)
from prelude.base.classes import fmap  #42 (line in Coconut source)
from prelude.base.classes import bind  #42 (line in Coconut source)
from prelude.base.classes import pure  #42 (line in Coconut source)
from prelude.base.operators import _coconut_op_U3c_U3e  #43 (line in Coconut source)
from prelude.base.operators import _coconut_op_U3c_U7c_U3e  #43 (line in Coconut source)
from prelude.base.operators import _coconut_op_U3c_U2a_U3e  #43 (line in Coconut source)
from prelude.base.deriving import constructors_of  #44 (line in Coconut source)
from prelude.base.enum import maxBound  #45 (line in Coconut source)
from prelude.base.enum import minBound  #45 (line in Coconut source)
from prelude.base.foldable import sequenceA  #46 (line in Coconut source)
from prelude.base.instances import defines  #47 (line in Coconut source)
from prelude.base.instances import method  #47 (line in Coconut source)
from prelude.base.io import IO  #48 (line in Coconut source)
from prelude.base.newtype import Wrapper  #49 (line in Coconut source)
from prelude.base.show import show  #50 (line in Coconut source)
from prelude.base.types import Either  #51 (line in Coconut source)
from prelude.base.types import Just  #51 (line in Coconut source)
from prelude.base.types import Maybe  #51 (line in Coconut source)
from prelude.base.types import Unit  #51 (line in Coconut source)
from prelude.base.types import either  #51 (line in Coconut source)
from prelude.base.types import maybe  #51 (line in Coconut source)
from prelude.base.types import nothing  #51 (line in Coconut source)
from prelude.Control.Applicative import many  #52 (line in Coconut source)
from prelude.Control.Applicative import optional  #52 (line in Coconut source)
from prelude.Control.Applicative import some  #52 (line in Coconut source)
from prelude.Data.Int import FixedInt  #53 (line in Coconut source)
from prelude.Data.List.NonEmpty import NonEmpty  #54 (line in Coconut source)
from prelude.Data.List.NonEmpty import fromList  #54 (line in Coconut source)
from prelude.Data.Monoid import All  #55 (line in Coconut source)
from prelude.Data.Monoid import Any  #55 (line in Coconut source)
from prelude.Data.Monoid import First  #55 (line in Coconut source)
from prelude.Data.Monoid import Last  #55 (line in Coconut source)
from prelude.Data.Monoid import Product  #55 (line in Coconut source)
from prelude.Data.Monoid import Sum  #55 (line in Coconut source)
from prelude.Data.Time.Format.ISO8601 import _iso_formats  #56 (line in Coconut source)
from prelude.Data.Time.Format.ISO8601 import iso8601ParseM  #56 (line in Coconut source)
from prelude.Numeric.Natural import Natural  #57 (line in Coconut source)
from prelude.Options.Applicative.Builder import Mod  #58 (line in Coconut source)
from prelude.Options.Applicative.Builder import argument  #58 (line in Coconut source)
from prelude.Options.Applicative.Builder import command  #58 (line in Coconut source)
from prelude.Options.Applicative.Builder import completeWith  #58 (line in Coconut source)
from prelude.Options.Applicative.Builder import flag  #58 (line in Coconut source)
from prelude.Options.Applicative.Builder import header  #58 (line in Coconut source)
from prelude.Options.Applicative.Builder import help  #58 (line in Coconut source)
from prelude.Options.Applicative.Builder import idm  #58 (line in Coconut source)
from prelude.Options.Applicative.Builder import info  #58 (line in Coconut source)
from prelude.Options.Applicative.Builder import long  #58 (line in Coconut source)
from prelude.Options.Applicative.Builder import maybeReader  #58 (line in Coconut source)
from prelude.Options.Applicative.Builder import metavar  #58 (line in Coconut source)
from prelude.Options.Applicative.Builder import multiSuffix  #58 (line in Coconut source)
from prelude.Options.Applicative.Builder import option  #58 (line in Coconut source)
from prelude.Options.Applicative.Builder import prefs  #58 (line in Coconut source)
from prelude.Options.Applicative.Builder import short  #58 (line in Coconut source)
from prelude.Options.Applicative.Builder import showDefaultWith  #58 (line in Coconut source)
from prelude.Options.Applicative.Builder import str_  #58 (line in Coconut source)
from prelude.Options.Applicative.Builder import subparser  #58 (line in Coconut source)
from prelude.Options.Applicative.Builder import value  #58 (line in Coconut source)
from prelude.Options.Applicative.Extra import customExecParser  #80 (line in Coconut source)
from prelude.Options.Applicative.Extra import execParserPure  #80 (line in Coconut source)
from prelude.Options.Applicative.Extra import getParseResult  #80 (line in Coconut source)
from prelude.Options.Applicative.Extra import handleParseResult  #80 (line in Coconut source)
from prelude.Options.Applicative.Extra import helper  #80 (line in Coconut source)
from prelude.Options.Applicative.Extra import parserFailure  #80 (line in Coconut source)
from prelude.Options.Applicative.Types import Failure  #88 (line in Coconut source)
from prelude.Options.Applicative.Types import Parser  #88 (line in Coconut source)
from prelude.Options.Applicative.Types import ParserInfo  #88 (line in Coconut source)
from prelude.Options.Applicative.Types import ReadM  #88 (line in Coconut source)
from prelude.Options.Applicative.Types import ShowHelpText  #88 (line in Coconut source)
from prelude.Options.Applicative.Types import readerError  #88 (line in Coconut source)
from prelude.Text.Read import readMaybe  #91 (line in Coconut source)
from prelude.typevars import TypeForm  #92 (line in Coconut source)
from prelude.util import _union_of  #93 (line in Coconut source)
from prelude.util import _union_variants  #93 (line in Coconut source)
from prelude.util import field_defaults  #93 (line in Coconut source)
from prelude.util import field_types  #93 (line in Coconut source)
from prelude.util import type_parts  #93 (line in Coconut source)
from prelude.util import unalias  #93 (line in Coconut source)


# What can be in a field's annotation:


class Help(_coconut.NamedTuple("Help", [("text", 'str')])):  #101 (line in Coconut source)
    """
    type (<?>) field (help :: Symbol)
    -- T.Annotated[int, Help("How many")] is Int <?> "How many"
    """  #105 (line in Coconut source)


    __slots__ = ()  #101 (line in Coconut source)
    _coconut_is_data = True  #101 (line in Coconut source)
    __match_args__ = ('text',)  #101 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #101 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #101 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #101 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #101 (line in Coconut source)
    def __eq__(self, other):  #101 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #101 (line in Coconut source)
    def __hash__(self):  #101 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #101 (line in Coconut source)
    if not TYPE_CHECKING:  #101 (line in Coconut source)
        text: str  #101 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #101 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #101 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #101 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #101 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #101 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (text,) = _coconut.data_field_getters(1)  #101 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #101 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('text',))  #101 (line in Coconut source)

class Default(_coconut.NamedTuple("Default", [("text", 'str')])):  #108 (line in Coconut source)
    """
    type (<!>) field (value :: Symbol)
    -- a default, as it would be given; it can also be the field's own
    """  #112 (line in Coconut source)


    __slots__ = ()  #108 (line in Coconut source)
    _coconut_is_data = True  #108 (line in Coconut source)
    __match_args__ = ('text',)  #108 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #108 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #108 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #108 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #108 (line in Coconut source)
    def __eq__(self, other):  #108 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #108 (line in Coconut source)
    def __hash__(self):  #108 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #108 (line in Coconut source)
    if not TYPE_CHECKING:  #108 (line in Coconut source)
        text: str  #108 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #108 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #108 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #108 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #108 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #108 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (text,) = _coconut.data_field_getters(1)  #108 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #108 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('text',))  #108 (line in Coconut source)

class Short(_coconut.NamedTuple("Short", [("name", 'str')])):  #115 (line in Coconut source)
    """
    type (<#>) field (value :: Symbol)
    -- an option's short name, a single character
    """  #119 (line in Coconut source)


    __slots__ = ()  #115 (line in Coconut source)
    _coconut_is_data = True  #115 (line in Coconut source)
    __match_args__ = ('name',)  #115 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #115 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #115 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #115 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #115 (line in Coconut source)
    def __eq__(self, other):  #115 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #115 (line in Coconut source)
    def __hash__(self):  #115 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #115 (line in Coconut source)
    if not TYPE_CHECKING:  #115 (line in Coconut source)
        name: str  #115 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #115 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #115 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #115 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #115 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #115 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (name,) = _coconut.data_field_getters(1)  #115 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #115 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('name',))  #115 (line in Coconut source)

class Positional(_coconut.collections.namedtuple("Positional", ())):  #122 (line in Coconut source)
    """
    -- for a field that's an argument, rather than an option, which in Haskell
    --  is one without a name
    """  #126 (line in Coconut source)


    __slots__ = ()  #122 (line in Coconut source)
    _coconut_is_data = True  #122 (line in Coconut source)
    __match_args__ = ()  #122 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #122 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #122 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #122 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #122 (line in Coconut source)
    def __eq__(self, other):  #122 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #122 (line in Coconut source)
    def __hash__(self):  #122 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #122 (line in Coconut source)
    if not TYPE_CHECKING:  #122 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #122 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #122 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #122 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #122 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #122 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #122 (line in Coconut source)

class Modifiers(_coconut.NamedTuple("Modifiers", [("fieldNameModifier", '_coconut.typing.Callable[[str], str]'), ("constructorNameModifier", '_coconut.typing.Callable[[str], str]'), ("shortNameModifier", '_coconut.typing.Callable[[str], Maybe[str]]')])):  #129 (line in Coconut source)
    """
    data Modifiers = Modifiers
        { fieldNameModifier :: String -> String
        , constructorNameModifier :: String -> String
        , shortNameModifier :: String -> Maybe Char }
    -- how to name things
    """  #140 (line in Coconut source)


    __slots__ = ()  #129 (line in Coconut source)
    _coconut_is_data = True  #129 (line in Coconut source)
    __match_args__ = ('fieldNameModifier', 'constructorNameModifier', 'shortNameModifier')  #129 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #129 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #129 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #129 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #129 (line in Coconut source)
    def __eq__(self, other):  #129 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #129 (line in Coconut source)
    def __hash__(self):  #129 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #129 (line in Coconut source)
    if not TYPE_CHECKING:  #129 (line in Coconut source)
        fieldNameModifier: _coconut.typing.Callable[[str], str]  #129 (line in Coconut source)
        constructorNameModifier: _coconut.typing.Callable[[str], str]  #129 (line in Coconut source)
        shortNameModifier: _coconut.typing.Callable[[str], Maybe[str]]  #129 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #129 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #129 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #129 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #129 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #129 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (fieldNameModifier, constructorNameModifier, shortNameModifier,) = _coconut.data_field_getters(3)  #129 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #129 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('fieldNameModifier', 'constructorNameModifier', 'shortNameModifier'))  #129 (line in Coconut source)

def _without_end(name: str) -> str:  #143 (line in Coconut source)
    return name.rstrip("_") or name  #143 (line in Coconut source)


#: defaultModifiers :: Modifiers
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_without_end)  #143 (line in Coconut source)


defaultModifiers = Modifiers(_without_end, ((lambda _coconut_obj: _coconut_obj.lower()) if TYPE_CHECKING else _coconut.operator.methodcaller("lower")), const(nothing))  #147 (line in Coconut source)


@_coconut_tco  #150 (line in Coconut source)
def _lisp_case(name: str) -> str:  #150 (line in Coconut source)
    return _coconut_tail_call_of("".join(  #151 (line in Coconut source)
        ["-" + c.lower() if c.isupper() else "-" if c == "_" else c  #152 (line in Coconut source)
        for c in name.strip("_")]  #153 (line in Coconut source)
        ).lstrip)("-")  #154 (line in Coconut source)


#: lispCaseModifiers :: Modifiers
#: -- dryRun and dry_run are both dry-run
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_lisp_case)  #150 (line in Coconut source)


lispCaseModifiers = Modifiers(_lisp_case, _lisp_case, const(nothing))  #159 (line in Coconut source)


@_coconut_tco  #162 (line in Coconut source)
def firstLetter(name: str) -> Maybe[str]:  #162 (line in Coconut source)
    """
    firstLetter :: String -> Maybe Char
    -- for shortNameModifier
    """  #166 (line in Coconut source)
    if name:  #167 (line in Coconut source)
        return _coconut_tail_call_of(Just)(name[0])  #167 (line in Coconut source)
    return nothing  #167 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(firstLetter)  #162 (line in Coconut source)


class _Field(_coconut.NamedTuple("_Field", [("tp", 'T.Any'), ("label", '_coconut.typing.Optional[str]'), ("short_name", '_coconut.typing.Optional[str]'), ("help_text", '_coconut.typing.Optional[str]'), ("default", 'Maybe[T.Any]'), ("given", '_coconut.typing.Optional[str]'), ("mods", 'Modifiers'), ("inside", 'T.Tuple[T.Any, ...]')])):  #170 (line in Coconut source)
    """What's known about a field: its default can also be given as it would be on the command line."""  #180 (line in Coconut source)


    __slots__ = ()  #170 (line in Coconut source)
    _coconut_is_data = True  #170 (line in Coconut source)
    __match_args__ = ('tp', 'label', 'short_name', 'help_text', 'default', 'given', 'mods', 'inside')  #170 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #170 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #170 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #170 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #170 (line in Coconut source)
    def __eq__(self, other):  #170 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #170 (line in Coconut source)
    def __hash__(self):  #170 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #170 (line in Coconut source)
    if not TYPE_CHECKING:  #170 (line in Coconut source)
        tp: T.Any  #170 (line in Coconut source)
        label: _coconut.typing.Optional[str]  #170 (line in Coconut source)
        short_name: _coconut.typing.Optional[str]  #170 (line in Coconut source)
        help_text: _coconut.typing.Optional[str]  #170 (line in Coconut source)
        default: Maybe[T.Any]  #170 (line in Coconut source)
        given: _coconut.typing.Optional[str]  #170 (line in Coconut source)
        mods: Modifiers  #170 (line in Coconut source)
        inside: T.Tuple[T.Any, ...]  #170 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #170 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #170 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #170 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #170 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #170 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (tp, label, short_name, help_text, default, given, mods, inside,) = _coconut.data_field_getters(8)  #170 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #170 (line in Coconut source)
    def __new__(cls,  #170 (line in Coconut source)
        tp: T.Any,  #171 (line in Coconut source)
        label: _coconut.typing.Optional[str],  #172 (line in Coconut source)
        short_name: _coconut.typing.Optional[str]=None,  #173 (line in Coconut source)
        help_text: _coconut.typing.Optional[str]=None,  #174 (line in Coconut source)
        default: Maybe[T.Any]=nothing,  #175 (line in Coconut source)
        given: _coconut.typing.Optional[str]=None,  #176 (line in Coconut source)
        mods: Modifiers=defaultModifiers,  #177 (line in Coconut source)
        inside: T.Tuple[T.Any, ...]=()):  #178 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (tp, label, short_name, help_text, default, given, mods, inside))  #170 (line in Coconut source)
    if not TYPE_CHECKING:  #170 (line in Coconut source)
        _coconut_data_defaults = {2: __new__.__defaults__[0], 3: __new__.__defaults__[1], 4: __new__.__defaults__[2], 5: __new__.__defaults__[3], 6: __new__.__defaults__[4], 7: __new__.__defaults__[5]}  #170 (line in Coconut source)
        _field_defaults = {"short_name": __new__.__defaults__[0], "help_text": __new__.__defaults__[1], "default": __new__.__defaults__[2], "given": __new__.__defaults__[3], "mods": __new__.__defaults__[4], "inside": __new__.__defaults__[5]}  #170 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('tp', 'label', 'short_name', 'help_text', 'default', 'given', 'mods', 'inside'))  #170 (line in Coconut source)

if TYPE_CHECKING:  #183 (line in Coconut source)
    @_coconut_tco  #183 (line in Coconut source)
    def _annotated(field: _Field, ann: T.Any) -> _Field:  #183 (line in Coconut source)
        """A field with what an annotation says."""  #183 (line in Coconut source)

        if _coconut.isinstance(ann, Help):  #186 (line in Coconut source)
            _coconut_case_text_0 = ann.text  #186 (line in Coconut source)
            return field._replace(help_text=_coconut_case_text_0)  #186 (line in Coconut source)
        if _coconut.isinstance(ann, Default):  #187 (line in Coconut source)
            _coconut_case_text_1 = ann.text  #187 (line in Coconut source)
            return field._replace(given=_coconut_case_text_1)  #187 (line in Coconut source)
        if _coconut.isinstance(ann, Short):  #188 (line in Coconut source)
            name = ann.name  #188 (line in Coconut source)
            return field._replace(short_name=name[:1])  #188 (line in Coconut source)
        if _coconut.isinstance(ann, Positional):  #189 (line in Coconut source)
            return field._replace(label=None)  #189 (line in Coconut source)
        return field  #190 (line in Coconut source)


else:  #183 (line in Coconut source)
    @_coconut_tco  #183 (line in Coconut source)
    @_coconut_match_params('2 field, ann', {"field": '_Field', "ann": 'T.Any', "return": '_Field'})  #183 (line in Coconut source)
    def _annotated(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #183 (line in Coconut source)
        """A field with what an annotation says."""  #183 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #183 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #183 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #183 (line in Coconut source)
        if not _coconut_match_check_0:  #186 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("field" not in _coconut_match_kwargs):  #186 (line in Coconut source)
                _coconut_match_set_name_field = _coconut_match_args[0]  #186 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[1]  #186 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, Help):  #186 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_temp_0 if _coconut_type(_coconut_match_temp_0) is Help and _coconut.len(_coconut_match_temp_0) == 1 else _coconut_match_data_fields(_coconut_match_temp_0, Help, 'Help', 1)  #186 (line in Coconut source)
                    if _coconut_match_temp_1 is not None:  #186 (line in Coconut source)
                        _coconut_match_set_name_text = _coconut_match_temp_1[0]  #186 (line in Coconut source)
                        if not _coconut_match_kwargs:  #186 (line in Coconut source)
                            _coconut_match_check_0 = True  #186 (line in Coconut source)
            if _coconut_match_check_0:  #186 (line in Coconut source)
                field = _coconut_match_set_name_field  #186 (line in Coconut source)
                text = _coconut_match_set_name_text  #186 (line in Coconut source)

                return _coconut_tail_call_of(field._replace)(help_text=text)  #186 (line in Coconut source)

        if not _coconut_match_check_0:  #187 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("field" not in _coconut_match_kwargs):  #187 (line in Coconut source)
                _coconut_match_set_name_field = _coconut_match_args[0]  #187 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[1]  #187 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_2, Default):  #187 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_temp_2 if _coconut_type(_coconut_match_temp_2) is Default and _coconut.len(_coconut_match_temp_2) == 1 else _coconut_match_data_fields(_coconut_match_temp_2, Default, 'Default', 1)  #187 (line in Coconut source)
                    if _coconut_match_temp_3 is not None:  #187 (line in Coconut source)
                        _coconut_match_set_name_text = _coconut_match_temp_3[0]  #187 (line in Coconut source)
                        if not _coconut_match_kwargs:  #187 (line in Coconut source)
                            _coconut_match_check_0 = True  #187 (line in Coconut source)
            if _coconut_match_check_0:  #187 (line in Coconut source)
                field = _coconut_match_set_name_field  #187 (line in Coconut source)
                text = _coconut_match_set_name_text  #187 (line in Coconut source)

                return _coconut_tail_call_of(field._replace)(given=text)  #187 (line in Coconut source)

        if not _coconut_match_check_0:  #188 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("field" not in _coconut_match_kwargs):  #188 (line in Coconut source)
                _coconut_match_set_name_field = _coconut_match_args[0]  #188 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[1]  #188 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_4, Short):  #188 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_temp_4 if _coconut_type(_coconut_match_temp_4) is Short and _coconut.len(_coconut_match_temp_4) == 1 else _coconut_match_data_fields(_coconut_match_temp_4, Short, 'Short', 1)  #188 (line in Coconut source)
                    if _coconut_match_temp_5 is not None:  #188 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_5[0]  #188 (line in Coconut source)
                        if not _coconut_match_kwargs:  #188 (line in Coconut source)
                            _coconut_match_check_0 = True  #188 (line in Coconut source)
            if _coconut_match_check_0:  #188 (line in Coconut source)
                field = _coconut_match_set_name_field  #188 (line in Coconut source)
                name = _coconut_match_set_name_name  #188 (line in Coconut source)

                return _coconut_tail_call_of(field._replace)(short_name=name[:1])  #188 (line in Coconut source)

        if not _coconut_match_check_0:  #189 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("field" not in _coconut_match_kwargs):  #189 (line in Coconut source)
                _coconut_match_set_name_field = _coconut_match_args[0]  #189 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[1]  #189 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_6, Positional):  #189 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_temp_6 if _coconut_type(_coconut_match_temp_6) is Positional and _coconut.len(_coconut_match_temp_6) == 0 else _coconut_match_data_fields(_coconut_match_temp_6, Positional, 'Positional', 0)  #189 (line in Coconut source)
                    if _coconut_match_temp_7 is not None:  #189 (line in Coconut source)
                        if not _coconut_match_kwargs:  #189 (line in Coconut source)
                            _coconut_match_check_0 = True  #189 (line in Coconut source)
            if _coconut_match_check_0:  #189 (line in Coconut source)
                field = _coconut_match_set_name_field  #189 (line in Coconut source)

                return _coconut_tail_call_of(field._replace)(label=None)  #189 (line in Coconut source)

        if not _coconut_match_check_0:  #190 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("field" not in _coconut_match_kwargs):  #190 (line in Coconut source)
                _coconut_match_set_name_field = _coconut_match_args[0]  #190 (line in Coconut source)
                if not _coconut_match_kwargs:  #190 (line in Coconut source)
                    _coconut_match_check_0 = True  #190 (line in Coconut source)
            if _coconut_match_check_0:  #190 (line in Coconut source)
                field = _coconut_match_set_name_field  #190 (line in Coconut source)

                return field  #190 (line in Coconut source)



        if _coconut_match_check_0 is False:  #183 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _annotated', _coconut_match_args, _coconut_match_kwargs)  #183 (line in Coconut source)




@_coconut_tco  #193 (line in Coconut source)
def _resolved(field: _Field) -> _Field:  #193 (line in Coconut source)
    """A field whose type has no annotations left."""  #194 (line in Coconut source)
    while True:  #193 (line in Coconut source)
        tp = unalias(field.tp, True)  #195 (line in Coconut source)
        if T.get_origin(tp) is T.Annotated:  #198 (line in Coconut source)
            try:  #197 (line in Coconut source)
                _coconut_tre_check_0 = _resolved is _coconut_recursive_func_0  #197 (line in Coconut source)
            except _coconut.NameError:  #197 (line in Coconut source)
                _coconut_tre_check_0 = False  #197 (line in Coconut source)
            if not TYPE_CHECKING and _coconut_tre_check_0:  #197 (line in Coconut source)
                (field,) = (reduce(_annotated, tp.__metadata__, field._replace(tp=tp.__origin__)),)  #197 (line in Coconut source)
                continue  #197 (line in Coconut source)
            else:  #197 (line in Coconut source)
                return _coconut_tail_call_of(_resolved)(reduce(_annotated, tp.__metadata__, field._replace(tp=tp.__origin__)))  #197 (line in Coconut source)
        return _coconut_tail_call_of(field._replace)(tp=tp)  #198 (line in Coconut source)
        return None  #193 (line in Coconut source)





_coconut_recursive_func_0 = _resolved  #193 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_resolved)  #193 (line in Coconut source)


# class ParseField: what's in a single option or argument
_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #206 (line in Coconut source)

@_coconut_tco  #209 (line in Coconut source)
def readField(tp: TypeForm[_coconut_typevar_A_0]) -> ReadM[_coconut_typevar_A_0]:  #206 (line in Coconut source)
    """
    readField :: ParseField a => ReadM a
    """  #209 (line in Coconut source)
    _coconut_where_origin_0, _coconut_where_args_0 = type_parts(_resolved(_Field(tp, None)).tp)  #211 (line in Coconut source)


    return _coconut_tail_call_of(_reader)(_coconut_where_origin_0, _coconut_where_args_0)  #210 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(readField)  #206 (line in Coconut source)


if TYPE_CHECKING:  #214 (line in Coconut source)
    @_coconut_tco  #214 (line in Coconut source)
    def _reader(origin: T.Any, args: _coconut.typing.Sequence[T.Any]) -> ReadM[T.Any]:  #214 (line in Coconut source)

        _coconut_case_origin_0 = origin  #216 (line in Coconut source)
        if (defines)(_coconut_case_origin_0, "__readField__"):  #219 (line in Coconut source)
            return method(_coconut_case_origin_0, "__readField__")(*args)  #220 (line in Coconut source)
        _coconut_case_origin_1 = _coconut_sentinel  #221 (line in Coconut source)
        if _coconut_case_origin_1 in (str, T.Any, object):  #221 (line in Coconut source)
            return str_  #221 (line in Coconut source)
        _coconut_case_item_0 = origin  #222 (line in Coconut source)
        if _coconut.bool():  #222 (line in Coconut source)
            return fmap(((lambda _coconut_obj: _coconut_obj.encode()) if TYPE_CHECKING else _coconut.operator.methodcaller("encode")), str_)  #222 (line in Coconut source)
        _coconut_case_item_1 = origin  #223 (line in Coconut source)
        if _coconut.bool():  #223 (line in Coconut source)
            return (bind)(fmap(int, _auto(int)), (lambda n: (  #223 (line in Coconut source)
                readerError("NATURAL cannot be negative") if n < 0 else _pure(Natural(n)))))  #224 (line in Coconut source)
        _coconut_case_origin_2 = _coconut_sentinel  #226 (line in Coconut source)
        if (_is_subclass)(_coconut_case_origin_2, FixedInt):  #226 (line in Coconut source)
            return readIntegralBounded(_coconut_case_origin_2)  #226 (line in Coconut source)
        _coconut_case_origin_3 = _coconut_sentinel  #227 (line in Coconut source)
        if _coconut_case_origin_3 in _iso_formats:  #227 (line in Coconut source)
            return maybeReader(  #227 (line in Coconut source)
                lambda s: asTypeOf(iso8601ParseM(_coconut_case_origin_3, s), nothing))  #228 (line in Coconut source)
        _coconut_case_origin_4 = _coconut_sentinel  #230 (line in Coconut source)
        if _is_enumeration(_coconut_case_origin_4):  #230 (line in Coconut source)
            return maybeReader(  #230 (line in Coconut source)
                lambda s: _found(  #231 (line in Coconut source)
                    [x for x in _values(_coconut_case_origin_4) if s.lower() == type(x).__name__.lower()]))  #232 (line in Coconut source)
        _coconut_case_origin_5 = _coconut_sentinel  #235 (line in Coconut source)
        if (_is_subclass)(_coconut_case_origin_5, Wrapper):  #235 (line in Coconut source)
            return fmap(_coconut_case_origin_5, readField(_only_field(_coconut_case_origin_5, args)))  #236 (line in Coconut source)
        _coconut_case_origin_6 = _coconut_sentinel  #237 (line in Coconut source)
        return _auto(_coconut_case_origin_6)  #237 (line in Coconut source)


else:  #214 (line in Coconut source)
    @_coconut_tco  #214 (line in Coconut source)
    @_coconut_match_params('0 origin, args', {"origin": 'T.Any', "args": '_coconut.typing.Sequence[T.Any]', "return": 'ReadM[T.Any]'})  #214 (line in Coconut source)
    def _reader(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #214 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #214 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #214 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #214 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #214 (line in Coconut source)
        if not _coconut_match_check_1:  #216 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #216 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("origin" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("args" in _coconut_match_kwargs)):  #216 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("origin")  #216 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("args")  #216 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_temp_8  #216 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_temp_9  #216 (line in Coconut source)
                if not _coconut_match_kwargs:  #216 (line in Coconut source)
                    _coconut_match_check_1 = True  #216 (line in Coconut source)
            if _coconut_match_check_1:  #216 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #216 (line in Coconut source)
                args = _coconut_match_set_name_args  #216 (line in Coconut source)
                if (defines)(origin, "__readField__"):  #219 (line in Coconut source)

                    return _coconut_tail_call_of(method(origin, "__readField__"))(*args)  #220 (line in Coconut source)
                else:  #219 (line in Coconut source)
                    _coconut_match_check_1 = False  #216 (line in Coconut source)

        if not _coconut_match_check_1:  #221 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #221 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("origin" not in _coconut_match_kwargs):  #221 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #221 (line in Coconut source)
                if not _coconut_match_kwargs:  #221 (line in Coconut source)
                    _coconut_match_check_1 = True  #221 (line in Coconut source)
            if _coconut_match_check_1:  #221 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #221 (line in Coconut source)
                if origin in (str, T.Any, object):  #221 (line in Coconut source)

                    return str_  #221 (line in Coconut source)
                else:  #221 (line in Coconut source)
                    _coconut_match_check_1 = False  #221 (line in Coconut source)

        if not _coconut_match_check_1:  #222 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #222 (line in Coconut source)
            if _coconut_match_args_len == 2:  #222 (line in Coconut source)
                if _coconut_match_args[0] == bytes:  #222 (line in Coconut source)
                    if not _coconut_match_kwargs:  #222 (line in Coconut source)
                        _coconut_match_check_1 = True  #222 (line in Coconut source)
            if _coconut_match_check_1:  #222 (line in Coconut source)

                return _coconut_tail_call_of(fmap)(((lambda _coconut_obj: _coconut_obj.encode()) if TYPE_CHECKING else _coconut.operator.methodcaller("encode")), str_)  #222 (line in Coconut source)

        if not _coconut_match_check_1:  #223 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #223 (line in Coconut source)
            if _coconut_match_args_len == 2:  #223 (line in Coconut source)
                if _coconut_match_args[0] == Natural:  #223 (line in Coconut source)
                    if not _coconut_match_kwargs:  #223 (line in Coconut source)
                        _coconut_match_check_1 = True  #223 (line in Coconut source)
            if _coconut_match_check_1:  #223 (line in Coconut source)

                return _coconut_tail_call_of((bind))(fmap(int, _auto(int)), (lambda n: (  #223 (line in Coconut source)
                    readerError("NATURAL cannot be negative") if n < 0 else _pure(Natural(n)))))  #224 (line in Coconut source)

        if not _coconut_match_check_1:  #226 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #226 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("origin" not in _coconut_match_kwargs):  #226 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #226 (line in Coconut source)
                if not _coconut_match_kwargs:  #226 (line in Coconut source)
                    _coconut_match_check_1 = True  #226 (line in Coconut source)
            if _coconut_match_check_1:  #226 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #226 (line in Coconut source)
                if (_is_subclass)(origin, FixedInt):  #226 (line in Coconut source)

                    return _coconut_tail_call_of(readIntegralBounded)(origin)  #226 (line in Coconut source)
                else:  #226 (line in Coconut source)
                    _coconut_match_check_1 = False  #226 (line in Coconut source)

        if not _coconut_match_check_1:  #227 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #227 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("origin" not in _coconut_match_kwargs):  #227 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #227 (line in Coconut source)
                if not _coconut_match_kwargs:  #227 (line in Coconut source)
                    _coconut_match_check_1 = True  #227 (line in Coconut source)
            if _coconut_match_check_1:  #227 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #227 (line in Coconut source)
                if origin in _iso_formats:  #227 (line in Coconut source)

                    return _coconut_tail_call_of(maybeReader)(  #227 (line in Coconut source)
                        lambda s: asTypeOf(iso8601ParseM(origin, s), nothing))  #228 (line in Coconut source)
                else:  #227 (line in Coconut source)
                    _coconut_match_check_1 = False  #227 (line in Coconut source)

        if not _coconut_match_check_1:  #230 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #230 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("origin" not in _coconut_match_kwargs):  #230 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #230 (line in Coconut source)
                if not _coconut_match_kwargs:  #230 (line in Coconut source)
                    _coconut_match_check_1 = True  #230 (line in Coconut source)
            if _coconut_match_check_1:  #230 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #230 (line in Coconut source)
                if _is_enumeration(origin):  #230 (line in Coconut source)

                    return _coconut_tail_call_of(maybeReader)(  #230 (line in Coconut source)
                        lambda s: _found(  #231 (line in Coconut source)
                            [x for x in _values(origin) if s.lower() == type(x).__name__.lower()]))  #232 (line in Coconut source)
                else:  #230 (line in Coconut source)
                    _coconut_match_check_1 = False  #230 (line in Coconut source)

        if not _coconut_match_check_1:  #235 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #235 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("origin" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("args" in _coconut_match_kwargs)):  #235 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("origin")  #235 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("args")  #235 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_temp_10  #235 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_temp_11  #235 (line in Coconut source)
                if not _coconut_match_kwargs:  #235 (line in Coconut source)
                    _coconut_match_check_1 = True  #235 (line in Coconut source)
            if _coconut_match_check_1:  #235 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #235 (line in Coconut source)
                args = _coconut_match_set_name_args  #235 (line in Coconut source)
                if (_is_subclass)(origin, Wrapper):  #235 (line in Coconut source)

                    return _coconut_tail_call_of(fmap)(origin, readField(_only_field(origin, args)))  #236 (line in Coconut source)
                else:  #235 (line in Coconut source)
                    _coconut_match_check_1 = False  #235 (line in Coconut source)

        if not _coconut_match_check_1:  #237 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #237 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("origin" not in _coconut_match_kwargs):  #237 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #237 (line in Coconut source)
                if not _coconut_match_kwargs:  #237 (line in Coconut source)
                    _coconut_match_check_1 = True  #237 (line in Coconut source)
            if _coconut_match_check_1:  #237 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #237 (line in Coconut source)

                return _coconut_tail_call_of(_auto)(origin)  #237 (line in Coconut source)



        if _coconut_match_check_1 is False:  #214 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _reader', _coconut_match_args, _coconut_match_kwargs)  #214 (line in Coconut source)




@_coconut_tco  #240 (line in Coconut source)
def _auto(tp: T.Any) -> ReadM[T.Any]:  #240 (line in Coconut source)
    """What read makes of it."""  #241 (line in Coconut source)
    return _coconut_tail_call_of(maybeReader)(lambda s: readMaybe(s, tp))  #242 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_auto)  #240 (line in Coconut source)


@_coconut_tco  #245 (line in Coconut source)
def _pure(x: T.Any) -> ReadM[T.Any]:  #245 (line in Coconut source)
    return _coconut_tail_call_of(fmap)(const(x), str_)  #245 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_pure)  #245 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #248 (line in Coconut source)

@_coconut_tco  #248 (line in Coconut source)
def _found(xs: _coconut.typing.Sequence[_coconut_typevar_A_1]) -> Maybe[_coconut_typevar_A_1]:  #248 (line in Coconut source)
    if xs:  #248 (line in Coconut source)
        return _coconut_tail_call_of(Just)(xs[0])  #248 (line in Coconut source)
    return nothing  #248 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_found)  #248 (line in Coconut source)


@_coconut_tco  #251 (line in Coconut source)
def readIntegralBounded(tp: T.Any) -> ReadM[T.Any]:  #251 (line in Coconut source)
    """
    readIntegralBounded :: (Integral a, Bounded a, Typeable a, ParseField a) => ReadM a
    -- reads a number that has to be one of the type's
    """  #255 (line in Coconut source)
    _coconut_where_low_0, _coconut_where_high_0 = int(minBound(tp)), int(maxBound(tp))  #262 (line in Coconut source)


    return _coconut_tail_call_of((bind))(_auto(int), (lambda n: (  #256 (line in Coconut source)
        _pure(tp(n)) if _coconut_where_low_0 <= n <=  #257 (line in Coconut source)
        _coconut_where_high_0 else readerError(  #258 (line in Coconut source)
            f"{metavarOf(tp)} must be within the range [{_coconut_where_low_0} .. {_coconut_where_high_0}]"))))  #259 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(readIntegralBounded)  #251 (line in Coconut source)


_metavars: T.Mapping[T.Any, str] = {  #265 (line in Coconut source)
    str: "STRING",  #266 (line in Coconut source)
    bytes: "STRING",  #267 (line in Coconut source)
    float: "DOUBLE",  #268 (line in Coconut source)
    T.Any: "STRING",  #269 (line in Coconut source)
    object: "STRING"  #270 (line in Coconut source)
    } | {  #271 (line in Coconut source)
    tp: name  #272 (line in Coconut source)
    for tp, name in zip(  #273 (line in Coconut source)
        _iso_formats, [  #274 (line in Coconut source)
            "yyyy-mm-dd",  #276 (line in Coconut source)
            "hh:mm:ss[.sss]",  #277 (line in Coconut source)
            "yyyy-mm-ddThh:mm:ss[.sss]",  #278 (line in Coconut source)
            "yyyy-mm-ddThh:mm:ss[.sss]±hh:mm",  #279 (line in Coconut source)
            "yyyy-mm-ddThh:mm:ss[.sss]Z",  #280 (line in Coconut source)
            "±hh:mm",  #281 (line in Coconut source)
            "PyYmMdD",  #282 (line in Coconut source)
            "PyYmMdDThHmMs[.sss]S"])}  #283 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #265 (line in Coconut source)


@_coconut_tco  #289 (line in Coconut source)
def metavarOf(tp: T.Any) -> str:  #289 (line in Coconut source)
    """
    metavar :: ParseField a => proxy a -> String
    -- what a type's values are called in the help, which __metavar__ overrides
    """  #293 (line in Coconut source)
    _coconut_where_origin_1 = type_parts(_resolved(_Field(tp, None)).tp)[0]  #299 (line in Coconut source)


    if (defines)(_coconut_where_origin_1, "__metavar__"):  #296 (line in Coconut source)
        return _coconut_tail_call_of(method(_coconut_where_origin_1, "__metavar__"))()  #295 (line in Coconut source)
    if (__coconut_none_coalesce_0__ := _metavars.get(_coconut_where_origin_1)) is None:  #297 (line in Coconut source)
        return _coconut_tail_call_of(getattr(_coconut_where_origin_1, "__name__", str(_coconut_where_origin_1)).upper)()  #297 (line in Coconut source)
    return __coconut_none_coalesce_0__  #297 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(metavarOf)  #289 (line in Coconut source)


def _is_subclass(origin: T.Any, cls: type) -> bool:  #302 (line in Coconut source)
    return (_coconut.isinstance)(origin, type) and (issubclass)(origin, cls)  #303 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_subclass)  #302 (line in Coconut source)


def _is_enumeration(origin: T.Any) -> bool:  #306 (line in Coconut source)
    """Whether it's a union like union Color: ..., whose constructors have no fields."""  #307 (line in Coconut source)
    return _is_record(origin) and bool(_union_variants(origin)) and all(  #308 (line in Coconut source)
        (not con._fields for con in constructors_of(origin)))  #309 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_enumeration)  #306 (line in Coconut source)


@_coconut_tco  #313 (line in Coconut source)
def _is_single(origin: T.Any) -> bool:  #313 (line in Coconut source)
    """Whether it's a data type that a single argument is made into."""  #314 (line in Coconut source)
    if TYPE_CHECKING:  #315 (line in Coconut source)
        return origin in _iso_formats or _is_enumeration(origin) or (_is_subclass)(origin, Wrapper)  #315 (line in Coconut source)
    else:  #315 (line in Coconut source)
        if origin in _iso_formats:  #315 (line in Coconut source)
            return True  #315 (line in Coconut source)
        _coconut_tail_operand_0 = _is_enumeration(origin)  #315 (line in Coconut source)
        if _coconut_tail_operand_0:  #315 (line in Coconut source)
            return _coconut_tail_operand_0  #315 (line in Coconut source)
        return _coconut_tail_call_of((_is_subclass))(origin, Wrapper)  #315 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_single)  #313 (line in Coconut source)


def _values(origin: T.Any) -> T.List[T.Any]:  #318 (line in Coconut source)
    return [con() for con in constructors_of(origin)]  #318 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_values)  #318 (line in Coconut source)


def _only_field(origin: T.Any, args: _coconut.typing.Sequence[T.Any]) -> T.Any:  #321 (line in Coconut source)
    return next(iter(field_types(origin, tuple(args), origin, annotated=True).values()))  #322 (line in Coconut source)


# Options and arguments:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_only_field)  #321 (line in Coconut source)


@_coconut_tco  #328 (line in Coconut source)
def _shown(x: T.Any) -> str:  #328 (line in Coconut source)
    if (_coconut.isinstance)(x, str):  #328 (line in Coconut source)
        return x  #328 (line in Coconut source)
    return _coconut_tail_call_of(show)(x)  #328 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_shown)  #328 (line in Coconut source)


@_coconut_tco  #331 (line in Coconut source)
def _named(field: _Field) -> Mod:  #331 (line in Coconut source)
    """What every option and argument has."""  #332 (line in Coconut source)
    return _coconut_tail_call_of((_coconut_op_U3c_U3e))((_coconut_op_U3c_U3e)(  #333 (line in Coconut source)
        (idm if field.help_text is None else help(field.help_text)),  #334 (line in Coconut source)
        (idm if field.label is None else long(T.cast(str, field.label)))), (  #335 (line in Coconut source)
            idm  #337 (line in Coconut source)
            if None in (field.label, field.short_name)  #338 (line in Coconut source)
            else short(T.cast(str, field.short_name))))  #339 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_named)  #331 (line in Coconut source)


@_coconut_tco  #344 (line in Coconut source)
def _default(field: _Field) -> Maybe[T.Any]:  #344 (line in Coconut source)
    """The default, if it's a value that the option or argument can have."""  #345 (line in Coconut source)
    if field.given is None:  #346 (line in Coconut source)
        return field.default  #346 (line in Coconut source)
    return _coconut_tail_call_of(either)(  #346 (line in Coconut source)
        const(nothing), Just, readField(field.tp).run(field.given))  #347 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_default)  #344 (line in Coconut source)


@_coconut_tco  #351 (line in Coconut source)
def _one(field: _Field) -> Parser[T.Any]:  #351 (line in Coconut source)
    """An option or an argument that's given once."""  #352 (line in Coconut source)
    _coconut_where_build_0: T.Any = argument if field.label is None else option  #364 (line in Coconut source)
    _coconut_where_origin_2 = type_parts(field.tp)[0]  #365 (line in Coconut source)


    return _coconut_tail_call_of(_coconut_where_build_0)(  #353 (line in Coconut source)
        readField(field.tp), (_coconut_op_U3c_U3e)((_coconut_op_U3c_U3e)((_coconut_op_U3c_U3e)(  #354 (line in Coconut source)
        _named(field),  #355 (line in Coconut source)
        metavar(metavarOf(field.tp))),  #356 (line in Coconut source)
        maybe(idm, (lambda x: (_coconut_op_U3c_U3e)(value(x), showDefaultWith(_shown))), _default(field))), (  #357 (line in Coconut source)
            completeWith([type(x).__name__.lower() for x in _values(_coconut_where_origin_2)])  #359 (line in Coconut source)
            if _is_enumeration(_coconut_where_origin_2) and not (defines)(_coconut_where_origin_2, "__readField__")  #360 (line in Coconut source)
            else idm)))  #361 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_one)  #351 (line in Coconut source)


@_coconut_tco  #368 (line in Coconut source)
def _several(field: _Field, each: T.Any, build: T.Any) -> Parser[T.Any]:  #368 (line in Coconut source)
    """What build makes from any number of something, or the default if there aren't any."""  #369 (line in Coconut source)
    _coconut_where_given_0 = nothing if field.given is None else _default(_once(field, each))  #375 (line in Coconut source)
    _coconut_where_once_0 = _once(field, each)._replace(given=None)  #376 (line in Coconut source)


    return _coconut_tail_call_of((fmap))(lambda xs: (  #370 (line in Coconut source)
        build(xs)  #371 (line in Coconut source)
        if xs  #372 (line in Coconut source)
        else maybe(maybe(build([]), ident, field.default), (lambda x: build([x,])), _coconut_where_given_0)),  #373 (line in Coconut source)
        many(_one(_coconut_where_once_0)))  #370 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_several)  #368 (line in Coconut source)


_monoids: T.Mapping[T.Any, (_coconut.typing.Tuple[T.Any, _coconut.typing.Callable[[T.Any], T.Any]])] = {  #379 (line in Coconut source)
    Sum: (Sum(0), Sum),  #380 (line in Coconut source)
    Product: (Product(1), Product),  #381 (line in Coconut source)
    Any: (Any(False), Any),  #382 (line in Coconut source)
    All: (All(True), All),  #383 (line in Coconut source)
    First: (First(nothing), _coconut_base_compose(Just, (First, 0, False))),  #384 (line in Coconut source)
    Last: (Last(nothing), _coconut_base_compose(Just, (Last, 0, False)))}  #385 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #379 (line in Coconut source)


def _combined(tp: T.Any, xs: _coconut.typing.Sequence[T.Any]) -> T.Any:  #389 (line in Coconut source)
    _coconut_where_empty_0, _coconut_where_con_0 = _monoids[tp]  #391 (line in Coconut source)


    return reduce((_coconut_op_U3c_U3e), map(_coconut_where_con_0, xs), _coconut_where_empty_0)  #390 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_combined)  #389 (line in Coconut source)


@_coconut_tco  #394 (line in Coconut source)
def parseFields(  #394 (line in Coconut source)
    tp: T.Any,  #395 (line in Coconut source)
    h: _coconut.typing.Optional[str]=None,  #396 (line in Coconut source)
    label: _coconut.typing.Optional[str]=None,  #397 (line in Coconut source)
    c: _coconut.typing.Optional[str]=None,  #398 (line in Coconut source)
    default: _coconut.typing.Optional[str]=None  #399 (line in Coconut source)
    ) -> Parser[T.Any]:  #400 (line in Coconut source)
    """
    parseFields :: ParseFields a => Maybe Text -> Maybe Text -> Maybe Char -> Maybe String -> Parser a
    -- given a type, the help, the name (it's an argument if it doesn't have one),
    --  the short name, and the default
    """  #405 (line in Coconut source)
    return _coconut_tail_call_of(_parse_field)(_Field(tp, label, c, h, given=default))  #406 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseFields)  #394 (line in Coconut source)


@_coconut_tco  #409 (line in Coconut source)
def _parse_field(field: _Field) -> Parser[T.Any]:  #409 (line in Coconut source)
    _coconut_where_resolved_0 = _resolved(field)  #411 (line in Coconut source)


    return _coconut_tail_call_of(_parse)(_coconut_where_resolved_0, *type_parts(_coconut_where_resolved_0.tp))  #410 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_parse_field)  #409 (line in Coconut source)


if TYPE_CHECKING:  #414 (line in Coconut source)
    @_coconut_tco  #414 (line in Coconut source)
    def _parse(field: _Field, origin: T.Any, args: _coconut.typing.Sequence[T.Any]) -> Parser[T.Any]:  #414 (line in Coconut source)

        _coconut_case_origin_7 = origin  #416 (line in Coconut source)
        if (defines)(_coconut_case_origin_7, "__parseRecord__"):  #420 (line in Coconut source)
            return _or_default(field, method(_coconut_case_origin_7, "__parseRecord__")(*args))  #421 (line in Coconut source)
        _coconut_case_origin_8 = _coconut_sentinel  #422 (line in Coconut source)
        if (defines)(_coconut_case_origin_8, "__readField__"):  #422 (line in Coconut source)
            return _one(field)  #422 (line in Coconut source)
        _coconut_case_item_2 = origin  #423 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((args,)))  #423 (line in Coconut source)
        _coconut_case_item_3 = args  #423 (line in Coconut source)
        if _coconut.bool():  #423 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_3, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_3, (_coconut.str, _coconut.bytes))  #423 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_3) == 0  #423 (line in Coconut source)
            return _pured(())  #423 (line in Coconut source)
        _coconut_case_item_4 = origin  #424 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((args,)))  #424 (line in Coconut source)
        _coconut_case_item_5 = args  #424 (line in Coconut source)
        if _coconut.bool():  #424 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_5, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_5, (_coconut.str, _coconut.bytes))  #424 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_5) == 2  #424 (line in Coconut source)
            _coconut_case_item_6 = _coconut_case_item_5[1]  # pyright: ignore[reportGeneralTypeIssues]  #424 (line in Coconut source)
            each = _coconut_case_item_5[0]  # pyright: ignore[reportGeneralTypeIssues]  #424 (line in Coconut source)
            return _several(field, each, tuple)  #424 (line in Coconut source)
        _coconut_case_item_7 = origin  #425 (line in Coconut source)
        if _coconut.bool():  #425 (line in Coconut source)
            parts = args  #425 (line in Coconut source)
            return _in_order([  #425 (line in Coconut source)
                    _parse_field(field._replace(tp=part, label=None, default=nothing))  #427 (line in Coconut source)
                    for part in parts],  #428 (line in Coconut source)
                lambda *xs: xs)  #430 (line in Coconut source)
        _coconut_case_item_8 = origin  #432 (line in Coconut source)
        if _coconut.bool():  #436 (line in Coconut source)
            if field.label is not None:  #436 (line in Coconut source)
                _coconut_where_on_0 = maybe(False, ident, _default(field))  #438 (line in Coconut source)
                return flag(_coconut_where_on_0, not _coconut_where_on_0, _named(field))  #437 (line in Coconut source)

        _coconut_case_origin_9 = _coconut_sentinel  #439 (line in Coconut source)
        if _coconut_case_origin_9 in (Maybe, Just):  #443 (line in Coconut source)
            return _maybe(field, _arg(args), nothing, Just)  #444 (line in Coconut source)
        _coconut_case_item_9 = origin  # type: ignore  #445 (line in Coconut source)
        if _coconut.bool():  # type: ignore  #445 (line in Coconut source)
            if type(None) in args:  # type: ignore  #445 (line in Coconut source)
                return _maybe(field, T.Union[tuple((tp for tp in args if tp is not type(None)))], None, ident)  # type: ignore  #445 (line in Coconut source)
        _coconut_case_origin_10 = _coconut_sentinel  #448 (line in Coconut source)
        if _coconut_case_origin_10 in (list, _abc.Sequence, _abc.Iterable):  #448 (line in Coconut source)
            return _several(field, _arg(args), list)  #449 (line in Coconut source)
        _coconut_case_item_10 = origin  #450 (line in Coconut source)
        if _coconut.bool():  #450 (line in Coconut source)
            return _or_default(  #450 (line in Coconut source)
                field, (fmap)(fromList, some(_one(_once(field, _arg(args))))))  #451 (line in Coconut source)
        _coconut_case_origin_11 = _coconut_sentinel  #453 (line in Coconut source)
        if _coconut_case_origin_11 in (Any, All):  #453 (line in Coconut source)
            return _several(  #453 (line in Coconut source)
                field, bool, _coconut_partial(_combined, _coconut_case_origin_11))  #454 (line in Coconut source)
        _coconut_case_origin_12 = _coconut_sentinel  #456 (line in Coconut source)
        if _coconut_case_origin_12 in _monoids:  #456 (line in Coconut source)
            return _several(field, _arg(args), _coconut_partial(_combined, _coconut_case_origin_12))  #457 (line in Coconut source)
        _coconut_case_origin_13 = _coconut_sentinel  #458 (line in Coconut source)
        if _is_single(_coconut_case_origin_13):  #462 (line in Coconut source)
            return _one(field)  #463 (line in Coconut source)
        _coconut_case_origin_14 = _coconut_sentinel  #464 (line in Coconut source)
        if _coconut_case_origin_14 is T.Union or _is_record(_coconut_case_origin_14):  #464 (line in Coconut source)
            return _or_default(field, _record(field, _coconut_case_origin_14, args))  #465 (line in Coconut source)
        return _one(field)  #466 (line in Coconut source)


else:  #414 (line in Coconut source)
    @_coconut_tco  #414 (line in Coconut source)
    @_coconut_match_params('0 field, origin, args', {"field": '_Field', "origin": 'T.Any', "args": '_coconut.typing.Sequence[T.Any]', "return": 'Parser[T.Any]'})  #414 (line in Coconut source)
    def _parse(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #414 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #414 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #414 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #414 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #414 (line in Coconut source)
        if not _coconut_match_check_2:  #416 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #416 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("field" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("origin" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("args" in _coconut_match_kwargs)):  #416 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("field")  #416 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("origin")  #416 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("args")  #416 (line in Coconut source)
                _coconut_match_set_name_field = _coconut_match_temp_12  #416 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_temp_13  #416 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_temp_14  #416 (line in Coconut source)
                if not _coconut_match_kwargs:  #416 (line in Coconut source)
                    _coconut_match_check_2 = True  #416 (line in Coconut source)
            if _coconut_match_check_2:  #416 (line in Coconut source)
                field = _coconut_match_set_name_field  #416 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #416 (line in Coconut source)
                args = _coconut_match_set_name_args  #416 (line in Coconut source)
                if (defines)(origin, "__parseRecord__"):  #420 (line in Coconut source)

                    return _coconut_tail_call_of(_or_default)(field, method(origin, "__parseRecord__")(*args))  #421 (line in Coconut source)
                else:  #420 (line in Coconut source)
                    _coconut_match_check_2 = False  #416 (line in Coconut source)

        if not _coconut_match_check_2:  #422 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #422 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("field" not in _coconut_match_kwargs) and ("origin" not in _coconut_match_kwargs):  #422 (line in Coconut source)
                _coconut_match_set_name_field = _coconut_match_args[0]  #422 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[1]  #422 (line in Coconut source)
                if not _coconut_match_kwargs:  #422 (line in Coconut source)
                    _coconut_match_check_2 = True  #422 (line in Coconut source)
            if _coconut_match_check_2:  #422 (line in Coconut source)
                field = _coconut_match_set_name_field  #422 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #422 (line in Coconut source)
                if (defines)(origin, "__readField__"):  #422 (line in Coconut source)

                    return _coconut_tail_call_of(_one)(field)  #422 (line in Coconut source)
                else:  #422 (line in Coconut source)
                    _coconut_match_check_2 = False  #422 (line in Coconut source)

        if not _coconut_match_check_2:  #423 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #423 (line in Coconut source)
            if _coconut_match_args_len == 3:  #423 (line in Coconut source)
                if _coconut_match_args[1] == tuple:  #423 (line in Coconut source)
                    _coconut_match_temp_15 = _coconut_match_args[2]  #423 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_15, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_15, _coconut.list) or _coconut.isinstance(_coconut_match_temp_15, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_15, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_15) == 0):  #423 (line in Coconut source)
                        if not _coconut_match_kwargs:  #423 (line in Coconut source)
                            _coconut_match_check_2 = True  #423 (line in Coconut source)
            if _coconut_match_check_2:  #423 (line in Coconut source)
                if _coconut_match_check_2 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_15, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_15, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_15, _coconut.str_like_types)):  #423 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(_, ==tuple, ())\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #423 (line in Coconut source)

                return _coconut_tail_call_of(_pured)(())  #423 (line in Coconut source)

        if not _coconut_match_check_2:  #424 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #424 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("field" not in _coconut_match_kwargs):  #424 (line in Coconut source)
                if _coconut_match_args[1] == tuple:  #424 (line in Coconut source)
                    _coconut_match_set_name_field = _coconut_match_args[0]  #424 (line in Coconut source)
                    _coconut_match_temp_16 = _coconut_match_args[2]  #424 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_16, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_16, _coconut.list) or _coconut.isinstance(_coconut_match_temp_16, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_16, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_16) == 2):  #424 (line in Coconut source)
                        _coconut_match_set_name_each = _coconut_match_temp_16[0]  #424 (line in Coconut source)
                        if _coconut_match_temp_16[1] == (...):  #424 (line in Coconut source)
                            if not _coconut_match_kwargs:  #424 (line in Coconut source)
                                _coconut_match_check_2 = True  #424 (line in Coconut source)
            if _coconut_match_check_2:  #424 (line in Coconut source)
                field = _coconut_match_set_name_field  #424 (line in Coconut source)
                each = _coconut_match_set_name_each  #424 (line in Coconut source)
                if _coconut_match_check_2 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_16, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_16, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_16, _coconut.str_like_types)):  #424 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(field, ==tuple, (each, ==(...)))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #424 (line in Coconut source)

                return _coconut_tail_call_of(_several)(field, each, tuple)  #424 (line in Coconut source)

        if not _coconut_match_check_2:  #425 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #425 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("field" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("parts" in _coconut_match_kwargs)):  #425 (line in Coconut source)
                if _coconut_match_args[1] == tuple:  #425 (line in Coconut source)
                    _coconut_match_set_name_field = _coconut_match_args[0]  #425 (line in Coconut source)
                    _coconut_match_temp_17 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("parts")  #425 (line in Coconut source)
                    _coconut_match_set_name_parts = _coconut_match_temp_17  #425 (line in Coconut source)
                    if not _coconut_match_kwargs:  #425 (line in Coconut source)
                        _coconut_match_check_2 = True  #425 (line in Coconut source)
            if _coconut_match_check_2:  #425 (line in Coconut source)
                field = _coconut_match_set_name_field  #425 (line in Coconut source)
                parts = _coconut_match_set_name_parts  #425 (line in Coconut source)

                return _coconut_tail_call_of(_in_order)([  #425 (line in Coconut source)
                        _parse_field(field._replace(tp=part, label=None, default=nothing))  #427 (line in Coconut source)
                        for part in parts],  #428 (line in Coconut source)
                    lambda *xs: xs)  #430 (line in Coconut source)

        if not _coconut_match_check_2:  #432 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #432 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("field" not in _coconut_match_kwargs):  #432 (line in Coconut source)
                if _coconut_match_args[1] == bool:  #432 (line in Coconut source)
                    _coconut_match_set_name_field = _coconut_match_args[0]  #432 (line in Coconut source)
                    if not _coconut_match_kwargs:  #432 (line in Coconut source)
                        _coconut_match_check_2 = True  #432 (line in Coconut source)
            if _coconut_match_check_2:  #432 (line in Coconut source)
                field = _coconut_match_set_name_field  #432 (line in Coconut source)
                if field.label is not None:  #436 (line in Coconut source)

                    _coconut_where_on_0 = maybe(False, ident, _default(field))  #438 (line in Coconut source)
                    return _coconut_tail_call_of(flag)(_coconut_where_on_0, not _coconut_where_on_0, _named(field))  #437 (line in Coconut source)

                else:  #436 (line in Coconut source)
                    _coconut_match_check_2 = False  #432 (line in Coconut source)

        if not _coconut_match_check_2:  #439 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #439 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("field" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("origin" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("args" in _coconut_match_kwargs)):  #439 (line in Coconut source)
                _coconut_match_temp_18 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("field")  #439 (line in Coconut source)
                _coconut_match_temp_19 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("origin")  #439 (line in Coconut source)
                _coconut_match_temp_20 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("args")  #439 (line in Coconut source)
                _coconut_match_set_name_field = _coconut_match_temp_18  #439 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_temp_19  #439 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_temp_20  #439 (line in Coconut source)
                if not _coconut_match_kwargs:  #439 (line in Coconut source)
                    _coconut_match_check_2 = True  #439 (line in Coconut source)
            if _coconut_match_check_2:  #439 (line in Coconut source)
                field = _coconut_match_set_name_field  #439 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #439 (line in Coconut source)
                args = _coconut_match_set_name_args  #439 (line in Coconut source)
                if origin in (Maybe, Just):  #443 (line in Coconut source)

                    return _coconut_tail_call_of(_maybe)(field, _arg(args), nothing, Just)  #444 (line in Coconut source)
                else:  #443 (line in Coconut source)
                    _coconut_match_check_2 = False  #439 (line in Coconut source)

        if not _coconut_match_check_2:  # type: ignore  #445 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  # type: ignore  #445 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("field" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("args" in _coconut_match_kwargs)):  # type: ignore  #445 (line in Coconut source)
                if _coconut_match_args[1] == T.Union:  # type: ignore  #445 (line in Coconut source)
                    _coconut_match_set_name_field = _coconut_match_args[0]  # type: ignore  #445 (line in Coconut source)
                    _coconut_match_temp_21 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("args")  # type: ignore  #445 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_match_temp_21  # type: ignore  #445 (line in Coconut source)
                    if not _coconut_match_kwargs:  # type: ignore  #445 (line in Coconut source)
                        _coconut_match_check_2 = True  # type: ignore  #445 (line in Coconut source)
            if _coconut_match_check_2:  # type: ignore  #445 (line in Coconut source)
                field = _coconut_match_set_name_field  # type: ignore  #445 (line in Coconut source)
                args = _coconut_match_set_name_args  # type: ignore  #445 (line in Coconut source)
                if type(None) in args:  # type: ignore  #445 (line in Coconut source)

                    return _coconut_tail_call_of(_maybe)(field, T.Union[tuple((tp for tp in args if tp is not type(None)))], None, ident)  # type: ignore  #445 (line in Coconut source)
                else:  # type: ignore  #445 (line in Coconut source)
                    _coconut_match_check_2 = False  # type: ignore  #445 (line in Coconut source)

        if not _coconut_match_check_2:  #448 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #448 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("field" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("origin" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("args" in _coconut_match_kwargs)):  #448 (line in Coconut source)
                _coconut_match_temp_22 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("field")  #448 (line in Coconut source)
                _coconut_match_temp_23 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("origin")  #448 (line in Coconut source)
                _coconut_match_temp_24 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("args")  #448 (line in Coconut source)
                _coconut_match_set_name_field = _coconut_match_temp_22  #448 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_temp_23  #448 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_temp_24  #448 (line in Coconut source)
                if not _coconut_match_kwargs:  #448 (line in Coconut source)
                    _coconut_match_check_2 = True  #448 (line in Coconut source)
            if _coconut_match_check_2:  #448 (line in Coconut source)
                field = _coconut_match_set_name_field  #448 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #448 (line in Coconut source)
                args = _coconut_match_set_name_args  #448 (line in Coconut source)
                if origin in (list, _abc.Sequence, _abc.Iterable):  #448 (line in Coconut source)

                    return _coconut_tail_call_of(_several)(field, _arg(args), list)  #449 (line in Coconut source)
                else:  #448 (line in Coconut source)
                    _coconut_match_check_2 = False  #448 (line in Coconut source)

        if not _coconut_match_check_2:  #450 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #450 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("field" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("args" in _coconut_match_kwargs)):  #450 (line in Coconut source)
                if _coconut_match_args[1] == NonEmpty:  #450 (line in Coconut source)
                    _coconut_match_set_name_field = _coconut_match_args[0]  #450 (line in Coconut source)
                    _coconut_match_temp_25 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("args")  #450 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_match_temp_25  #450 (line in Coconut source)
                    if not _coconut_match_kwargs:  #450 (line in Coconut source)
                        _coconut_match_check_2 = True  #450 (line in Coconut source)
            if _coconut_match_check_2:  #450 (line in Coconut source)
                field = _coconut_match_set_name_field  #450 (line in Coconut source)
                args = _coconut_match_set_name_args  #450 (line in Coconut source)

                return _coconut_tail_call_of(_or_default)(field,  #450 (line in Coconut source)
                    (fmap)(fromList, some(_one(_once(field, _arg(args))))))  #451 (line in Coconut source)

        if not _coconut_match_check_2:  #453 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #453 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("field" not in _coconut_match_kwargs) and ("origin" not in _coconut_match_kwargs):  #453 (line in Coconut source)
                _coconut_match_set_name_field = _coconut_match_args[0]  #453 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[1]  #453 (line in Coconut source)
                if not _coconut_match_kwargs:  #453 (line in Coconut source)
                    _coconut_match_check_2 = True  #453 (line in Coconut source)
            if _coconut_match_check_2:  #453 (line in Coconut source)
                field = _coconut_match_set_name_field  #453 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #453 (line in Coconut source)
                if origin in (Any, All):  #453 (line in Coconut source)

                    return _coconut_tail_call_of(_several)(  #453 (line in Coconut source)
                        field, bool, _coconut_partial(_combined, origin))  #454 (line in Coconut source)
                else:  #453 (line in Coconut source)
                    _coconut_match_check_2 = False  #453 (line in Coconut source)

        if not _coconut_match_check_2:  #456 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #456 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("field" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("origin" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("args" in _coconut_match_kwargs)):  #456 (line in Coconut source)
                _coconut_match_temp_26 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("field")  #456 (line in Coconut source)
                _coconut_match_temp_27 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("origin")  #456 (line in Coconut source)
                _coconut_match_temp_28 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("args")  #456 (line in Coconut source)
                _coconut_match_set_name_field = _coconut_match_temp_26  #456 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_temp_27  #456 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_temp_28  #456 (line in Coconut source)
                if not _coconut_match_kwargs:  #456 (line in Coconut source)
                    _coconut_match_check_2 = True  #456 (line in Coconut source)
            if _coconut_match_check_2:  #456 (line in Coconut source)
                field = _coconut_match_set_name_field  #456 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #456 (line in Coconut source)
                args = _coconut_match_set_name_args  #456 (line in Coconut source)
                if origin in _monoids:  #456 (line in Coconut source)

                    return _coconut_tail_call_of(_several)(field, _arg(args), _coconut_partial(_combined, origin))  #457 (line in Coconut source)
                else:  #456 (line in Coconut source)
                    _coconut_match_check_2 = False  #456 (line in Coconut source)

        if not _coconut_match_check_2:  #458 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #458 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("field" not in _coconut_match_kwargs) and ("origin" not in _coconut_match_kwargs):  #458 (line in Coconut source)
                _coconut_match_set_name_field = _coconut_match_args[0]  #458 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[1]  #458 (line in Coconut source)
                if not _coconut_match_kwargs:  #458 (line in Coconut source)
                    _coconut_match_check_2 = True  #458 (line in Coconut source)
            if _coconut_match_check_2:  #458 (line in Coconut source)
                field = _coconut_match_set_name_field  #458 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #458 (line in Coconut source)
                if _is_single(origin):  #462 (line in Coconut source)

                    return _coconut_tail_call_of(_one)(field)  #463 (line in Coconut source)
                else:  #462 (line in Coconut source)
                    _coconut_match_check_2 = False  #458 (line in Coconut source)

        if not _coconut_match_check_2:  #464 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #464 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("field" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("origin" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("args" in _coconut_match_kwargs)):  #464 (line in Coconut source)
                _coconut_match_temp_29 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("field")  #464 (line in Coconut source)
                _coconut_match_temp_30 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("origin")  #464 (line in Coconut source)
                _coconut_match_temp_31 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("args")  #464 (line in Coconut source)
                _coconut_match_set_name_field = _coconut_match_temp_29  #464 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_temp_30  #464 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_temp_31  #464 (line in Coconut source)
                if not _coconut_match_kwargs:  #464 (line in Coconut source)
                    _coconut_match_check_2 = True  #464 (line in Coconut source)
            if _coconut_match_check_2:  #464 (line in Coconut source)
                field = _coconut_match_set_name_field  #464 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #464 (line in Coconut source)
                args = _coconut_match_set_name_args  #464 (line in Coconut source)
                if origin is T.Union or _is_record(origin):  #464 (line in Coconut source)

                    return _coconut_tail_call_of(_or_default)(field, _record(field, origin, args))  #465 (line in Coconut source)
                else:  #464 (line in Coconut source)
                    _coconut_match_check_2 = False  #464 (line in Coconut source)

        if not _coconut_match_check_2:  #466 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #466 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("field" not in _coconut_match_kwargs):  #466 (line in Coconut source)
                _coconut_match_set_name_field = _coconut_match_args[0]  #466 (line in Coconut source)
                if not _coconut_match_kwargs:  #466 (line in Coconut source)
                    _coconut_match_check_2 = True  #466 (line in Coconut source)
            if _coconut_match_check_2:  #466 (line in Coconut source)
                field = _coconut_match_set_name_field  #466 (line in Coconut source)

                return _coconut_tail_call_of(_one)(field)  #466 (line in Coconut source)



        if _coconut_match_check_2 is False:  #414 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _parse', _coconut_match_args, _coconut_match_kwargs)  #414 (line in Coconut source)




def _arg(args: _coconut.typing.Sequence[T.Any]) -> T.Any:  #469 (line in Coconut source)
    return args[0] if args else str  #469 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_arg)  #469 (line in Coconut source)


@_coconut_tco  #472 (line in Coconut source)
def _once(field: _Field, each: T.Any) -> _Field:  #472 (line in Coconut source)
    return _coconut_tail_call_of(_resolved)(field._replace(tp=each, default=nothing))  #473 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_once)  #472 (line in Coconut source)


@_coconut_tco  #476 (line in Coconut source)
def _or_default(field: _Field, p: Parser[T.Any]) -> Parser[T.Any]:  #476 (line in Coconut source)
    return _coconut_tail_call_of(maybe)(p, (lambda x: (_coconut_op_U3c_U7c_U3e)(p, _pured(x))), field.default)  #477 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_or_default)  #476 (line in Coconut source)


@_coconut_tco  #480 (line in Coconut source)
def _maybe(  #480 (line in Coconut source)
    field: _Field,  #481 (line in Coconut source)
    tp: T.Any,  #482 (line in Coconut source)
    none: T.Any,  #483 (line in Coconut source)
    some_: _coconut.typing.Callable[[T.Any], T.Any]  #484 (line in Coconut source)
    ) -> Parser[T.Any]:  #485 (line in Coconut source)
    """Something that can be left out."""  #486 (line in Coconut source)
    _coconut_where_once_1 = field._replace(tp=tp, default=nothing)  #494 (line in Coconut source)


    # class ParseRecord: whole types


    return _coconut_tail_call_of(maybe)(  #487 (line in Coconut source)
        (fmap)(_coconut_partial(maybe, none, some_), optional(_parse_field(_coconut_where_once_1))),  #488 (line in Coconut source)
        (lambda default:  #489 (line in Coconut source)
            ((fmap)(_coconut_partial(maybe, default, some_), optional(_parse_field(_coconut_where_once_1))))),  #490 (line in Coconut source)
        field.default)  #492 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_maybe)  #480 (line in Coconut source)


def _is_record(origin: T.Any) -> bool:  #500 (line in Coconut source)
    """Whether it's a data type, a union, or a dataclass."""  #501 (line in Coconut source)
    return (_coconut.isinstance)(origin, type) and (  #502 (line in Coconut source)
        (hasattr)(origin, "_fields")  #503 (line in Coconut source)
        or _dataclasses.is_dataclass(origin)  #504 (line in Coconut source)
        or bool(_union_variants(origin)))  #505 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_record)  #500 (line in Coconut source)


@_coconut_tco  #509 (line in Coconut source)
def _pured(x: T.Any) -> Parser[T.Any]:  #509 (line in Coconut source)
    return _coconut_tail_call_of(asTypeOf)(pure(x), helper)  #509 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_pured)  #509 (line in Coconut source)


@_coconut_tco  #512 (line in Coconut source)
def _in_order(parsers: _coconut.typing.Sequence[Parser[T.Any]], build: _coconut.typing.Callable[..., T.Any]) -> Parser[T.Any]:  #512 (line in Coconut source)
    if parsers:  #513 (line in Coconut source)
        return _coconut_tail_call_of((fmap))(lambda xs: build(*xs), sequenceA(parsers))  #513 (line in Coconut source)
    return _coconut_tail_call_of(_pured)(build())  #513 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_in_order)  #512 (line in Coconut source)


@_coconut_tco  #517 (line in Coconut source)
def _constructor(  #517 (line in Coconut source)
    field: _Field,  #518 (line in Coconut source)
    con: T.Any,  #519 (line in Coconut source)
    args: _coconut.typing.Sequence[T.Any],  #520 (line in Coconut source)
    owner: T.Any  #521 (line in Coconut source)
    ) -> Parser[T.Any]:  #522 (line in Coconut source)
    """The options for a constructor's fields."""  #523 (line in Coconut source)
    _coconut_where_defaults_0 = field_defaults(con)  #538 (line in Coconut source)


    return _coconut_tail_call_of(_in_order)([  #524 (line in Coconut source)
            _parse_field(_Field(  #526 (line in Coconut source)
                tp,  #527 (line in Coconut source)
                # (Haskell's Left and Right don't name what's in them)
                None if owner is Either else field.mods.fieldNameModifier(name),  #529 (line in Coconut source)
                maybe(None, ident, field.mods.shortNameModifier(name)),  #530 (line in Coconut source)
                default=Just(_coconut_where_defaults_0[name]) if name in _coconut_where_defaults_0 else nothing,  #531 (line in Coconut source)
                mods=field.mods,  #532 (line in Coconut source)
                inside=(*field.inside, owner)  #533 (line in Coconut source)
            )) for name, tp in field_types(con, tuple(args), owner, annotated=True).items()],  #534 (line in Coconut source)
        con)  #536 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_constructor)  #517 (line in Coconut source)


@_coconut_tco  #541 (line in Coconut source)
def _command(field: _Field, con: T.Any, args: _coconut.typing.Sequence[T.Any], owner: T.Any) -> Parser[T.Any]:  #541 (line in Coconut source)
    """The command for a constructor of a union."""  #542 (line in Coconut source)
    _coconut_where_name_0 = field.mods.constructorNameModifier(con.__name__)  #547 (line in Coconut source)


    return _coconut_tail_call_of(subparser)((_coconut_op_U3c_U3e)(  #543 (line in Coconut source)
        command(_coconut_where_name_0, info((_coconut_op_U3c_U2a_U3e)(helper, _constructor(field, con, args, owner)))),  #544 (line in Coconut source)
        metavar(_coconut_where_name_0)))  #545 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_command)  #541 (line in Coconut source)


if TYPE_CHECKING:  #550 (line in Coconut source)
    @_coconut_tco  #550 (line in Coconut source)
    def _record(field: _Field, origin: T.Any, args: _coconut.typing.Sequence[T.Any]) -> Parser[T.Any]:  #550 (line in Coconut source)

        _coconut_case_origin_15 = origin  #552 (line in Coconut source)
        if _coconut_case_origin_15 in field.inside:  #552 (line in Coconut source)
            raise TypeError(  #553 (line in Coconut source)
                f"{_coconut_case_origin_15.__name__} can't be on a command line, since it's inside itself")  #554 (line in Coconut source)
        # (a Python union of records has a command for each of them)
        if _coconut.bool():  #557 (line in Coconut source)
            return reduce(  #557 (line in Coconut source)
                (_coconut_op_U3c_U7c_U3e), [  #558 (line in Coconut source)
                    _command(field, type_parts(tp)[0], type_parts(tp)[1], type_parts(tp)[0])  #560 (line in Coconut source)
                    for tp in args])  #561 (line in Coconut source)
        _coconut_case_origin_16 = origin  #564 (line in Coconut source)
        if (hasattr)(_coconut_case_origin_16, "_fields") or _dataclasses.is_dataclass(_coconut_case_origin_16):  #568 (line in Coconut source)
            return _constructor(field, _coconut_case_origin_16, args, (_coconut_case_origin_16 if (__coconut_none_coalesce_1__ := _union_of(T.cast(T.Any, _coconut_case_origin_16))) is None else __coconut_none_coalesce_1__))  #570 (line in Coconut source)
        _coconut_case_origin_17 = _coconut_sentinel  #571 (line in Coconut source)
        _coconut_where_cons_0 = constructors_of(_coconut_case_origin_17)  #576 (line in Coconut source)


        return (  #571 (line in Coconut source)
            _constructor(field, _coconut_where_cons_0[0], args, _coconut_case_origin_17)  #572 (line in Coconut source)
            if len(_coconut_where_cons_0) == 1  #573 (line in Coconut source)
            else reduce((_coconut_op_U3c_U7c_U3e), [_command(field, con, args, _coconut_case_origin_17) for con in _coconut_where_cons_0]))  #574 (line in Coconut source)

else:  #550 (line in Coconut source)
    @_coconut_tco  #550 (line in Coconut source)
    @_coconut_match_params('0 field, origin, args', {"field": '_Field', "origin": 'T.Any', "args": '_coconut.typing.Sequence[T.Any]', "return": 'Parser[T.Any]'})  #550 (line in Coconut source)
    def _record(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #550 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #550 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #550 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #550 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #550 (line in Coconut source)
        if not _coconut_match_check_3:  #552 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("field" not in _coconut_match_kwargs) and ("origin" not in _coconut_match_kwargs):  #552 (line in Coconut source)
                _coconut_match_set_name_field = _coconut_match_args[0]  #552 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[1]  #552 (line in Coconut source)
                if not _coconut_match_kwargs:  #552 (line in Coconut source)
                    _coconut_match_check_3 = True  #552 (line in Coconut source)
            if _coconut_match_check_3:  #552 (line in Coconut source)
                field = _coconut_match_set_name_field  #552 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #552 (line in Coconut source)
                if origin in field.inside:  #552 (line in Coconut source)

                    raise TypeError(  #553 (line in Coconut source)
                        f"{origin.__name__} can't be on a command line, since it's inside itself")  #554 (line in Coconut source)

                else:  #552 (line in Coconut source)
                    _coconut_match_check_3 = False  #552 (line in Coconut source)

        if not _coconut_match_check_3:  #557 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #557 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("field" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("args" in _coconut_match_kwargs)):  #557 (line in Coconut source)
                if _coconut_match_args[1] == T.Union:  #557 (line in Coconut source)
                    _coconut_match_set_name_field = _coconut_match_args[0]  #557 (line in Coconut source)
                    _coconut_match_temp_32 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("args")  #557 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_match_temp_32  #557 (line in Coconut source)
                    if not _coconut_match_kwargs:  #557 (line in Coconut source)
                        _coconut_match_check_3 = True  #557 (line in Coconut source)
            if _coconut_match_check_3:  #557 (line in Coconut source)
                field = _coconut_match_set_name_field  #557 (line in Coconut source)
                args = _coconut_match_set_name_args  #557 (line in Coconut source)

                return reduce(  #557 (line in Coconut source)
                    (_coconut_op_U3c_U7c_U3e), [  #558 (line in Coconut source)
                        _command(field, type_parts(tp)[0], type_parts(tp)[1], type_parts(tp)[0])  #560 (line in Coconut source)
                        for tp in args])  #561 (line in Coconut source)

        if not _coconut_match_check_3:  #564 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #564 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("field" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("origin" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("args" in _coconut_match_kwargs)):  #564 (line in Coconut source)
                _coconut_match_temp_33 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("field")  #564 (line in Coconut source)
                _coconut_match_temp_34 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("origin")  #564 (line in Coconut source)
                _coconut_match_temp_35 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("args")  #564 (line in Coconut source)
                _coconut_match_set_name_field = _coconut_match_temp_33  #564 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_temp_34  #564 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_temp_35  #564 (line in Coconut source)
                if not _coconut_match_kwargs:  #564 (line in Coconut source)
                    _coconut_match_check_3 = True  #564 (line in Coconut source)
            if _coconut_match_check_3:  #564 (line in Coconut source)
                field = _coconut_match_set_name_field  #564 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #564 (line in Coconut source)
                args = _coconut_match_set_name_args  #564 (line in Coconut source)
                if (hasattr)(origin, "_fields") or _dataclasses.is_dataclass(origin):  #568 (line in Coconut source)

                    return _coconut_tail_call_of(_constructor)(field, origin, args, (origin if (__coconut_none_coalesce_1__ := _union_of(T.cast(T.Any, origin))) is None else __coconut_none_coalesce_1__))  #570 (line in Coconut source)
                else:  #568 (line in Coconut source)
                    _coconut_match_check_3 = False  #564 (line in Coconut source)

        if not _coconut_match_check_3:  #571 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #571 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("field" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("origin" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("args" in _coconut_match_kwargs)):  #571 (line in Coconut source)
                _coconut_match_temp_36 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("field")  #571 (line in Coconut source)
                _coconut_match_temp_37 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("origin")  #571 (line in Coconut source)
                _coconut_match_temp_38 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("args")  #571 (line in Coconut source)
                _coconut_match_set_name_field = _coconut_match_temp_36  #571 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_temp_37  #571 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_temp_38  #571 (line in Coconut source)
                if not _coconut_match_kwargs:  #571 (line in Coconut source)
                    _coconut_match_check_3 = True  #571 (line in Coconut source)
            if _coconut_match_check_3:  #571 (line in Coconut source)
                field = _coconut_match_set_name_field  #571 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #571 (line in Coconut source)
                args = _coconut_match_set_name_args  #571 (line in Coconut source)

                _coconut_where_cons_0 = constructors_of(origin)  #576 (line in Coconut source)


                if len(_coconut_where_cons_0) == 1:  #573 (line in Coconut source)
                    return _coconut_tail_call_of(_constructor)(field, _coconut_where_cons_0[0], args, origin)  #572 (line in Coconut source)
                return reduce((_coconut_op_U3c_U7c_U3e), [_command(field, con, args, origin) for con in _coconut_where_cons_0])  #574 (line in Coconut source)


        if _coconut_match_check_3 is False:  #550 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _record', _coconut_match_args, _coconut_match_kwargs)  #550 (line in Coconut source)




_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #579 (line in Coconut source)

@_coconut_tco  #584 (line in Coconut source)
def parseRecordWithModifiers(tp: TypeForm[_coconut_typevar_A_2], mods: Modifiers) -> Parser[_coconut_typevar_A_2]:  #579 (line in Coconut source)
    """
    parseRecordWithModifiers :: (Generic a, GenericParseRecord (Rep a)) => Modifiers -> Parser a
    -- parseRecord, with the options' names made in another way. To always do
    --  that for a type, define its __parseRecord__ as what this gives
    """  #584 (line in Coconut source)
    return _coconut_tail_call_of((_coconut_op_U3c_U2a_U3e))(helper, _parse_field(_Field(tp, None, mods=mods)))  #585 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseRecordWithModifiers)  #579 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #588 (line in Coconut source)

@_coconut_tco  #592 (line in Coconut source)
def parseRecord(tp: TypeForm[_coconut_typevar_A_3]) -> Parser[_coconut_typevar_A_3]:  #588 (line in Coconut source)
    """
    parseRecord :: ParseRecord a => Parser a
    -- (with --help)
    """  #592 (line in Coconut source)
    return _coconut_tail_call_of(parseRecordWithModifiers)(tp, defaultModifiers)  #593 (line in Coconut source)


# Running them:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseRecord)  #588 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #599 (line in Coconut source)

@_coconut_tco  #599 (line in Coconut source)
def _info(tp: TypeForm[_coconut_typevar_A_4], mod: Mod) -> ParserInfo[_coconut_typevar_A_4]:  #599 (line in Coconut source)
    return _coconut_tail_call_of(info)(parseRecord(tp), mod)  #599 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_info)  #599 (line in Coconut source)


@_coconut_tco  #602 (line in Coconut source)
def _prefs(mod: Mod) -> T.Any:  #602 (line in Coconut source)
    return _coconut_tail_call_of(prefs)((_coconut_op_U3c_U3e)(multiSuffix("..."), mod))  #602 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_prefs)  #602 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #605 (line in Coconut source)

@_coconut_tco  #612 (line in Coconut source)
def getRecordWith(  #605 (line in Coconut source)
    tp: TypeForm[_coconut_typevar_A_5],  #606 (line in Coconut source)
    info_mod: Mod=idm,  #607 (line in Coconut source)
    prefs_mod: Mod=idm  #608 (line in Coconut source)
    ) -> IO[_coconut_typevar_A_5]:  #609 (line in Coconut source)
    """
    getRecordWith :: (MonadIO io, ParseRecord a) => InfoMod a -> PrefsMod -> io a
    """  #612 (line in Coconut source)
    return _coconut_tail_call_of(customExecParser)(_prefs(prefs_mod), _info(tp, info_mod))  #613 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getRecordWith)  #605 (line in Coconut source)


_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #616 (line in Coconut source)

@_coconut_tco  #621 (line in Coconut source)
def getRecord(tp: TypeForm[_coconut_typevar_A_6], desc: str) -> IO[_coconut_typevar_A_6]:  #616 (line in Coconut source)
    """
    getRecord :: (MonadIO io, ParseRecord a) => Text -> io a
    -- a value of the type from the program's arguments, given what the program
    --  is. It ends the program if they're wrong, or to show the help
    """  #621 (line in Coconut source)
    return _coconut_tail_call_of(getRecordWith)(tp, header(desc))  #622 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getRecord)  #616 (line in Coconut source)


_coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #625 (line in Coconut source)

@_coconut_tco  #632 (line in Coconut source)
def getWithHelpWith(  #625 (line in Coconut source)
    tp: TypeForm[_coconut_typevar_A_7],  #626 (line in Coconut source)
    desc: str,  #627 (line in Coconut source)
    prefs_mod: Mod=idm) -> IO[(_coconut.typing.Tuple[_coconut_typevar_A_7, IO[Unit]])]:  #628 (line in Coconut source)
    """
    getWithHelpWith :: (MonadIO io, ParseRecord a) => Text -> PrefsMod -> io (a, io ())
    """  #632 (line in Coconut source)
    _coconut_where_show_help_0: IO[Unit] = handleParseResult(Failure(  #634 (line in Coconut source)
        parserFailure(  #635 (line in Coconut source)
            _prefs(idm), _info(tp, header(desc)), ShowHelpText(nothing), ())))  #636 (line in Coconut source)


    return _coconut_tail_call_of(getRecordWith(tp, header(desc), prefs_mod).__fmap__)(lambda x: (x, _coconut_where_show_help_0))  #633 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(getWithHelpWith)  #625 (line in Coconut source)


_coconut_typevar_A_8 = _coconut.typing.TypeVar("_coconut_typevar_A_8", infer_variance=True)  #641 (line in Coconut source)

@_coconut_tco  #645 (line in Coconut source)
def getWithHelp(tp: TypeForm[_coconut_typevar_A_8], desc: str) -> IO[(_coconut.typing.Tuple[_coconut_typevar_A_8, IO[Unit]])]:  #641 (line in Coconut source)
    """
    getWithHelp :: (MonadIO io, ParseRecord a) => Text -> io (a, io ())
    -- getRecord, and an action that shows the help and ends the program
    """  #645 (line in Coconut source)
    return _coconut_tail_call_of(getWithHelpWith)(tp, desc)  #646 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getWithHelp)  #641 (line in Coconut source)


_coconut_typevar_A_9 = _coconut.typing.TypeVar("_coconut_typevar_A_9", infer_variance=True)  #649 (line in Coconut source)

@_coconut_tco  #657 (line in Coconut source)
def getRecordPureWith(  #649 (line in Coconut source)
    tp: TypeForm[_coconut_typevar_A_9],  #650 (line in Coconut source)
    args: _coconut.typing.Sequence[str],  #651 (line in Coconut source)
    info_mod: Mod=idm,  #652 (line in Coconut source)
    prefs_mod: Mod=idm  #653 (line in Coconut source)
    ) -> Maybe[_coconut_typevar_A_9]:  #654 (line in Coconut source)
    """
    getRecordPureWith :: ParseRecord a => [Text] -> InfoMod a -> PrefsMod -> Maybe a
    """  #657 (line in Coconut source)
    return _coconut_tail_call_of(getParseResult)(  #658 (line in Coconut source)
        execParserPure(_prefs(prefs_mod), _info(tp, (_coconut_op_U3c_U3e)(header(""), info_mod)), list(args)))  #659 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getRecordPureWith)  #649 (line in Coconut source)


_coconut_typevar_A_10 = _coconut.typing.TypeVar("_coconut_typevar_A_10", infer_variance=True)  #663 (line in Coconut source)

@_coconut_tco  #667 (line in Coconut source)
def getRecordPure(tp: TypeForm[_coconut_typevar_A_10], args: _coconut.typing.Sequence[str]) -> Maybe[_coconut_typevar_A_10]:  #663 (line in Coconut source)
    """
    getRecordPure :: ParseRecord a => [Text] -> Maybe a
    -- getRecordPure(int, ["1"]) == Just(1)
    """  #667 (line in Coconut source)
    return _coconut_tail_call_of(getRecordPureWith)(tp, args)  #668 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getRecordPure)  #663 (line in Coconut source)


__all__ = [  #671 (line in Coconut source)
    "getRecord",  #672 (line in Coconut source)
    "getRecordWith",  #673 (line in Coconut source)
    "getWithHelp",  #674 (line in Coconut source)
    "getWithHelpWith",  #675 (line in Coconut source)
    "getRecordPure",  #676 (line in Coconut source)
    "getRecordPureWith",  #677 (line in Coconut source)
    "parseRecord",  #678 (line in Coconut source)
    "parseRecordWithModifiers",  #679 (line in Coconut source)
    "parseFields",  #680 (line in Coconut source)
    "readField",  #681 (line in Coconut source)
    "readIntegralBounded",  #682 (line in Coconut source)
    "metavarOf",  #683 (line in Coconut source)
    "Help",  #684 (line in Coconut source)
    "Default",  #685 (line in Coconut source)
    "Short",  #686 (line in Coconut source)
    "Positional",  #687 (line in Coconut source)
    "Modifiers",  #688 (line in Coconut source)
    "defaultModifiers",  #689 (line in Coconut source)
    "lispCaseModifiers",  #690 (line in Coconut source)
    "firstLetter"]  #691 (line in Coconut source)
