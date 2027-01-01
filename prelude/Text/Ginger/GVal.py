#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xcdb6e9e3

# Compiled with Coconut version 3.4.0-post_dev142
# This file was compiled from ../../../prelude-source/Text/Ginger/GVal.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Text.Ginger.GVal: what expressions in templates have as their values. A GVal
is everything that it can be used as at once: a text, HTML, a number, a list,
a function, and so on, as far as it has one of each. toGVal makes one from any
value, and fromGVal goes back.

Use ~> to make the pairs of a dict, and ~! to look up what's in one:

    dict([("name" ~> "Ada"), ("age" ~> 36)])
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



if TYPE_CHECKING:  #12 (line in Coconut source)
    import typing as T  #12 (line in Coconut source)
else:  #12 (line in Coconut source)
    try:  #12 (line in Coconut source)
        T = _coconut.typing  #12 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #12 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #12 (line in Coconut source)
from collections import abc as _abc  #13 (line in Coconut source)
from functools import cached_property  #14 (line in Coconut source)

from prelude.base.classes import asTypeOf  #16 (line in Coconut source)
from prelude.base.classes import Monadic  #16 (line in Coconut source)
from prelude.base.classes import fmap  #16 (line in Coconut source)
from prelude.base.foldable import traverse  #17 (line in Coconut source)
from prelude.base.foldable import toList as _toList  #17 (line in Coconut source)
from prelude.base.instances import defines  #18 (line in Coconut source)
from prelude.base.instances import method  #18 (line in Coconut source)
from prelude.base.show import show  #19 (line in Coconut source)
from prelude.base.show import showLitString  #19 (line in Coconut source)
from prelude.base.types import Either  #20 (line in Coconut source)
from prelude.base.types import either  #20 (line in Coconut source)
from prelude.base.types import Just  #20 (line in Coconut source)
from prelude.base.types import Left  #20 (line in Coconut source)
from prelude.base.types import Maybe  #20 (line in Coconut source)
from prelude.base.types import maybe  #20 (line in Coconut source)
from prelude.base.types import Nothing  #20 (line in Coconut source)
from prelude.base.types import nothing  #20 (line in Coconut source)
from prelude.base.types import Right  #20 (line in Coconut source)
from prelude.Data.Aeson import Array  #23 (line in Coconut source)
from prelude.Data.Aeson import Bool  #23 (line in Coconut source)
from prelude.Data.Aeson import fromJSON  #23 (line in Coconut source)
from prelude.Data.Aeson import Null  #23 (line in Coconut source)
from prelude.Data.Aeson import Number  #23 (line in Coconut source)
from prelude.Data.Aeson import Object  #23 (line in Coconut source)
from prelude.Data.Aeson import String  #23 (line in Coconut source)
from prelude.Data.Aeson import toJSON  #23 (line in Coconut source)
from prelude.Data.Aeson import Value  #23 (line in Coconut source)
from prelude.Data.Aeson.Types import Error  #26 (line in Coconut source)
from prelude.Data.Aeson.Types import Success  #26 (line in Coconut source)
from prelude.Data.ByteString import ByteString  #27 (line in Coconut source)
from prelude.Data.Fixed import Pico  #28 (line in Coconut source)
from prelude.Data.Maybe import catMaybes  #29 (line in Coconut source)
from prelude.Data.Maybe import fromMaybe  #29 (line in Coconut source)
from prelude.Data.Maybe import isJust  #29 (line in Coconut source)
from prelude.Data.Scientific import floatingOrInteger  #30 (line in Coconut source)
from prelude.Data.Scientific import isInteger  #30 (line in Coconut source)
from prelude.Data.Scientific import Scientific  #30 (line in Coconut source)
from prelude.Data.Scientific import scientific  #30 (line in Coconut source)
from prelude.Data.Scientific import toRealFloat  #30 (line in Coconut source)
from prelude.Data.Time import Day  #33 (line in Coconut source)
from prelude.Data.Time import defaultTimeLocale  #33 (line in Coconut source)
from prelude.Data.Time import formatTime  #33 (line in Coconut source)
from prelude.Data.Time import fromGregorian  #33 (line in Coconut source)
from prelude.Data.Time import LocalTime  #33 (line in Coconut source)
from prelude.Data.Time import TimeLocale  #33 (line in Coconut source)
from prelude.Data.Time import TimeOfDay  #33 (line in Coconut source)
from prelude.Data.Time import TimeZone  #33 (line in Coconut source)
from prelude.Data.Time import toGregorian  #33 (line in Coconut source)
from prelude.Data.Time import ZonedTime  #33 (line in Coconut source)
from prelude.Text.Ginger.Html import Html  #37 (line in Coconut source)
from prelude.Text.Ginger.Html import html  #37 (line in Coconut source)
from prelude.Text.Parsec import SourcePos  #38 (line in Coconut source)
from prelude.Text.Printf import FieldFormat  #39 (line in Coconut source)
from prelude.Text.Printf import formatArg  #39 (line in Coconut source)
from prelude.Text.Read import readMaybe  #40 (line in Coconut source)
from prelude.base.classes import _is_plain_tuple  # NOQA (private)  #41 (line in Coconut source)
from prelude.typevars import TypeForm  #42 (line in Coconut source)
from prelude.util import type_parts  #43 (line in Coconut source)


#: a function's arguments, some with names
if TYPE_CHECKING:  #49 (line in Coconut source)
    Arguments = _coconut.TypeAliasType("Arguments", '_coconut.typing.Sequence[(_coconut.typing.Tuple[Maybe[str], GVal])]')  # type: _coconut.typing.TypeAlias  #49 (line in Coconut source)
else:  #49 (line in Coconut source)
    Arguments = _coconut_type_alias('Arguments', '_coconut.typing.Sequence[(_coconut.typing.Tuple[Maybe[str], GVal])]', _coconut.globals())  #49 (line in Coconut source)

if TYPE_CHECKING:  #50 (line in Coconut source)
    Function = _coconut.TypeAliasType("Function", '_coconut.typing.Callable[[Arguments], T.Any]')  # type: _coconut.typing.TypeAlias  #50 (line in Coconut source)
else:  #50 (line in Coconut source)
    Function = _coconut_type_alias('Function', '_coconut.typing.Callable[[Arguments], T.Any]', _coconut.globals())  #50 (line in Coconut source)



class _Later(_coconut.NamedTuple("_Later", [("value", '_coconut.typing.Callable[[], T.Any]')])):  #53 (line in Coconut source)
    """A field of a GVal that's only worked out if it's used."""  #54 (line in Coconut source)


    __slots__ = ()  #53 (line in Coconut source)
    _coconut_is_data = True  #53 (line in Coconut source)
    __match_args__ = ('value',)  #53 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #53 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #53 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #53 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #53 (line in Coconut source)
    def __eq__(self, other):  #53 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #53 (line in Coconut source)
    def __hash__(self):  #53 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #53 (line in Coconut source)
    if not TYPE_CHECKING:  #53 (line in Coconut source)
        value: _coconut.typing.Callable[[], T.Any]  #53 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #53 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #53 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #53 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #53 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #53 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (value,) = _coconut.data_field_getters(1)  #53 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #53 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('value',))  #53 (line in Coconut source)

_MISSING = {  #57 (line in Coconut source)
    "asList": nothing,  #58 (line in Coconut source)
    "asDictItems": nothing,  #59 (line in Coconut source)
    "asLookup": nothing,  #60 (line in Coconut source)
    "asText": "",  #61 (line in Coconut source)
    "asBytes": nothing,  #62 (line in Coconut source)
    "asBoolean": False,  #63 (line in Coconut source)
    "asNumber": nothing,  #64 (line in Coconut source)
    "asFunction": nothing,  #65 (line in Coconut source)
    "length": nothing,  #66 (line in Coconut source)
    "isNull": False,  #67 (line in Coconut source)
    "asJSON": nothing}  #68 (line in Coconut source)


class GVal():  #72 (line in Coconut source)
    """
    data GVal m
    -- a value as everything that it can be. Each field can be given to GVal,
    --  and those that aren't are as they'd be for a value that's nothing but
    --  text, whose HTML is the text, escaped. g._replace(asText="…") is
    --  another GVal with some of the fields changed.
    """  #79 (line in Coconut source)

    def __init__(self, **fields: T.Any) -> None:  #81 (line in Coconut source)
        self._given = fields  # NOQA (the only time)  #82 (line in Coconut source)


    def _replace(self, **fields: T.Any) -> GVal:  #84 (line in Coconut source)
        return GVal(**self._given, **fields) if (  #84 (line in Coconut source)
            not fields.keys() & self._given.keys()  #85 (line in Coconut source)
            ) else GVal(**{**self._given, **fields})  #86 (line in Coconut source)


    @_coconut_tco  #88 (line in Coconut source)
    def _field(self, name: str) -> T.Any:  #88 (line in Coconut source)
        _coconut_where_given_0 = self._given[name] if name in self._given else _MISSING[name]  #90 (line in Coconut source)

        if (_coconut.isinstance)(_coconut_where_given_0, _Later):  #89 (line in Coconut source)
            return _coconut_tail_call_of(_coconut_where_given_0.value)()  #89 (line in Coconut source)
        return _coconut_where_given_0  #89 (line in Coconut source)


    @cached_property  #92 (line in Coconut source)
    @_coconut_tco  #93 (line in Coconut source)
    @_coconut_lazy_annotated_method  #93 (line in Coconut source)
    def asList(self) -> Maybe[_coconut.typing.Sequence[GVal]]:  #93 (line in Coconut source)
        return _coconut_tail_call_of(self._field)("asList")  #93 (line in Coconut source)


    @cached_property  #95 (line in Coconut source)
    @_coconut_tco  #96 (line in Coconut source)
    @_coconut_lazy_annotated_method  #96 (line in Coconut source)
    def asDictItems(self) -> Maybe[_coconut.typing.Sequence[(_coconut.typing.Tuple[str, GVal])]]:  #96 (line in Coconut source)
        return _coconut_tail_call_of(self._field)("asDictItems")  #96 (line in Coconut source)


    @cached_property  #98 (line in Coconut source)
    @_coconut_tco  #99 (line in Coconut source)
    @_coconut_lazy_annotated_method  #99 (line in Coconut source)
    def asLookup(self) -> Maybe[_coconut.typing.Callable[[str], Maybe[GVal]]]:  #99 (line in Coconut source)
        return _coconut_tail_call_of(self._field)("asLookup")  #99 (line in Coconut source)


    @cached_property  #101 (line in Coconut source)
    @_coconut_tco  #102 (line in Coconut source)
    @_coconut_lazy_annotated_method  #102 (line in Coconut source)
    def asHtml(self) -> Html:  #102 (line in Coconut source)
        if "asHtml" in self._given:  #103 (line in Coconut source)
            return _coconut_tail_call_of(self._field)("asHtml")  #103 (line in Coconut source)
        return _coconut_tail_call_of(html)(self.asText)  #103 (line in Coconut source)


    @cached_property  #106 (line in Coconut source)
    @_coconut_tco  #107 (line in Coconut source)
    @_coconut_lazy_annotated_method  #107 (line in Coconut source)
    def asText(self) -> str:  #107 (line in Coconut source)
        return _coconut_tail_call_of(self._field)("asText")  #107 (line in Coconut source)


    @cached_property  #109 (line in Coconut source)
    @_coconut_tco  #110 (line in Coconut source)
    @_coconut_lazy_annotated_method  #110 (line in Coconut source)
    def asBytes(self) -> Maybe[bytes]:  #110 (line in Coconut source)
        return _coconut_tail_call_of(self._field)("asBytes")  #110 (line in Coconut source)


    @cached_property  #112 (line in Coconut source)
    @_coconut_tco  #113 (line in Coconut source)
    @_coconut_lazy_annotated_method  #113 (line in Coconut source)
    def asBoolean(self) -> bool:  #113 (line in Coconut source)
        return _coconut_tail_call_of(self._field)("asBoolean")  #113 (line in Coconut source)


    @cached_property  #115 (line in Coconut source)
    @_coconut_tco  #116 (line in Coconut source)
    @_coconut_lazy_annotated_method  #116 (line in Coconut source)
    def asNumber(self) -> Maybe[Scientific]:  #116 (line in Coconut source)
        return _coconut_tail_call_of(self._field)("asNumber")  #116 (line in Coconut source)


    @cached_property  #118 (line in Coconut source)
    @_coconut_tco  #119 (line in Coconut source)
    @_coconut_lazy_annotated_method  #119 (line in Coconut source)
    def asFunction(self) -> Maybe[Function]:  #119 (line in Coconut source)
        return _coconut_tail_call_of(self._field)("asFunction")  #119 (line in Coconut source)


    @cached_property  #121 (line in Coconut source)
    @_coconut_tco  #122 (line in Coconut source)
    @_coconut_lazy_annotated_method  #122 (line in Coconut source)
    def length(self) -> Maybe[int]:  #122 (line in Coconut source)
        return _coconut_tail_call_of(self._field)("length")  #122 (line in Coconut source)


    @cached_property  #124 (line in Coconut source)
    @_coconut_tco  #125 (line in Coconut source)
    @_coconut_lazy_annotated_method  #125 (line in Coconut source)
    def isNull(self) -> bool:  #125 (line in Coconut source)
        return _coconut_tail_call_of(self._field)("isNull")  #125 (line in Coconut source)


    @cached_property  #127 (line in Coconut source)
    @_coconut_tco  #128 (line in Coconut source)
    @_coconut_lazy_annotated_method  #128 (line in Coconut source)
    def asJSON(self) -> Maybe[Value]:  #128 (line in Coconut source)
        return _coconut_tail_call_of(self._field)("asJSON")  #128 (line in Coconut source)


    @staticmethod  #130 (line in Coconut source)
    def __def__() -> GVal:  #131 (line in Coconut source)
        return null  #131 (line in Coconut source)


    def __toGVal__(self) -> GVal:  #133 (line in Coconut source)
        return self  #133 (line in Coconut source)


    def __toHtml__(self) -> Html:  #135 (line in Coconut source)
        return self.asHtml  #135 (line in Coconut source)


    @_coconut_tco  #137 (line in Coconut source)
    def __toJSON__(self) -> Value:  #137 (line in Coconut source)
        if self.isNull:  #138 (line in Coconut source)
            return _coconut_tail_call_of(Null)()  #138 (line in Coconut source)
        if (isinstance)(self.asJSON, Just):  #139 (line in Coconut source)
            return self.asJSON.x  #139 (line in Coconut source)
        if (isinstance)(self.asList, Just):  #140 (line in Coconut source)
            return _coconut_tail_call_of(Array)(tuple(map(toJSON, self.asList.x)))  #140 (line in Coconut source)
        if (isinstance)(self.asDictItems, Just):  #141 (line in Coconut source)
            return _coconut_tail_call_of(Object)(frozendict(  #141 (line in Coconut source)
                    ((key, toJSON(value)) for key, value in self.asDictItems.x)))  #142 (line in Coconut source)
        if (isinstance)(self.asNumber, Just):  #144 (line in Coconut source)
            return _coconut_tail_call_of(Number)(self.asNumber.x)  #144 (line in Coconut source)
        return _coconut_tail_call_of(String)(self.asText)  #145 (line in Coconut source)


    @_coconut_tco  #148 (line in Coconut source)
    def __formatArg__(self, fmt: FieldFormat) -> str:  #148 (line in Coconut source)
        _coconut_where_number_0 = fromMaybe(Scientific(0), self.asNumber)  #155 (line in Coconut source)

        if fmt.fmtChar in "sv":  #150 (line in Coconut source)
            return _coconut_tail_call_of(formatArg)(self.asText, fmt._replace(fmtChar="s", fmtPrecision=nothing))  #149 (line in Coconut source)
        if fmt.fmtChar == "c":  #151 (line in Coconut source)
            return _coconut_tail_call_of(formatArg)(self.asText, fmt)  #151 (line in Coconut source)
        if fmt.fmtChar in "fFgGeE":  #152 (line in Coconut source)
            return _coconut_tail_call_of(formatArg)(toRealFloat(_coconut_where_number_0), fmt)  #152 (line in Coconut source)
        return _coconut_tail_call_of(formatArg)(round(_coconut_where_number_0), fmt)  #153 (line in Coconut source)


    @_coconut_tco  #157 (line in Coconut source)
    def __show__(self) -> str:  #157 (line in Coconut source)
        if self.isNull:  #158 (line in Coconut source)
            return "null"  #158 (line in Coconut source)
        if isJust(self.asFunction):  #159 (line in Coconut source)
            return "<<function>>"  #159 (line in Coconut source)
        if (isinstance)(self.asDictItems, Just):  #161 (line in Coconut source)
            return f"{{{_shown_items(self.asDictItems.x, fromMaybe([], self.asList))}}}"  #160 (line in Coconut source)
        if (isinstance)(self.asList, Just):  #162 (line in Coconut source)
            return "[" + ", ".join(map(show, self.asList.x)) + "]"  #162 (line in Coconut source)
        if (isinstance)(self.asNumber, Just):  #164 (line in Coconut source)
            return _coconut_tail_call_of(_shown_number)(self.asNumber.x)  #164 (line in Coconut source)
        return _coconut_tail_call_of(showLitString)(self.asText)  #165 (line in Coconut source)


    @_coconut_tco  #168 (line in Coconut source)
    def __repr__(self) -> str:  #168 (line in Coconut source)
        return _coconut_tail_call_of(self.__show__)()  #168 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #168 (line in Coconut source)

def _shown_items(items: _coconut.typing.Sequence[(_coconut.typing.Tuple[str, GVal])], more: _coconut.typing.Sequence[GVal]) -> str:  #171 (line in Coconut source)
    return ", ".join((  #171 (line in Coconut source)
        *(f"{show(key)}: {show(value)}" for key, value in items),  #172 (line in Coconut source)
        *(f"{i}: {show(value)}" for i, value in enumerate(more))))  #173 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_shown_items)  #171 (line in Coconut source)


@_coconut_tco  #177 (line in Coconut source)
def _shown_number(x: Scientific) -> str:  #177 (line in Coconut source)
    if isInteger(x):  #178 (line in Coconut source)
        return str(int(x))  #178 (line in Coconut source)
    return _coconut_tail_call_of(show)(x)  #178 (line in Coconut source)


#: def :: GVal m, the value that is nothing at all
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_shown_number)  #177 (line in Coconut source)


null = GVal(isNull=True)  #182 (line in Coconut source)


@_coconut_tco  #185 (line in Coconut source)
def _items(g: GVal) -> _coconut.typing.Sequence[GVal]:  #185 (line in Coconut source)
    return _coconut_tail_call_of(fromMaybe)([], g.asList)  #185 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_items)  #185 (line in Coconut source)


@_coconut_tco  #188 (line in Coconut source)
def _pairs(g: GVal) -> _coconut.typing.Sequence[(_coconut.typing.Tuple[str, GVal])]:  #188 (line in Coconut source)
    return _coconut_tail_call_of(fromMaybe)([], g.asDictItems)  #188 (line in Coconut source)


# Making them:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_pairs)  #188 (line in Coconut source)


if TYPE_CHECKING:  #194 (line in Coconut source)
    @_coconut_tco  #194 (line in Coconut source)
    def toGVal(x: T.Any) -> GVal:  #194 (line in Coconut source)
        """
    toGVal :: ToGVal m a => a -> GVal m
    -- instances define __toGVal__. A type that has none, but that can be
    --  turned into JSON, as any record can, is what that JSON is; and lists and
    --  dicts are only looked into when something's done with them.
    """  #194 (line in Coconut source)

        _coconut_case_fields_0 = _coconut_match_fields(None, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #205 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #206 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(GVal, _coconut.typing.cast(GVal, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #202 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_0):  #202 (line in Coconut source)
            _coconut_case_x_0 = x  #202 (line in Coconut source)
            return _coconut_case_x_0  #202 (line in Coconut source)
        _coconut_case_x_1 = x  #203 (line in Coconut source)
        if (defines)(_coconut_case_x_1, "__toGVal__"):  #203 (line in Coconut source)
            return method(_coconut_case_x_1, "__toGVal__")()  #203 (line in Coconut source)
        _coconut_case_item_0 = x  #204 (line in Coconut source)
        if _coconut.bool():  #204 (line in Coconut source)
            return null  #204 (line in Coconut source)
        _coconut_case_instance_1 = _coconut.instance_of(Nothing, _coconut.typing.cast(Nothing, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #205 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_1):  #205 (line in Coconut source)
            return null._replace(asJSON=Just(Null()))  #205 (line in Coconut source)
        if _coconut.isinstance(x, Just):  #206 (line in Coconut source)
            _coconut_case_x_2 = _coconut_sentinel  #206 (line in Coconut source)
            return toGVal(_coconut_case_x_2)  #206 (line in Coconut source)
        if _coconut.isinstance(x, str):  #207 (line in Coconut source)
            _coconut_case_x_3 = _coconut_sentinel  #207 (line in Coconut source)
            return GVal(  #207 (line in Coconut source)
                asText=_coconut_case_x_3,  #208 (line in Coconut source)
                asBytes=_Later(lambda: Just(_coconut_case_x_3.encode())),  #209 (line in Coconut source)
                asBoolean=_coconut_case_x_3 != "",  #210 (line in Coconut source)
                asNumber=_Later(lambda: _number_in(_coconut_case_x_3)))  #211 (line in Coconut source)
        if _coconut.isinstance(x, bool):  #213 (line in Coconut source)
            _coconut_case_x_4 = _coconut_sentinel  #213 (line in Coconut source)
            return GVal(  #213 (line in Coconut source)
                asText="1" if _coconut_case_x_4 else "",  #214 (line in Coconut source)
                asBytes=Just(b"1" if _coconut_case_x_4 else b"0"),  #215 (line in Coconut source)
                asBoolean=_coconut_case_x_4,  #216 (line in Coconut source)
                asNumber=Just(Scientific(int(_coconut_case_x_4))),  #217 (line in Coconut source)
                asJSON=Just(Bool(_coconut_case_x_4)))  #218 (line in Coconut source)
        if _coconut.isinstance(x, int):  #220 (line in Coconut source)
            _coconut_case_x_5 = _coconut_sentinel  #220 (line in Coconut source)
            return _numeric(Scientific(_coconut_case_x_5), _Later(lambda: str(_coconut_case_x_5)))  #220 (line in Coconut source)
        if _coconut.isinstance(x, float):  #221 (line in Coconut source)
            _coconut_case_x_6 = _coconut_sentinel  #221 (line in Coconut source)
            return _from_float(_coconut_case_x_6)  #221 (line in Coconut source)
        _coconut_case_instance_2 = _coconut.instance_of(Scientific, _coconut.typing.cast(Scientific, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #222 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_2):  #222 (line in Coconut source)
            _coconut_case_x_7 = _coconut_sentinel  #222 (line in Coconut source)
            return _numeric(_coconut_case_x_7, _Later(lambda: scientificToText(_coconut_case_x_7)))  #222 (line in Coconut source)
        _coconut_case_instance_3 = _coconut.instance_of(Html, _coconut.typing.cast(Html, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #223 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_3):  #223 (line in Coconut source)
            _coconut_case_x_8 = _coconut_sentinel  #223 (line in Coconut source)
            return GVal(  #223 (line in Coconut source)
                asHtml=_coconut_case_x_8,  #224 (line in Coconut source)
                asText=_coconut_case_x_8.unHtml,  #225 (line in Coconut source)
                asBoolean=_coconut_case_x_8.unHtml != "",  #226 (line in Coconut source)
                asNumber=_Later(lambda: _number_in(_coconut_case_x_8.unHtml)))  #227 (line in Coconut source)
        _coconut_case_item_1 = x  #229 (line in Coconut source)
        if _coconut.bool():  #229 (line in Coconut source)
            _coconut_case_x_9 = _coconut_sentinel  #229 (line in Coconut source)
            _coconut_where_text_0 = _coconut_case_x_9.decode(errors="replace")  #235 (line in Coconut source)
            return GVal(  #229 (line in Coconut source)
                asText=_coconut_where_text_0,  #230 (line in Coconut source)
                asBytes=Just(bytes(_coconut_case_x_9)),  #231 (line in Coconut source)
                asBoolean=len(_coconut_case_x_9) > 0,  #232 (line in Coconut source)
                asNumber=_Later(lambda: _number_in(_coconut_where_text_0)))  #233 (line in Coconut source)

        _coconut_case_instance_4 = _coconut.instance_of(Value, _coconut.typing.cast(Value, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #236 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_4):  #236 (line in Coconut source)
            _coconut_case_x_10 = _coconut_sentinel  #236 (line in Coconut source)
            return _from_json(_coconut_case_x_10)._replace(asJSON=Just(_coconut_case_x_10))  #236 (line in Coconut source)
        _coconut_case_instance_5 = _coconut.instance_of(Day, _coconut.typing.cast(Day, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #237 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_5):  #237 (line in Coconut source)
            _coconut_case_x_11 = _coconut_sentinel  #237 (line in Coconut source)
            _coconut_where_parts_0 = dayToDict(_coconut_case_x_11)  #242 (line in Coconut source)
            return orderedDict(_coconut_where_parts_0)._replace(  #237 (line in Coconut source)
                **_as_text(formatTime(defaultTimeLocale, "%0Y-%m-%d", _coconut_case_x_11)),  #238 (line in Coconut source)
                asNumber=Just(Scientific(_coconut_case_x_11.toModifiedJulianDay)),  #239 (line in Coconut source)
                asList=Just([value for _, value in _coconut_where_parts_0]))  #240 (line in Coconut source)

        _coconut_case_instance_6 = _coconut.instance_of(TimeOfDay, _coconut.typing.cast(TimeOfDay, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #243 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_6):  #243 (line in Coconut source)
            _coconut_case_x_12 = _coconut_sentinel  #243 (line in Coconut source)
            _coconut_where_parts_1 = timeToDict(_coconut_case_x_12)  #247 (line in Coconut source)
            return orderedDict(_coconut_where_parts_1)._replace(  #243 (line in Coconut source)
                **_as_text(formatTime(defaultTimeLocale, "%H:%M:%S", _coconut_case_x_12)),  #244 (line in Coconut source)
                asList=Just([value for _, value in _coconut_where_parts_1]))  #245 (line in Coconut source)

        _coconut_case_instance_7 = _coconut.instance_of(LocalTime, _coconut.typing.cast(LocalTime, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #248 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_7):  #248 (line in Coconut source)
            _coconut_case_x_13 = _coconut_sentinel  #248 (line in Coconut source)
            _coconut_where_parts_2 = localTimeToDict(_coconut_case_x_13)  #254 (line in Coconut source)
            return orderedDict(  #248 (line in Coconut source)
                [*_coconut_where_parts_2, ((_coconut_op_U7e_U3e)("date", _coconut_case_x_13.localDay)), ((_coconut_op_U7e_U3e)("time", _coconut_case_x_13.localTimeOfDay))]  #249 (line in Coconut source)
                )._replace(  #250 (line in Coconut source)
                **_as_text(formatTime(defaultTimeLocale, "%0Y-%m-%d %H:%M:%S", _coconut_case_x_13)),  #251 (line in Coconut source)
                asList=Just([value for _, value in _coconut_where_parts_2]))  #252 (line in Coconut source)

        _coconut_case_instance_8 = _coconut.instance_of(TimeZone, _coconut.typing.cast(TimeZone, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #255 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_8):  #255 (line in Coconut source)
            _coconut_case_x_14 = _coconut_sentinel  #255 (line in Coconut source)
            return dict(timeZoneToDict(_coconut_case_x_14))  #255 (line in Coconut source)
        _coconut_case_instance_9 = _coconut.instance_of(ZonedTime, _coconut.typing.cast(ZonedTime, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #256 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_9):  #256 (line in Coconut source)
            _coconut_case_x_15 = _coconut_sentinel  #256 (line in Coconut source)
            return dict(zonedTimeToDict(_coconut_case_x_15))._replace(  #256 (line in Coconut source)
                **_as_text(formatTime(defaultTimeLocale, "%0Y-%m-%d %H:%M:%S%z", _coconut_case_x_15)))  #257 (line in Coconut source)
        _coconut_case_instance_10 = _coconut.instance_of(TimeLocale, _coconut.typing.cast(TimeLocale, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #259 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_10):  #259 (line in Coconut source)
            _coconut_case_x_16 = _coconut_sentinel  #259 (line in Coconut source)
            return dict(timeLocaleToDict(_coconut_case_x_16))._replace(  #259 (line in Coconut source)
                **_as_text(formatTime(  #260 (line in Coconut source)
                    _coconut_case_x_16, "%c", LocalTime(fromGregorian(2000, 1, 1), TimeOfDay(13, 15, 0)))))  #261 (line in Coconut source)
        _coconut_case_instance_11 = _coconut.instance_of(SourcePos, _coconut.typing.cast(SourcePos, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #264 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_11):  #264 (line in Coconut source)
            _coconut_case_x_17 = _coconut_sentinel  #264 (line in Coconut source)
            return dict([  #264 (line in Coconut source)
                ((_coconut_op_U7e_U3e)("name", _coconut_case_x_17.sourceName)),  #265 (line in Coconut source)
                ((_coconut_op_U7e_U3e)("line", _coconut_case_x_17.sourceLine)),  #266 (line in Coconut source)
                ((_coconut_op_U7e_U3e)("column", _coconut_case_x_17.sourceColumn))])  #267 (line in Coconut source)
        _coconut_case_instance_12 = _coconut.instance_of(_abc.Mapping, _coconut.typing.cast(_abc.Mapping, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #269 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_12):  #269 (line in Coconut source)
            _coconut_case_x_18 = _coconut_sentinel  #269 (line in Coconut source)
            return _from_dict(  #269 (line in Coconut source)
                [(str(key), value) for key, value in _coconut_case_x_18.items()])  #270 (line in Coconut source)
        _coconut_case_x_19 = _coconut_sentinel  #272 (line in Coconut source)
        if _is_plain_tuple(_coconut_case_x_19) or (isinstance)(_coconut_case_x_19, (list, _abc.Iterator)):  #272 (line in Coconut source)
            return _from_list(_coconut_case_x_19)  #272 (line in Coconut source)
        _coconut_case_x_20 = _coconut_sentinel  #273 (line in Coconut source)
        if (defines)(_coconut_case_x_20, "__toJSON__") or (hasattr)(_coconut_case_x_20, "_fields"):  #273 (line in Coconut source)
            return _from_json(toJSON(_coconut_case_x_20))  #273 (line in Coconut source)
        _coconut_case_x_21 = _coconut_sentinel  #274 (line in Coconut source)
        if (defines)(_coconut_case_x_21, "__toList__"):  #274 (line in Coconut source)
            return _from_list(_toList(_coconut_case_x_21))  #274 (line in Coconut source)
        _coconut_case_instance_13 = _coconut.instance_of(_abc.Iterable, _coconut.typing.cast(_abc.Iterable, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #275 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_13):  #275 (line in Coconut source)
            _coconut_case_x_22 = _coconut_sentinel  #275 (line in Coconut source)
            return _from_list(_coconut_case_x_22)  #275 (line in Coconut source)
        _coconut_case_x_23 = _coconut_sentinel  #276 (line in Coconut source)
        raise TypeError(f"no ToGVal instance for {type(_coconut_case_x_23).__name__}")  #277 (line in Coconut source)


else:  #194 (line in Coconut source)
    @_coconut_tco  #194 (line in Coconut source)
    @_coconut_match_params('0 x', {"x": 'T.Any', "return": 'GVal'})  #194 (line in Coconut source)
    def toGVal(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #194 (line in Coconut source)
        """
    toGVal :: ToGVal m a => a -> GVal m
    -- instances define __toGVal__. A type that has none, but that can be
    --  turned into JSON, as any record can, is what that JSON is; and lists and
    --  dicts are only looked into when something's done with them.
    """  #194 (line in Coconut source)
        while True:  #194 (line in Coconut source)

            _coconut_match_check_0 = False  # type: _coconut.bool  #194 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #194 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #194 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #194 (line in Coconut source)
            if not _coconut_match_check_0:  #202 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #202 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #202 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #202 (line in Coconut source)
                    if (_coconut.isinstance)(_coconut_match_temp_0, GVal):  #202 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_0  #202 (line in Coconut source)
                        if not _coconut_match_kwargs:  #202 (line in Coconut source)
                            _coconut_match_check_0 = True  #202 (line in Coconut source)
                if _coconut_match_check_0:  #202 (line in Coconut source)
                    x = _coconut_match_set_name_x  #202 (line in Coconut source)

                    return x  #202 (line in Coconut source)

            if not _coconut_match_check_0:  #203 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #203 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #203 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #203 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_1  #203 (line in Coconut source)
                    if not _coconut_match_kwargs:  #203 (line in Coconut source)
                        _coconut_match_check_0 = True  #203 (line in Coconut source)
                if _coconut_match_check_0:  #203 (line in Coconut source)
                    x = _coconut_match_set_name_x  #203 (line in Coconut source)
                    if (defines)(x, "__toGVal__"):  #203 (line in Coconut source)

                        return _coconut_tail_call_of(method(x, "__toGVal__"))()  #203 (line in Coconut source)
                    else:  #203 (line in Coconut source)
                        _coconut_match_check_0 = False  #203 (line in Coconut source)

            if not _coconut_match_check_0:  #204 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #204 (line in Coconut source)
                if _coconut_match_args_len == 1:  #204 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_args[0]  #204 (line in Coconut source)
                    if not _coconut_match_kwargs:  #204 (line in Coconut source)
                        _coconut_match_check_0 = True  #204 (line in Coconut source)
                if _coconut_match_check_0:  #204 (line in Coconut source)
                    _coconut_match_check_0 = False  #204 (line in Coconut source)
                    if not _coconut_match_check_0:  #204 (line in Coconut source)
                        if _coconut_match_temp_2 is None:  #204 (line in Coconut source)
                            _coconut_match_check_0 = True  #204 (line in Coconut source)

                    if not _coconut_match_check_0:  #204 (line in Coconut source)
                        if _coconut_match_temp_2 == ():  #204 (line in Coconut source)
                            _coconut_match_check_0 = True  #204 (line in Coconut source)

                if _coconut_match_check_0:  #204 (line in Coconut source)

                    return null  #204 (line in Coconut source)

            if not _coconut_match_check_0:  #205 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #205 (line in Coconut source)
                if _coconut_match_args_len == 1:  #205 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_args[0]  #205 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_3, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #205 (line in Coconut source)
                        _coconut_match_temp_4 = _coconut_match_fields(_coconut_match_temp_3, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #205 (line in Coconut source)
                        if _coconut_match_temp_4 is not None:  #205 (line in Coconut source)
                            if not _coconut_match_kwargs:  #205 (line in Coconut source)
                                _coconut_match_check_0 = True  #205 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_4 is None:  #205 (line in Coconut source)
                            _coconut_match_check_0 = None  #205 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_3, Nothing, 'Nothing', 0, ())  #205 (line in Coconut source)
                if _coconut_match_check_0:  #205 (line in Coconut source)

                    return _coconut_tail_call_of(null._replace)(asJSON=Just(Null()))  #205 (line in Coconut source)

            if not _coconut_match_check_0:  #206 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #206 (line in Coconut source)
                if _coconut_match_args_len == 1:  #206 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_args[0]  #206 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_5, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #206 (line in Coconut source)
                        _coconut_match_temp_6 = _coconut_match_fields(_coconut_match_temp_5, Just, 'Just', 1)  # type: _coconut_matched_fields  #206 (line in Coconut source)
                        if _coconut_match_temp_6 is not None:  #206 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_6[0]  #206 (line in Coconut source)
                            if not _coconut_match_kwargs:  #206 (line in Coconut source)
                                _coconut_match_check_0 = True  #206 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_6 is None:  #206 (line in Coconut source)
                            _coconut_match_check_0 = None  #206 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_5, Just, 'Just', 1, ())  #206 (line in Coconut source)
                if _coconut_match_check_0:  #206 (line in Coconut source)
                    x = _coconut_match_set_name_x  #206 (line in Coconut source)

                    try:  #206 (line in Coconut source)
                        _coconut_tre_check_0 = toGVal is _coconut_recursive_func_0  #206 (line in Coconut source)
                    except _coconut.NameError:  #206 (line in Coconut source)
                        _coconut_tre_check_0 = False  #206 (line in Coconut source)
                    if not TYPE_CHECKING and _coconut_tre_check_0:  #206 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = (x,), {}  #206 (line in Coconut source)
                        continue  #206 (line in Coconut source)
                    else:  #206 (line in Coconut source)
                        return _coconut_tail_call_of(toGVal)(x)  #206 (line in Coconut source)


            if not _coconut_match_check_0:  #207 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #207 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #207 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #207 (line in Coconut source)
                    if (_coconut.isinstance)(_coconut_match_temp_7, str):  #207 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_7  #207 (line in Coconut source)
                        if not _coconut_match_kwargs:  #207 (line in Coconut source)
                            _coconut_match_check_0 = True  #207 (line in Coconut source)
                if _coconut_match_check_0:  #207 (line in Coconut source)
                    x = _coconut_match_set_name_x  #207 (line in Coconut source)

                    return GVal(  #207 (line in Coconut source)
                        asText=x,  #208 (line in Coconut source)
                        asBytes=_Later(lambda: Just(x.encode())),  #209 (line in Coconut source)
                        asBoolean=x != "",  #210 (line in Coconut source)
                        asNumber=_Later(lambda: _number_in(x)))  #211 (line in Coconut source)

            if not _coconut_match_check_0:  #213 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #213 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #213 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #213 (line in Coconut source)
                    if (_coconut.isinstance)(_coconut_match_temp_8, bool):  #213 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_8  #213 (line in Coconut source)
                        if not _coconut_match_kwargs:  #213 (line in Coconut source)
                            _coconut_match_check_0 = True  #213 (line in Coconut source)
                if _coconut_match_check_0:  #213 (line in Coconut source)
                    x = _coconut_match_set_name_x  #213 (line in Coconut source)

                    return GVal(  #213 (line in Coconut source)
                        asText="1" if x else "",  #214 (line in Coconut source)
                        asBytes=Just(b"1" if x else b"0"),  #215 (line in Coconut source)
                        asBoolean=x,  #216 (line in Coconut source)
                        asNumber=Just(Scientific(int(x))),  #217 (line in Coconut source)
                        asJSON=Just(Bool(x)))  #218 (line in Coconut source)

            if not _coconut_match_check_0:  #220 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #220 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #220 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #220 (line in Coconut source)
                    if (_coconut.isinstance)(_coconut_match_temp_9, int):  #220 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_9  #220 (line in Coconut source)
                        if not _coconut_match_kwargs:  #220 (line in Coconut source)
                            _coconut_match_check_0 = True  #220 (line in Coconut source)
                if _coconut_match_check_0:  #220 (line in Coconut source)
                    x = _coconut_match_set_name_x  #220 (line in Coconut source)

                    return _coconut_tail_call_of(_numeric)(Scientific(x), _Later(lambda: str(x)))  #220 (line in Coconut source)

            if not _coconut_match_check_0:  #221 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #221 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #221 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #221 (line in Coconut source)
                    if (_coconut.isinstance)(_coconut_match_temp_10, float):  #221 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_10  #221 (line in Coconut source)
                        if not _coconut_match_kwargs:  #221 (line in Coconut source)
                            _coconut_match_check_0 = True  #221 (line in Coconut source)
                if _coconut_match_check_0:  #221 (line in Coconut source)
                    x = _coconut_match_set_name_x  #221 (line in Coconut source)

                    return _coconut_tail_call_of(_from_float)(x)  #221 (line in Coconut source)

            if not _coconut_match_check_0:  #222 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #222 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #222 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #222 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_11, Scientific):  #222 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_11  #222 (line in Coconut source)
                        if not _coconut_match_kwargs:  #222 (line in Coconut source)
                            _coconut_match_check_0 = True  #222 (line in Coconut source)
                if _coconut_match_check_0:  #222 (line in Coconut source)
                    x = _coconut_match_set_name_x  #222 (line in Coconut source)

                    return _coconut_tail_call_of(_numeric)(x, _Later(lambda: scientificToText(x)))  #222 (line in Coconut source)

            if not _coconut_match_check_0:  #223 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #223 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #223 (line in Coconut source)
                    _coconut_match_temp_12 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #223 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_12, Html):  #223 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_12  #223 (line in Coconut source)
                        if not _coconut_match_kwargs:  #223 (line in Coconut source)
                            _coconut_match_check_0 = True  #223 (line in Coconut source)
                if _coconut_match_check_0:  #223 (line in Coconut source)
                    x = _coconut_match_set_name_x  #223 (line in Coconut source)

                    return GVal(  #223 (line in Coconut source)
                        asHtml=x,  #224 (line in Coconut source)
                        asText=x.unHtml,  #225 (line in Coconut source)
                        asBoolean=x.unHtml != "",  #226 (line in Coconut source)
                        asNumber=_Later(lambda: _number_in(x.unHtml)))  #227 (line in Coconut source)

            if not _coconut_match_check_0:  #229 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #229 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #229 (line in Coconut source)
                    _coconut_match_temp_13 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #229 (line in Coconut source)
                    if (_coconut.isinstance)(_coconut_match_temp_13, (bytes, bytearray)):  #229 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_13  #229 (line in Coconut source)
                        if not _coconut_match_kwargs:  #229 (line in Coconut source)
                            _coconut_match_check_0 = True  #229 (line in Coconut source)
                if _coconut_match_check_0:  #229 (line in Coconut source)
                    x = _coconut_match_set_name_x  #229 (line in Coconut source)

                    _coconut_where_text_0 = x.decode(errors="replace")  #235 (line in Coconut source)
                    return GVal(  #229 (line in Coconut source)
                        asText=_coconut_where_text_0,  #230 (line in Coconut source)
                        asBytes=Just(bytes(x)),  #231 (line in Coconut source)
                        asBoolean=len(x) > 0,  #232 (line in Coconut source)
                        asNumber=_Later(lambda: _number_in(_coconut_where_text_0)))  #233 (line in Coconut source)


            if not _coconut_match_check_0:  #236 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #236 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #236 (line in Coconut source)
                    _coconut_match_temp_14 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #236 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_14, Value):  #236 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_14  #236 (line in Coconut source)
                        if not _coconut_match_kwargs:  #236 (line in Coconut source)
                            _coconut_match_check_0 = True  #236 (line in Coconut source)
                if _coconut_match_check_0:  #236 (line in Coconut source)
                    x = _coconut_match_set_name_x  #236 (line in Coconut source)

                    return _coconut_tail_call_of(_from_json(x)._replace)(asJSON=Just(x))  #236 (line in Coconut source)

            if not _coconut_match_check_0:  #237 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #237 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #237 (line in Coconut source)
                    _coconut_match_temp_15 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #237 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_15, Day):  #237 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_15  #237 (line in Coconut source)
                        if not _coconut_match_kwargs:  #237 (line in Coconut source)
                            _coconut_match_check_0 = True  #237 (line in Coconut source)
                if _coconut_match_check_0:  #237 (line in Coconut source)
                    x = _coconut_match_set_name_x  #237 (line in Coconut source)

                    _coconut_where_parts_0 = dayToDict(x)  #242 (line in Coconut source)
                    return _coconut_tail_call_of(orderedDict(_coconut_where_parts_0)._replace)(  #237 (line in Coconut source)
                        **_as_text(formatTime(defaultTimeLocale, "%0Y-%m-%d", x)),  #238 (line in Coconut source)
                        asNumber=Just(Scientific(x.toModifiedJulianDay)),  #239 (line in Coconut source)
                        asList=Just([value for _, value in _coconut_where_parts_0]))  #240 (line in Coconut source)


            if not _coconut_match_check_0:  #243 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #243 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #243 (line in Coconut source)
                    _coconut_match_temp_16 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #243 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_16, TimeOfDay):  #243 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_16  #243 (line in Coconut source)
                        if not _coconut_match_kwargs:  #243 (line in Coconut source)
                            _coconut_match_check_0 = True  #243 (line in Coconut source)
                if _coconut_match_check_0:  #243 (line in Coconut source)
                    x = _coconut_match_set_name_x  #243 (line in Coconut source)

                    _coconut_where_parts_1 = timeToDict(x)  #247 (line in Coconut source)
                    return _coconut_tail_call_of(orderedDict(_coconut_where_parts_1)._replace)(  #243 (line in Coconut source)
                        **_as_text(formatTime(defaultTimeLocale, "%H:%M:%S", x)),  #244 (line in Coconut source)
                        asList=Just([value for _, value in _coconut_where_parts_1]))  #245 (line in Coconut source)


            if not _coconut_match_check_0:  #248 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #248 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #248 (line in Coconut source)
                    _coconut_match_temp_17 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #248 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_17, LocalTime):  #248 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_17  #248 (line in Coconut source)
                        if not _coconut_match_kwargs:  #248 (line in Coconut source)
                            _coconut_match_check_0 = True  #248 (line in Coconut source)
                if _coconut_match_check_0:  #248 (line in Coconut source)
                    x = _coconut_match_set_name_x  #248 (line in Coconut source)

                    _coconut_where_parts_2 = localTimeToDict(x)  #254 (line in Coconut source)
                    return _coconut_tail_call_of(orderedDict(  #248 (line in Coconut source)
                        [*_coconut_where_parts_2, ((_coconut_op_U7e_U3e)("date", x.localDay)), ((_coconut_op_U7e_U3e)("time", x.localTimeOfDay))]  #249 (line in Coconut source)
                        )._replace)(  #250 (line in Coconut source)
                        **_as_text(formatTime(defaultTimeLocale, "%0Y-%m-%d %H:%M:%S", x)),  #251 (line in Coconut source)
                        asList=Just([value for _, value in _coconut_where_parts_2]))  #252 (line in Coconut source)


            if not _coconut_match_check_0:  #255 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #255 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #255 (line in Coconut source)
                    _coconut_match_temp_18 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #255 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_18, TimeZone):  #255 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_18  #255 (line in Coconut source)
                        if not _coconut_match_kwargs:  #255 (line in Coconut source)
                            _coconut_match_check_0 = True  #255 (line in Coconut source)
                if _coconut_match_check_0:  #255 (line in Coconut source)
                    x = _coconut_match_set_name_x  #255 (line in Coconut source)

                    return _coconut_tail_call_of(dict)(timeZoneToDict(x))  #255 (line in Coconut source)

            if not _coconut_match_check_0:  #256 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #256 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #256 (line in Coconut source)
                    _coconut_match_temp_19 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #256 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_19, ZonedTime):  #256 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_19  #256 (line in Coconut source)
                        if not _coconut_match_kwargs:  #256 (line in Coconut source)
                            _coconut_match_check_0 = True  #256 (line in Coconut source)
                if _coconut_match_check_0:  #256 (line in Coconut source)
                    x = _coconut_match_set_name_x  #256 (line in Coconut source)

                    return _coconut_tail_call_of(dict(zonedTimeToDict(x))._replace)(  #256 (line in Coconut source)
                        **_as_text(formatTime(defaultTimeLocale, "%0Y-%m-%d %H:%M:%S%z", x)))  #257 (line in Coconut source)

            if not _coconut_match_check_0:  #259 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #259 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #259 (line in Coconut source)
                    _coconut_match_temp_20 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #259 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_20, TimeLocale):  #259 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_20  #259 (line in Coconut source)
                        if not _coconut_match_kwargs:  #259 (line in Coconut source)
                            _coconut_match_check_0 = True  #259 (line in Coconut source)
                if _coconut_match_check_0:  #259 (line in Coconut source)
                    x = _coconut_match_set_name_x  #259 (line in Coconut source)

                    return _coconut_tail_call_of(dict(timeLocaleToDict(x))._replace)(  #259 (line in Coconut source)
                        **_as_text(formatTime(  #260 (line in Coconut source)
                            x, "%c", LocalTime(fromGregorian(2000, 1, 1), TimeOfDay(13, 15, 0)))))  #261 (line in Coconut source)

            if not _coconut_match_check_0:  #264 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #264 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #264 (line in Coconut source)
                    _coconut_match_temp_21 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #264 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_21, SourcePos):  #264 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_21  #264 (line in Coconut source)
                        if not _coconut_match_kwargs:  #264 (line in Coconut source)
                            _coconut_match_check_0 = True  #264 (line in Coconut source)
                if _coconut_match_check_0:  #264 (line in Coconut source)
                    x = _coconut_match_set_name_x  #264 (line in Coconut source)

                    return _coconut_tail_call_of(dict)([((_coconut_op_U7e_U3e)(  #264 (line in Coconut source)
                        "name", x.sourceName)),  #265 (line in Coconut source)
                        ((_coconut_op_U7e_U3e)("line", x.sourceLine)),  #266 (line in Coconut source)
                        ((_coconut_op_U7e_U3e)("column", x.sourceColumn))])  #267 (line in Coconut source)

            if not _coconut_match_check_0:  #269 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #269 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #269 (line in Coconut source)
                    _coconut_match_temp_22 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #269 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_22, _abc.Mapping):  #269 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_22  #269 (line in Coconut source)
                        if not _coconut_match_kwargs:  #269 (line in Coconut source)
                            _coconut_match_check_0 = True  #269 (line in Coconut source)
                if _coconut_match_check_0:  #269 (line in Coconut source)
                    x = _coconut_match_set_name_x  #269 (line in Coconut source)

                    return _coconut_tail_call_of(_from_dict)(  #269 (line in Coconut source)
                        [(str(key), value) for key, value in x.items()])  #270 (line in Coconut source)

            if not _coconut_match_check_0:  #272 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #272 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #272 (line in Coconut source)
                    _coconut_match_temp_23 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #272 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_23  #272 (line in Coconut source)
                    if not _coconut_match_kwargs:  #272 (line in Coconut source)
                        _coconut_match_check_0 = True  #272 (line in Coconut source)
                if _coconut_match_check_0:  #272 (line in Coconut source)
                    x = _coconut_match_set_name_x  #272 (line in Coconut source)
                    if _is_plain_tuple(x) or (isinstance)(x, (list, _abc.Iterator)):  #272 (line in Coconut source)

                        return _coconut_tail_call_of(_from_list)(x)  #272 (line in Coconut source)
                    else:  #272 (line in Coconut source)
                        _coconut_match_check_0 = False  #272 (line in Coconut source)

            if not _coconut_match_check_0:  #273 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #273 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #273 (line in Coconut source)
                    _coconut_match_temp_24 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #273 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_24  #273 (line in Coconut source)
                    if not _coconut_match_kwargs:  #273 (line in Coconut source)
                        _coconut_match_check_0 = True  #273 (line in Coconut source)
                if _coconut_match_check_0:  #273 (line in Coconut source)
                    x = _coconut_match_set_name_x  #273 (line in Coconut source)
                    if (defines)(x, "__toJSON__") or (hasattr)(x, "_fields"):  #273 (line in Coconut source)

                        return _coconut_tail_call_of(_from_json)(toJSON(x))  #273 (line in Coconut source)
                    else:  #273 (line in Coconut source)
                        _coconut_match_check_0 = False  #273 (line in Coconut source)

            if not _coconut_match_check_0:  #274 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #274 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #274 (line in Coconut source)
                    _coconut_match_temp_25 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #274 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_25  #274 (line in Coconut source)
                    if not _coconut_match_kwargs:  #274 (line in Coconut source)
                        _coconut_match_check_0 = True  #274 (line in Coconut source)
                if _coconut_match_check_0:  #274 (line in Coconut source)
                    x = _coconut_match_set_name_x  #274 (line in Coconut source)
                    if (defines)(x, "__toList__"):  #274 (line in Coconut source)

                        return _coconut_tail_call_of(_from_list)(_toList(x))  #274 (line in Coconut source)
                    else:  #274 (line in Coconut source)
                        _coconut_match_check_0 = False  #274 (line in Coconut source)

            if not _coconut_match_check_0:  #275 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #275 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #275 (line in Coconut source)
                    _coconut_match_temp_26 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #275 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_26, _abc.Iterable):  #275 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_26  #275 (line in Coconut source)
                        if not _coconut_match_kwargs:  #275 (line in Coconut source)
                            _coconut_match_check_0 = True  #275 (line in Coconut source)
                if _coconut_match_check_0:  #275 (line in Coconut source)
                    x = _coconut_match_set_name_x  #275 (line in Coconut source)

                    return _coconut_tail_call_of(_from_list)(x)  #275 (line in Coconut source)

            if not _coconut_match_check_0:  #276 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #276 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #276 (line in Coconut source)
                    _coconut_match_temp_27 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #276 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_27  #276 (line in Coconut source)
                    if not _coconut_match_kwargs:  #276 (line in Coconut source)
                        _coconut_match_check_0 = True  #276 (line in Coconut source)
                if _coconut_match_check_0:  #276 (line in Coconut source)
                    x = _coconut_match_set_name_x  #276 (line in Coconut source)

                    raise TypeError(f"no ToGVal instance for {type(x).__name__}")  #277 (line in Coconut source)



            if not _coconut_match_check_0:  #194 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def toGVal', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #194 (line in Coconut source)
            return None  #194 (line in Coconut source)

    _coconut_recursive_func_0 = toGVal  #194 (line in Coconut source)



@_coconut_tco  #280 (line in Coconut source)
def _number_in(text: str) -> Maybe[Scientific]:  #280 (line in Coconut source)
    return _coconut_tail_call_of(readMaybe)(text, Scientific)  #281 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_number_in)  #280 (line in Coconut source)


def _as_text(text: str) -> T.Dict[str, T.Any]:  #284 (line in Coconut source)
    return {  #285 (line in Coconut source)
        "asText": text,  #286 (line in Coconut source)
        "asHtml": html(text),  #287 (line in Coconut source)
        "asBytes": Just(text.encode()),  #288 (line in Coconut source)
        "asBoolean": True}  #289 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_as_text)  #284 (line in Coconut source)


def _numeric(x: Scientific, text: T.Any) -> GVal:  #293 (line in Coconut source)
    _coconut_where_result_0 = GVal(  #295 (line in Coconut source)
        asText=text,  #296 (line in Coconut source)
        asBytes=_Later(lambda: Just(_coconut_where_result_0.asText.encode())),  #297 (line in Coconut source)
        asBoolean=x != 0,  #298 (line in Coconut source)
        asNumber=Just(x))  #299 (line in Coconut source)


    return _coconut_where_result_0  #294 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_numeric)  #293 (line in Coconut source)


@_coconut_tco  #303 (line in Coconut source)
def _from_float(x: float) -> GVal:  #303 (line in Coconut source)
    _coconut_where_read__0 = fromMaybe(Scientific(0), readMaybe(show(x), Scientific)) if (  #308 (line in Coconut source)
        x == x and abs(x) != float("inf")  #309 (line in Coconut source)
        ) else Scientific(0)  #310 (line in Coconut source)


    if x == x and abs(x) != float("inf"):  #305 (line in Coconut source)
        return _coconut_tail_call_of(_numeric)(_coconut_where_read__0, _Later(lambda: scientificToText(_coconut_where_read__0)))  #304 (line in Coconut source)
    return GVal(asText=show(x), asBoolean=True)  #306 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_from_float)  #303 (line in Coconut source)


def _from_list(xs: _coconut.typing.Iterable[T.Any]) -> GVal:  #313 (line in Coconut source)
    _coconut_where_values_0 = list(xs)  #315 (line in Coconut source)
    _coconut_where_result_1 = GVal(  #316 (line in Coconut source)
        asHtml=_Later(lambda: Html("".join([_coconut_comp_x.asHtml.unHtml for _coconut_comp_x in _items(_coconut_where_result_1)]))),  #317 (line in Coconut source)
        asText=_Later(lambda: "".join([_coconut_comp_x.asText for _coconut_comp_x in _items(_coconut_where_result_1)])),  #318 (line in Coconut source)
        asBytes=_Later(lambda: _joined_bytes(_items(_coconut_where_result_1))),  #319 (line in Coconut source)
        asBoolean=len(_coconut_where_values_0) > 0,  #320 (line in Coconut source)
        asList=_Later(lambda: Just([*map(toGVal, _coconut_where_values_0),])),  #321 (line in Coconut source)
        length=Just(len(_coconut_where_values_0)))  #322 (line in Coconut source)


    return _coconut_where_result_1  #314 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_from_list)  #313 (line in Coconut source)


@_coconut_tco  #326 (line in Coconut source)
def _joined_bytes(xs: _coconut.typing.Iterable[GVal]) -> Maybe[bytes]:  #326 (line in Coconut source)
    _coconut_where_known_0 = catMaybes((x.asBytes for x in xs))  #328 (line in Coconut source)


    if _coconut_where_known_0:  #327 (line in Coconut source)
        return _coconut_tail_call_of(Just)(b"".join(_coconut_where_known_0))  #327 (line in Coconut source)
    return nothing  #327 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_joined_bytes)  #326 (line in Coconut source)


def _from_dict(items: _coconut.typing.Sequence[(_coconut.typing.Tuple[str, T.Any])]) -> GVal:  #331 (line in Coconut source)
    """
    A dict, in the order of its items. (Haskell's are in an order of their own.)
    """  #334 (line in Coconut source)
    _coconut_where_known_1 = {**dict_of(items)}  #336 (line in Coconut source)
    _coconut_where_result_2 = GVal(  #337 (line in Coconut source)
        asHtml=_Later(  #338 (line in Coconut source)
            lambda: Html("".join([_coconut_comp_x.asHtml.unHtml for _coconut_comp__, _coconut_comp_x in _pairs(_coconut_where_result_2)]))),  #339 (line in Coconut source)
        asText=_Later(lambda: "".join([_coconut_comp_x.asText for _coconut_comp__, _coconut_comp_x in _pairs(_coconut_where_result_2)])),  #341 (line in Coconut source)
        asBytes=_Later(lambda: _joined_bytes((x for _, x in _pairs(_coconut_where_result_2)))),  #342 (line in Coconut source)
        asBoolean=len(items) > 0,  #343 (line in Coconut source)
        asLookup=Just(  #344 (line in Coconut source)
            lambda key: Just(toGVal(_coconut_where_known_1[key])) if key in _coconut_where_known_1 else nothing),  #345 (line in Coconut source)
        asDictItems=_Later(  #347 (line in Coconut source)
            lambda: Just([(key, toGVal(value)) for key, value in items])),  #348 (line in Coconut source)
        length=Just(len(items)))  #350 (line in Coconut source)


    return _coconut_where_result_2  #335 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_from_dict)  #331 (line in Coconut source)


if TYPE_CHECKING:  #354 (line in Coconut source)
    @_coconut_tco  #354 (line in Coconut source)
    def _from_json(x: Value) -> GVal:  #354 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #354 (line in Coconut source)
            if _coconut.isinstance(x, _coconut.unhandled_data_type(Object, 1)[0] or Object) or _coconut.isinstance(x, _coconut.unhandled_data_type(Array, 1)[0] or Array) or _coconut.isinstance(x, _coconut.unhandled_data_type(String, 1)[0] or String) or _coconut.isinstance(x, _coconut.unhandled_data_type(Number, 1)[0] or Number) or _coconut.isinstance(x, _coconut.unhandled_data_type(Bool, 1)[0] or Bool) or _coconut.isinstance(x, _coconut.unhandled_data_type(Null, 0)[0] or Null):  #354 (line in Coconut source)
                pass  #354 (line in Coconut source)
            else:  #354 (line in Coconut source)
                _coconut.match_must_be_total(x)  #354 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, Object, 'Object', 1)  # type: _coconut_matched_fields  #356 (line in Coconut source)
        _coconut_case_fields_3 = _coconut_match_fields(None, Array, 'Array', 1)  # type: _coconut_matched_fields  #357 (line in Coconut source)
        _coconut_case_fields_4 = _coconut_match_fields(None, String, 'String', 1)  # type: _coconut_matched_fields  #358 (line in Coconut source)
        _coconut_case_fields_5 = _coconut_match_fields(None, Number, 'Number', 1)  # type: _coconut_matched_fields  #359 (line in Coconut source)
        _coconut_case_fields_6 = _coconut_match_fields(None, Bool, 'Bool', 1)  # type: _coconut_matched_fields  #360 (line in Coconut source)
        _coconut_case_fields_7 = _coconut_match_fields(None, Null, 'Null', 0)  # type: _coconut_matched_fields  #361 (line in Coconut source)
        if _coconut.isinstance(x, Object):  #356 (line in Coconut source)
            pairs = _coconut.data_fields_tuple(_coconut.fields_of(Object)(x))[0]  #356 (line in Coconut source)
            return _from_dict([(str(key), value) for key, value in pairs.items()])  #356 (line in Coconut source)
        if _coconut.isinstance(x, Array):  #357 (line in Coconut source)
            values = _coconut.data_fields_tuple(_coconut.fields_of(Array)(x))[0]  #357 (line in Coconut source)
            return _from_list(values)  #357 (line in Coconut source)
        if _coconut.isinstance(x, String):  #358 (line in Coconut source)
            text = _coconut.data_fields_tuple(_coconut.fields_of(String)(x))[0]  #358 (line in Coconut source)
            return toGVal(text)  #358 (line in Coconut source)
        if _coconut.isinstance(x, Number):  #359 (line in Coconut source)
            number = _coconut.data_fields_tuple(_coconut.fields_of(Number)(x))[0]  #359 (line in Coconut source)
            return toGVal(number)  #359 (line in Coconut source)
        if _coconut.isinstance(x, Bool):  #360 (line in Coconut source)
            truth = _coconut.data_fields_tuple(_coconut.fields_of(Bool)(x))[0]  #360 (line in Coconut source)
            return toGVal(truth)  #360 (line in Coconut source)
        _coconut_case_instance_14 = _coconut.instance_of(Null, _coconut.typing.cast(Null, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #361 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_14):  #361 (line in Coconut source)
            return null  #361 (line in Coconut source)


        raise _coconut.NotImplementedError  #354 (line in Coconut source)
else:  #354 (line in Coconut source)
    @_coconut_tco  #354 (line in Coconut source)
    @_coconut_match_params('1 x', {"x": 'Value', "return": 'GVal'})  #354 (line in Coconut source)
    def _from_json(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #354 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #354 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #354 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #354 (line in Coconut source)
        if not _coconut_match_check_1:  #356 (line in Coconut source)
            if _coconut_match_args_len == 1:  #356 (line in Coconut source)
                _coconut_match_temp_28 = _coconut_match_args[0]  #356 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_28, Object if TYPE_CHECKING or _coconut_type(Object) is _coconut_type else _coconut_checkable(Object)):  #356 (line in Coconut source)
                    _coconut_match_temp_29 = _coconut_match_fields(_coconut_match_temp_28, Object, 'Object', 1)  # type: _coconut_matched_fields  #356 (line in Coconut source)
                    if _coconut_match_temp_29 is not None:  #356 (line in Coconut source)
                        _coconut_match_set_name_pairs = _coconut_match_temp_29[0]  #356 (line in Coconut source)
                        if not _coconut_match_kwargs:  #356 (line in Coconut source)
                            _coconut_match_check_1 = True  #356 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_29 is None:  #356 (line in Coconut source)
                        _coconut_match_check_1 = None  #356 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_28, Object, 'Object', 1, ())  #356 (line in Coconut source)
            if _coconut_match_check_1:  #356 (line in Coconut source)
                pairs = _coconut_match_set_name_pairs  #356 (line in Coconut source)

                return _coconut_tail_call_of(_from_dict)([(str(key), value) for key, value in pairs.items()])  #356 (line in Coconut source)

        if not _coconut_match_check_1:  #357 (line in Coconut source)
            if _coconut_match_args_len == 1:  #357 (line in Coconut source)
                _coconut_match_temp_30 = _coconut_match_args[0]  #357 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_30, Array if TYPE_CHECKING or _coconut_type(Array) is _coconut_type else _coconut_checkable(Array)):  #357 (line in Coconut source)
                    _coconut_match_temp_31 = _coconut_match_fields(_coconut_match_temp_30, Array, 'Array', 1)  # type: _coconut_matched_fields  #357 (line in Coconut source)
                    if _coconut_match_temp_31 is not None:  #357 (line in Coconut source)
                        _coconut_match_set_name_values = _coconut_match_temp_31[0]  #357 (line in Coconut source)
                        if not _coconut_match_kwargs:  #357 (line in Coconut source)
                            _coconut_match_check_1 = True  #357 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_31 is None:  #357 (line in Coconut source)
                        _coconut_match_check_1 = None  #357 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_30, Array, 'Array', 1, ())  #357 (line in Coconut source)
            if _coconut_match_check_1:  #357 (line in Coconut source)
                values = _coconut_match_set_name_values  #357 (line in Coconut source)

                return _coconut_tail_call_of(_from_list)(values)  #357 (line in Coconut source)

        if not _coconut_match_check_1:  #358 (line in Coconut source)
            if _coconut_match_args_len == 1:  #358 (line in Coconut source)
                _coconut_match_temp_32 = _coconut_match_args[0]  #358 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_32, String if TYPE_CHECKING or _coconut_type(String) is _coconut_type else _coconut_checkable(String)):  #358 (line in Coconut source)
                    _coconut_match_temp_33 = _coconut_match_fields(_coconut_match_temp_32, String, 'String', 1)  # type: _coconut_matched_fields  #358 (line in Coconut source)
                    if _coconut_match_temp_33 is not None:  #358 (line in Coconut source)
                        _coconut_match_set_name_text = _coconut_match_temp_33[0]  #358 (line in Coconut source)
                        if not _coconut_match_kwargs:  #358 (line in Coconut source)
                            _coconut_match_check_1 = True  #358 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_33 is None:  #358 (line in Coconut source)
                        _coconut_match_check_1 = None  #358 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_32, String, 'String', 1, ())  #358 (line in Coconut source)
            if _coconut_match_check_1:  #358 (line in Coconut source)
                text = _coconut_match_set_name_text  #358 (line in Coconut source)

                return _coconut_tail_call_of(toGVal)(text)  #358 (line in Coconut source)

        if not _coconut_match_check_1:  #359 (line in Coconut source)
            if _coconut_match_args_len == 1:  #359 (line in Coconut source)
                _coconut_match_temp_34 = _coconut_match_args[0]  #359 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_34, Number if TYPE_CHECKING or _coconut_type(Number) is _coconut_type else _coconut_checkable(Number)):  #359 (line in Coconut source)
                    _coconut_match_temp_35 = _coconut_match_fields(_coconut_match_temp_34, Number, 'Number', 1)  # type: _coconut_matched_fields  #359 (line in Coconut source)
                    if _coconut_match_temp_35 is not None:  #359 (line in Coconut source)
                        _coconut_match_set_name_number = _coconut_match_temp_35[0]  #359 (line in Coconut source)
                        if not _coconut_match_kwargs:  #359 (line in Coconut source)
                            _coconut_match_check_1 = True  #359 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_35 is None:  #359 (line in Coconut source)
                        _coconut_match_check_1 = None  #359 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_34, Number, 'Number', 1, ())  #359 (line in Coconut source)
            if _coconut_match_check_1:  #359 (line in Coconut source)
                number = _coconut_match_set_name_number  #359 (line in Coconut source)

                return _coconut_tail_call_of(toGVal)(number)  #359 (line in Coconut source)

        if not _coconut_match_check_1:  #360 (line in Coconut source)
            if _coconut_match_args_len == 1:  #360 (line in Coconut source)
                _coconut_match_temp_36 = _coconut_match_args[0]  #360 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_36, Bool if TYPE_CHECKING or _coconut_type(Bool) is _coconut_type else _coconut_checkable(Bool)):  #360 (line in Coconut source)
                    _coconut_match_temp_37 = _coconut_match_fields(_coconut_match_temp_36, Bool, 'Bool', 1)  # type: _coconut_matched_fields  #360 (line in Coconut source)
                    if _coconut_match_temp_37 is not None:  #360 (line in Coconut source)
                        _coconut_match_set_name_truth = _coconut_match_temp_37[0]  #360 (line in Coconut source)
                        if not _coconut_match_kwargs:  #360 (line in Coconut source)
                            _coconut_match_check_1 = True  #360 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_37 is None:  #360 (line in Coconut source)
                        _coconut_match_check_1 = None  #360 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_36, Bool, 'Bool', 1, ())  #360 (line in Coconut source)
            if _coconut_match_check_1:  #360 (line in Coconut source)
                truth = _coconut_match_set_name_truth  #360 (line in Coconut source)

                return _coconut_tail_call_of(toGVal)(truth)  #360 (line in Coconut source)

        if not _coconut_match_check_1:  #361 (line in Coconut source)
            if _coconut_match_args_len == 1:  #361 (line in Coconut source)
                _coconut_match_temp_38 = _coconut_match_args[0]  #361 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_38, Null if TYPE_CHECKING or _coconut_type(Null) is _coconut_type else _coconut_checkable(Null)):  #361 (line in Coconut source)
                    _coconut_match_temp_39 = _coconut_match_fields(_coconut_match_temp_38, Null, 'Null', 0)  # type: _coconut_matched_fields  #361 (line in Coconut source)
                    if _coconut_match_temp_39 is not None:  #361 (line in Coconut source)
                        if not _coconut_match_kwargs:  #361 (line in Coconut source)
                            _coconut_match_check_1 = True  #361 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_39 is None:  #361 (line in Coconut source)
                        _coconut_match_check_1 = None  #361 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_38, Null, 'Null', 0, ())  #361 (line in Coconut source)
            if _coconut_match_check_1:  #361 (line in Coconut source)

                return null  #361 (line in Coconut source)



        if not _coconut_match_check_1:  #354 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _from_json', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_1 is None and _coconut_match_left_out_1)  #354 (line in Coconut source)




def fromFunction(func: Function) -> GVal:  #364 (line in Coconut source)
    """
    fromFunction :: Function m -> GVal m
    -- a function, from its arguments to an action (a Run) that gives its
    --  result
    """  #369 (line in Coconut source)
    return GVal(  #370 (line in Coconut source)
        asBoolean=True, asFunction=Just(func), asJSON=Just(String("<<function>>")))  #371 (line in Coconut source)


#: a name and a value, which ~> makes
if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromFunction)  #364 (line in Coconut source)


if TYPE_CHECKING:  #376 (line in Coconut source)
    Pair = _coconut.TypeAliasType("Pair", '(_coconut.typing.Tuple[str, GVal])')  # type: _coconut.typing.TypeAlias  #376 (line in Coconut source)
else:  #376 (line in Coconut source)
    Pair = _coconut_type_alias('Pair', '(_coconut.typing.Tuple[str, GVal])', _coconut.globals())  #376 (line in Coconut source)



def _coconut_op_U7e_U3e(key: str, x: T.Any) -> Pair:  #379 (line in Coconut source)
    """
    (~>) :: ToGVal m a => Text -> a -> Pair m
    """  #382 (line in Coconut source)
    return (key, toGVal(x))  #383 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U7e_U3e)  #379 (line in Coconut source)


dict_of = dict  #386 (line in Coconut source)


@_coconut_tco  #389 (line in Coconut source)
def dict(pairs: _coconut.typing.Sequence[Pair]) -> GVal:  #389 (line in Coconut source)
    """
    dict :: [Pair m] -> GVal m
    -- a dict, where the last one of pairs with the same key is the one
    """  #393 (line in Coconut source)
    return _coconut_tail_call_of(_from_dict)([*dict_of(pairs).items(),])  #394 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(dict)  #389 (line in Coconut source)


@_coconut_tco  #397 (line in Coconut source)
def orderedDict(pairs: _coconut.typing.Sequence[Pair]) -> GVal:  #397 (line in Coconut source)
    """
    orderedDict :: [Pair m] -> GVal m
    -- a dict that keeps all of the pairs, in order
    """  #401 (line in Coconut source)
    return _coconut_tail_call_of(_from_dict)(pairs)  #402 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(orderedDict)  #397 (line in Coconut source)


def gcons(x: T.Any, rest: _coconut.typing.Sequence[GVal]) -> _coconut.typing.Sequence[GVal]:  #405 (line in Coconut source)
    """
    gcons :: ToGVal m a => a -> Cons m -> Cons m
    -- one more value in front of a list of them; list_ makes a GVal of it
    """  #409 (line in Coconut source)
    return [toGVal(x), *rest]  #410 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(gcons)  #405 (line in Coconut source)


@_coconut_tco  #413 (line in Coconut source)
def list_(xs: _coconut.typing.Sequence[GVal]) -> GVal:  #413 (line in Coconut source)
    """
    list :: Cons m -> GVal m
    """  #416 (line in Coconut source)
    return _coconut_tail_call_of(toGVal)([*xs,])  #417 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(list_)  #413 (line in Coconut source)


def gappend(a: GVal, b: GVal) -> GVal:  #420 (line in Coconut source)
    """
    gappend :: GVal m -> GVal m -> GVal m
    -- both, one after the other, as whatever both of them are
    """  #424 (line in Coconut source)
    _coconut_where_result_3 = GVal(  #426 (line in Coconut source)
        asList=_Later(lambda: _both(lambda x, y: [*x, *y], a.asList, b.asList)),  #427 (line in Coconut source)
        asDictItems=_Later(  #428 (line in Coconut source)
            lambda: _both(lambda x, y: [*x, *y], a.asDictItems, b.asDictItems)),  #429 (line in Coconut source)
        asLookup=_Later(lambda: _both(_either_lookup, a.asLookup, b.asLookup)),  #431 (line in Coconut source)
        asHtml=_Later(lambda: Html(a.asHtml.unHtml + b.asHtml.unHtml)),  #432 (line in Coconut source)
        asText=_Later(lambda: a.asText + b.asText),  #433 (line in Coconut source)
        asBytes=_Later(lambda: _joined_bytes([a, b])),  #434 (line in Coconut source)
        asBoolean=(a.asBoolean or b.asBoolean) and not (a.isNull or b.isNull),  #435 (line in Coconut source)
        asNumber=_Later(lambda: _number_in(_coconut_where_result_3.asText)),  #436 (line in Coconut source)
        isNull=a.isNull or b.isNull,  #437 (line in Coconut source)
        asJSON=_Later(lambda: _joined_json(toJSON(a), toJSON(b))),  #438 (line in Coconut source)
        length=_Later(lambda: _both((_coconut.operator.add), a.length, b.length)))  #439 (line in Coconut source)


    return _coconut_where_result_3  #425 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(gappend)  #420 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #443 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #443 (line in Coconut source)

@_coconut_tco  #444 (line in Coconut source)
def _both(func: _coconut.typing.Callable[[_coconut_typevar_A_0, _coconut_typevar_A_0], _coconut_typevar_B_0], x: Maybe[_coconut_typevar_A_0], y: Maybe[_coconut_typevar_A_0]) -> Maybe[_coconut_typevar_B_0]:  #443 (line in Coconut source)
    if (isinstance)(x, Just) and (isinstance)(y, Just):  #444 (line in Coconut source)
        return _coconut_tail_call_of(Just)(func(x.x, y.x))  #444 (line in Coconut source)
    return nothing  #444 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_both)  #443 (line in Coconut source)


def _either_lookup(  #447 (line in Coconut source)
    f: _coconut.typing.Callable[[str], Maybe[GVal]],  #448 (line in Coconut source)
    g: _coconut.typing.Callable[[str], Maybe[GVal]]) -> _coconut.typing.Callable[[str], Maybe[GVal]]:  #449 (line in Coconut source)
    return lambda key: found if isJust(found := f(key)) else g(key)  #451 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_either_lookup)  #447 (line in Coconut source)


if TYPE_CHECKING:  #454 (line in Coconut source)
    @_coconut_tco  #454 (line in Coconut source)
    def _joined_json(x: Value, y: Value) -> Maybe[Value]:  #454 (line in Coconut source)

        _coconut_case_fields_8 = _coconut_match_fields(None, Array, 'Array', 1)  # type: _coconut_matched_fields  #456 (line in Coconut source)
        _coconut_case_fields_9 = _coconut_match_fields(None, Object, 'Object', 1)  # type: _coconut_matched_fields  #457 (line in Coconut source)
        _coconut_case_fields_10 = _coconut_match_fields(None, String, 'String', 1)  # type: _coconut_matched_fields  #458 (line in Coconut source)
        _coconut_case_fields_11 = _coconut_match_fields(None, Null, 'Null', 0)  # type: _coconut_matched_fields  #459 (line in Coconut source)
        _coconut_case_fields_12 = _coconut_match_fields(None, Null, 'Null', 0)  # type: _coconut_matched_fields  #460 (line in Coconut source)
        if _coconut.isinstance(x, Array) and _coconut.isinstance(y, Array):  #456 (line in Coconut source)
            _coconut_case_x_24 = _coconut.data_fields_tuple(_coconut.fields_of(Array)(x))[0]  #456 (line in Coconut source)
            _coconut_case_y_0 = _coconut.data_fields_tuple(_coconut.fields_of(Array)(y))[0]  #456 (line in Coconut source)
            return Just(Array((*_coconut_case_x_24, *_coconut_case_y_0)))  #456 (line in Coconut source)
        if _coconut.isinstance(x, Object) and _coconut.isinstance(y, Object):  #457 (line in Coconut source)
            _coconut_case_x_25 = _coconut.data_fields_tuple(_coconut.fields_of(Object)(x))[0]  #457 (line in Coconut source)
            _coconut_case_y_1 = _coconut.data_fields_tuple(_coconut.fields_of(Object)(y))[0]  #457 (line in Coconut source)
            return Just(Object((frozendict)({**_coconut_case_y_1, **_coconut_case_x_25})))  #457 (line in Coconut source)
        if _coconut.isinstance(x, String) and _coconut.isinstance(y, String):  #458 (line in Coconut source)
            _coconut_case_x_26 = _coconut.data_fields_tuple(_coconut.fields_of(String)(x))[0]  #458 (line in Coconut source)
            _coconut_case_y_2 = _coconut.data_fields_tuple(_coconut.fields_of(String)(y))[0]  #458 (line in Coconut source)
            return Just(String(_coconut_case_x_26 + _coconut_case_y_2))  #458 (line in Coconut source)
        _coconut_case_instance_15 = _coconut.instance_of(Null, _coconut.typing.cast(Null, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #459 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_15):  #459 (line in Coconut source)
            _coconut_case_y_3 = _coconut_sentinel  #459 (line in Coconut source)
            return Just(_coconut_case_y_3)  #459 (line in Coconut source)
        _coconut_case_instance_16 = _coconut.instance_of(Null, _coconut.typing.cast(Null, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #460 (line in Coconut source)
        if _coconut.is_instance(y, _coconut_case_instance_16):  #460 (line in Coconut source)
            _coconut_case_x_27 = _coconut_sentinel  #460 (line in Coconut source)
            return Just(_coconut_case_x_27)  #460 (line in Coconut source)
        return nothing  #461 (line in Coconut source)


else:  #454 (line in Coconut source)
    @_coconut_tco  #454 (line in Coconut source)
    @_coconut_match_params('0 x, y', {"x": 'Value', "y": 'Value', "return": 'Maybe[Value]'})  #454 (line in Coconut source)
    def _joined_json(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #454 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #454 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #454 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #454 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #454 (line in Coconut source)
        if not _coconut_match_check_2:  #456 (line in Coconut source)
            if _coconut_match_args_len == 2:  #456 (line in Coconut source)
                _coconut_match_temp_40 = _coconut_match_args[0]  #456 (line in Coconut source)
                _coconut_match_temp_41 = _coconut_match_args[1]  #456 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_temp_40, Array if TYPE_CHECKING or _coconut_type(Array) is _coconut_type else _coconut_checkable(Array))) and (_coconut.isinstance(_coconut_match_temp_41, Array if TYPE_CHECKING or _coconut_type(Array) is _coconut_type else _coconut_checkable(Array))):  #456 (line in Coconut source)
                    _coconut_match_temp_42 = _coconut_match_fields(_coconut_match_temp_40, Array, 'Array', 1)  # type: _coconut_matched_fields  #456 (line in Coconut source)
                    _coconut_match_temp_43 = _coconut_match_fields(_coconut_match_temp_41, Array, 'Array', 1)  # type: _coconut_matched_fields  #456 (line in Coconut source)
                    if (_coconut_match_temp_42 is not None) and (_coconut_match_temp_43 is not None):  #456 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_42[0]  #456 (line in Coconut source)
                        _coconut_match_set_name_y = _coconut_match_temp_43[0]  #456 (line in Coconut source)
                        if not _coconut_match_kwargs:  #456 (line in Coconut source)
                            _coconut_match_check_2 = True  #456 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_42 is None:  #456 (line in Coconut source)
                        _coconut_match_check_2 = None  #456 (line in Coconut source)
                        _coconut_match_left_out_2 = (_coconut_match_temp_40, Array, 'Array', 1, ())  #456 (line in Coconut source)
            if _coconut_match_check_2:  #456 (line in Coconut source)
                x = _coconut_match_set_name_x  #456 (line in Coconut source)
                y = _coconut_match_set_name_y  #456 (line in Coconut source)

                return _coconut_tail_call_of(Just)(Array((*x, *y)))  #456 (line in Coconut source)

        if not _coconut_match_check_2:  #457 (line in Coconut source)
            if _coconut_match_args_len == 2:  #457 (line in Coconut source)
                _coconut_match_temp_44 = _coconut_match_args[0]  #457 (line in Coconut source)
                _coconut_match_temp_45 = _coconut_match_args[1]  #457 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_temp_44, Object if TYPE_CHECKING or _coconut_type(Object) is _coconut_type else _coconut_checkable(Object))) and (_coconut.isinstance(_coconut_match_temp_45, Object if TYPE_CHECKING or _coconut_type(Object) is _coconut_type else _coconut_checkable(Object))):  #457 (line in Coconut source)
                    _coconut_match_temp_46 = _coconut_match_fields(_coconut_match_temp_44, Object, 'Object', 1)  # type: _coconut_matched_fields  #457 (line in Coconut source)
                    _coconut_match_temp_47 = _coconut_match_fields(_coconut_match_temp_45, Object, 'Object', 1)  # type: _coconut_matched_fields  #457 (line in Coconut source)
                    if (_coconut_match_temp_46 is not None) and (_coconut_match_temp_47 is not None):  #457 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_46[0]  #457 (line in Coconut source)
                        _coconut_match_set_name_y = _coconut_match_temp_47[0]  #457 (line in Coconut source)
                        if not _coconut_match_kwargs:  #457 (line in Coconut source)
                            _coconut_match_check_2 = True  #457 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_46 is None:  #457 (line in Coconut source)
                        _coconut_match_check_2 = None  #457 (line in Coconut source)
                        _coconut_match_left_out_2 = (_coconut_match_temp_44, Object, 'Object', 1, ())  #457 (line in Coconut source)
            if _coconut_match_check_2:  #457 (line in Coconut source)
                x = _coconut_match_set_name_x  #457 (line in Coconut source)
                y = _coconut_match_set_name_y  #457 (line in Coconut source)

                return _coconut_tail_call_of(Just)(Object((frozendict)({**y, **x})))  #457 (line in Coconut source)

        if not _coconut_match_check_2:  #458 (line in Coconut source)
            if _coconut_match_args_len == 2:  #458 (line in Coconut source)
                _coconut_match_temp_48 = _coconut_match_args[0]  #458 (line in Coconut source)
                _coconut_match_temp_49 = _coconut_match_args[1]  #458 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_temp_48, String if TYPE_CHECKING or _coconut_type(String) is _coconut_type else _coconut_checkable(String))) and (_coconut.isinstance(_coconut_match_temp_49, String if TYPE_CHECKING or _coconut_type(String) is _coconut_type else _coconut_checkable(String))):  #458 (line in Coconut source)
                    _coconut_match_temp_50 = _coconut_match_fields(_coconut_match_temp_48, String, 'String', 1)  # type: _coconut_matched_fields  #458 (line in Coconut source)
                    _coconut_match_temp_51 = _coconut_match_fields(_coconut_match_temp_49, String, 'String', 1)  # type: _coconut_matched_fields  #458 (line in Coconut source)
                    if (_coconut_match_temp_50 is not None) and (_coconut_match_temp_51 is not None):  #458 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_50[0]  #458 (line in Coconut source)
                        _coconut_match_set_name_y = _coconut_match_temp_51[0]  #458 (line in Coconut source)
                        if not _coconut_match_kwargs:  #458 (line in Coconut source)
                            _coconut_match_check_2 = True  #458 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_50 is None:  #458 (line in Coconut source)
                        _coconut_match_check_2 = None  #458 (line in Coconut source)
                        _coconut_match_left_out_2 = (_coconut_match_temp_48, String, 'String', 1, ())  #458 (line in Coconut source)
            if _coconut_match_check_2:  #458 (line in Coconut source)
                x = _coconut_match_set_name_x  #458 (line in Coconut source)
                y = _coconut_match_set_name_y  #458 (line in Coconut source)

                return _coconut_tail_call_of(Just)(String(x + y))  #458 (line in Coconut source)

        if not _coconut_match_check_2:  #459 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #459 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #459 (line in Coconut source)
                _coconut_match_temp_52 = _coconut_match_args[0]  #459 (line in Coconut source)
                _coconut_match_temp_53 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #459 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_52, Null if TYPE_CHECKING or _coconut_type(Null) is _coconut_type else _coconut_checkable(Null)):  #459 (line in Coconut source)
                    _coconut_match_temp_54 = _coconut_match_fields(_coconut_match_temp_52, Null, 'Null', 0)  # type: _coconut_matched_fields  #459 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_53  #459 (line in Coconut source)
                    if _coconut_match_temp_54 is not None:  #459 (line in Coconut source)
                        if not _coconut_match_kwargs:  #459 (line in Coconut source)
                            _coconut_match_check_2 = True  #459 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_54 is None:  #459 (line in Coconut source)
                        _coconut_match_check_2 = None  #459 (line in Coconut source)
                        _coconut_match_left_out_2 = (_coconut_match_temp_52, Null, 'Null', 0, ())  #459 (line in Coconut source)
            if _coconut_match_check_2:  #459 (line in Coconut source)
                y = _coconut_match_set_name_y  #459 (line in Coconut source)

                return _coconut_tail_call_of(Just)(y)  #459 (line in Coconut source)

        if not _coconut_match_check_2:  #460 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #460 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("x" not in _coconut_match_kwargs):  #460 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_args[0]  #460 (line in Coconut source)
                _coconut_match_temp_55 = _coconut_match_args[1]  #460 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_55, Null if TYPE_CHECKING or _coconut_type(Null) is _coconut_type else _coconut_checkable(Null)):  #460 (line in Coconut source)
                    _coconut_match_temp_56 = _coconut_match_fields(_coconut_match_temp_55, Null, 'Null', 0)  # type: _coconut_matched_fields  #460 (line in Coconut source)
                    if _coconut_match_temp_56 is not None:  #460 (line in Coconut source)
                        if not _coconut_match_kwargs:  #460 (line in Coconut source)
                            _coconut_match_check_2 = True  #460 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_56 is None:  #460 (line in Coconut source)
                        _coconut_match_check_2 = None  #460 (line in Coconut source)
                        _coconut_match_left_out_2 = (_coconut_match_temp_55, Null, 'Null', 0, ())  #460 (line in Coconut source)
            if _coconut_match_check_2:  #460 (line in Coconut source)
                x = _coconut_match_set_name_x  #460 (line in Coconut source)

                return _coconut_tail_call_of(Just)(x)  #460 (line in Coconut source)

        if not _coconut_match_check_2:  #461 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #461 (line in Coconut source)
            if _coconut_match_args_len == 2:  #461 (line in Coconut source)
                if not _coconut_match_kwargs:  #461 (line in Coconut source)
                    _coconut_match_check_2 = True  #461 (line in Coconut source)
            if _coconut_match_check_2:  #461 (line in Coconut source)

                return nothing  #461 (line in Coconut source)



        if not _coconut_match_check_2:  #454 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _joined_json', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_2 is None and _coconut_match_left_out_2)  #454 (line in Coconut source)




@_coconut_tco  #464 (line in Coconut source)
def marshalGVal(g: GVal) -> GVal:  #464 (line in Coconut source)
    """
    marshalGVal :: GVal m -> GVal n
    -- without its functions, which are in another monad
    """  #468 (line in Coconut source)
    return _coconut_tail_call_of(_marshalled)(marshalGVal, lambda _: nothing, g)  #469 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(marshalGVal)  #464 (line in Coconut source)


@_coconut_tco  #472 (line in Coconut source)
def marshalGValEx(  #472 (line in Coconut source)
    hoist: _coconut.typing.Callable[[T.Any], T.Any],  #473 (line in Coconut source)
    unhoist: _coconut.typing.Callable[[T.Any], T.Any],  #474 (line in Coconut source)
    g: GVal  #475 (line in Coconut source)
    ) -> GVal:  #476 (line in Coconut source)
    """
    marshalGValEx :: (forall a. m a -> n a) -> (forall a. n a -> m a) -> GVal m -> GVal n
    -- with its functions in another monad
    """  #480 (line in Coconut source)
    return _coconut_tail_call_of(_marshalled)(_coconut_partial(  #481 (line in Coconut source)
        marshalGValEx, hoist, unhoist), _coconut_partial(fmap, _coconut_partial(marshalFunction, hoist, unhoist)), g)  #482 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(marshalGValEx)  #472 (line in Coconut source)


@_coconut_tco  #486 (line in Coconut source)
def _marshalled(  #486 (line in Coconut source)
    change: _coconut.typing.Callable[[GVal], GVal],  #487 (line in Coconut source)
    functions: _coconut.typing.Callable[[Maybe[Function]], Maybe[Function]],  #488 (line in Coconut source)
    g: GVal  #489 (line in Coconut source)
    ) -> GVal:  #490 (line in Coconut source)
    return _coconut_tail_call_of(g._replace)(  #491 (line in Coconut source)
        asList=_Later(lambda: g.asList.__fmap__(lambda xs: [*map(change, xs),])),  #492 (line in Coconut source)
        asDictItems=_Later(lambda: g.asDictItems.__fmap__(  #493 (line in Coconut source)
            lambda pairs: [(key, change(value)) for key, value in pairs])),  #494 (line in Coconut source)
        asLookup=_Later(lambda: g.asLookup.__fmap__(  #496 (line in Coconut source)
            lambda look: lambda key: look(key).__fmap__(change))),  #497 (line in Coconut source)
        asFunction=functions(g.asFunction))  #499 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_marshalled)  #486 (line in Coconut source)


def marshalFunction(  #503 (line in Coconut source)
    hoist: _coconut.typing.Callable[[T.Any], T.Any],  #504 (line in Coconut source)
    unhoist: _coconut.typing.Callable[[T.Any], T.Any],  #505 (line in Coconut source)
    func: Function  #506 (line in Coconut source)
    ) -> Function:  #507 (line in Coconut source)
    """
    marshalFunction :: (forall a. m a -> n a) -> (forall a. n a -> m a) -> Function m -> Function n
    """  #510 (line in Coconut source)
    return lambda args: fmap(  #511 (line in Coconut source)
        _coconut_partial(marshalGValEx, hoist, unhoist),  #512 (line in Coconut source)
        hoist(func([(name, marshalGValEx(unhoist, hoist, x)) for name, x in args])))  #513 (line in Coconut source)


# What they're used as:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(marshalFunction)  #503 (line in Coconut source)


@_coconut_tco  #520 (line in Coconut source)
def asHashMap(g: GVal) -> Maybe[frozendict[str, GVal]]:  #520 (line in Coconut source)
    """
    asHashMap :: GVal m -> Maybe (HashMap Text (GVal m))
    """  #523 (line in Coconut source)
    return _coconut_tail_call_of(g.asDictItems.__fmap__)(frozendict)  #524 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(asHashMap)  #520 (line in Coconut source)


@_coconut_tco  #527 (line in Coconut source)
def isList(g: GVal) -> bool:  #527 (line in Coconut source)
    """
    isList :: GVal m -> Bool
    """  #530 (line in Coconut source)
    return _coconut_tail_call_of(isJust)(g.asList)  #531 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isList)  #527 (line in Coconut source)


@_coconut_tco  #534 (line in Coconut source)
def isDict(g: GVal) -> bool:  #534 (line in Coconut source)
    """
    isDict :: GVal m -> Bool
    """  #537 (line in Coconut source)
    return _coconut_tail_call_of(isJust)(g.asDictItems)  #538 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isDict)  #534 (line in Coconut source)


@_coconut_tco  #541 (line in Coconut source)
def lookupIndex(i: int, g: GVal) -> Maybe[GVal]:  #541 (line in Coconut source)
    """
    lookupIndex :: Int -> GVal m -> Maybe (GVal m)
    """  #544 (line in Coconut source)
    return _coconut_tail_call_of(g.asList.__bind__)(lambda xs: Just(xs[i]) if 0 <= i < len(xs) else nothing)  #545 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lookupIndex)  #541 (line in Coconut source)


@_coconut_tco  #548 (line in Coconut source)
def lookupKey(key: str, g: GVal) -> Maybe[GVal]:  #548 (line in Coconut source)
    """
    lookupKey :: Text -> GVal m -> Maybe (GVal m)
    """  #551 (line in Coconut source)
    return _coconut_tail_call_of(g.asLookup.__bind__)(lambda look: look(key))  #552 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lookupKey)  #548 (line in Coconut source)


@_coconut_tco  #555 (line in Coconut source)
def lookupLoose(key: GVal, g: GVal) -> Maybe[GVal]:  #555 (line in Coconut source)
    """
    lookupLoose :: GVal m -> GVal m -> Maybe (GVal m)
    -- what's at a key, or, if it's a number, at that place in a list
    """  #559 (line in Coconut source)
    if isJust(found := lookupKey(key.asText, g)):  #561 (line in Coconut source)
        return found  #561 (line in Coconut source)
    if not isList(g):  #562 (line in Coconut source)
        return nothing  #562 (line in Coconut source)
    return _coconut_tail_call_of(key.asNumber.__bind__)(lambda i: lookupIndex(i.__floor__(), g))  #563 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lookupLoose)  #555 (line in Coconut source)


@_coconut_tco  #567 (line in Coconut source)
def lookupLooseDef(default: GVal, key: GVal, g: GVal) -> GVal:  #567 (line in Coconut source)
    """
    lookupLooseDef :: GVal m -> GVal m -> GVal m -> GVal m
    """  #570 (line in Coconut source)
    return _coconut_tail_call_of(fromMaybe)(default, lookupLoose(key, g))  #571 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lookupLooseDef)  #567 (line in Coconut source)


@_coconut_tco  #574 (line in Coconut source)
def _coconut_op_U7e_U21(g: GVal, key: T.Any) -> Maybe[GVal]:  #574 (line in Coconut source)
    """
    (~!) :: GVal m -> GVal m -> Maybe (GVal m)
    -- what's at a key or a place; Haskell's goes on with fromGVal
    """  #578 (line in Coconut source)
    return _coconut_tail_call_of(lookupLoose)(toGVal(key), g)  #579 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U7e_U21)  #574 (line in Coconut source)


@_coconut_tco  #582 (line in Coconut source)
def keys(g: GVal) -> Maybe[T.List[str]]:  #582 (line in Coconut source)
    """
    keys :: GVal m -> Maybe [Text]
    """  #585 (line in Coconut source)
    return _coconut_tail_call_of(g.asDictItems.__fmap__)(lambda pairs: [key for key, _ in pairs])  #586 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(keys)  #582 (line in Coconut source)


def toNumber(g: GVal) -> Maybe[Scientific]:  #589 (line in Coconut source)
    """
    toNumber :: GVal m -> Maybe Scientific
    """  #592 (line in Coconut source)
    return g.asNumber  #593 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toNumber)  #589 (line in Coconut source)


@_coconut_tco  #596 (line in Coconut source)
def toInteger(g: GVal) -> Maybe[int]:  #596 (line in Coconut source)
    """
    toInteger :: GVal m -> Maybe Integer
    -- the whole number that it is, if it's one
    """  #600 (line in Coconut source)
    return _coconut_tail_call_of(g.asNumber.__bind__)(lambda x: Just(int(x)) if isInteger(x) else nothing)  #601 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toInteger)  #596 (line in Coconut source)


@_coconut_tco  #604 (line in Coconut source)
def toInt(g: GVal) -> Maybe[int]:  #604 (line in Coconut source)
    """
    toInt :: GVal m -> Maybe Int
    """  #607 (line in Coconut source)
    return _coconut_tail_call_of(toInteger(g).__bind__)(lambda n: Just(n) if -2**63 <= n < 2**63 else nothing)  #608 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toInt)  #604 (line in Coconut source)


@_coconut_tco  #611 (line in Coconut source)
def toIntDef(default: int, g: GVal) -> int:  #611 (line in Coconut source)
    """
    toIntDef :: Int -> GVal m -> Int
    """  #614 (line in Coconut source)
    return _coconut_tail_call_of(fromMaybe)(default, toInt(g))  #615 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toIntDef)  #611 (line in Coconut source)


@_coconut_tco  #618 (line in Coconut source)
def toInt0(g: GVal) -> int:  #618 (line in Coconut source)
    """
    toInt0 :: GVal m -> Int
    """  #621 (line in Coconut source)
    return _coconut_tail_call_of(toIntDef)(0, g)  #622 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toInt0)  #618 (line in Coconut source)


def toBoolean(g: GVal) -> bool:  #625 (line in Coconut source)
    """
    toBoolean :: GVal m -> Bool
    """  #628 (line in Coconut source)
    return g.asBoolean  #629 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toBoolean)  #625 (line in Coconut source)


def toFunction(g: GVal) -> Maybe[Function]:  #632 (line in Coconut source)
    """
    toFunction :: GVal m -> Maybe (Function m)
    """  #635 (line in Coconut source)
    return g.asFunction  #636 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toFunction)  #632 (line in Coconut source)


def matchFuncArgs(  #639 (line in Coconut source)
    names: _coconut.typing.Sequence[str],  #640 (line in Coconut source)
    args: Arguments) -> (  #641 (line in Coconut source)
    _coconut.typing.Tuple[T.Dict[str, GVal], T.List[GVal], T.Dict[str, GVal]]):  #642 (line in Coconut source)
    """
    matchFuncArgs :: [Text] -> [(Maybe Text, GVal m)] -> (HashMap Text (GVal m), [GVal m], HashMap Text (GVal m))
    -- what a function's parameters are, and the arguments that are left,
    --  without names and with them
    """  #647 (line in Coconut source)
    _coconut_where_positional_0 = [x for name, x in args if not (isinstance)(name, Just)]  #653 (line in Coconut source)
    _coconut_where_named_0 = {name.x: x for name, x in args if (isinstance)(name, Just)}  #654 (line in Coconut source)
    _coconut_where_by_position_0 = dict_of(zip(names, _coconut_where_positional_0))  #655 (line in Coconut source)
    _coconut_where_by_name_0 = {  #656 (line in Coconut source)
        name: _coconut_where_named_0[name] for name in names[len(_coconut_where_positional_0):] if name in _coconut_where_named_0}  #657 (line in Coconut source)


    # Dates and times:


    return ({**_coconut_where_by_position_0, **_coconut_where_by_name_0},  #648 (line in Coconut source)
        _coconut_where_positional_0[len(_coconut_where_by_position_0):],  #650 (line in Coconut source)
        {name: x for name, x in _coconut_where_named_0.items() if name not in _coconut_where_by_name_0})  #651 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(matchFuncArgs)  #639 (line in Coconut source)


def dayToDict(day: Day) -> T.List[Pair]:  #664 (line in Coconut source)
    """
    dayToDict :: Day -> [(Text, GVal m)]
    """  #667 (line in Coconut source)
    _coconut_where_y_0, _coconut_where_m_0, _coconut_where_d_0 = toGregorian(day)  #669 (line in Coconut source)


    return [((_coconut_op_U7e_U3e)("year", _coconut_where_y_0)), ((_coconut_op_U7e_U3e)("month", _coconut_where_m_0)), ((_coconut_op_U7e_U3e)("day", _coconut_where_d_0))]  #668 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(dayToDict)  #664 (line in Coconut source)


def timeToDict(time: TimeOfDay) -> T.List[Pair]:  #672 (line in Coconut source)
    """
    timeToDict :: TimeOfDay -> [(Text, GVal m)]
    """  #675 (line in Coconut source)
    return [((_coconut_op_U7e_U3e)(  #676 (line in Coconut source)
        "hours", time.todHour)),  #677 (line in Coconut source)
        ((_coconut_op_U7e_U3e)("minutes", time.todMin)),  #678 (line in Coconut source)
        ((_coconut_op_U7e_U3e)("seconds", picoToScientific(time.todSec)))]  #679 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(timeToDict)  #672 (line in Coconut source)


def localTimeToDict(time: LocalTime) -> T.List[Pair]:  #683 (line in Coconut source)
    """
    localTimeToDict :: LocalTime -> [(Text, GVal m)]
    """  #686 (line in Coconut source)
    return [*dayToDict(time.localDay), *timeToDict(time.localTimeOfDay)]  #687 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(localTimeToDict)  #683 (line in Coconut source)


def timeZoneToDict(tz: TimeZone) -> T.List[Pair]:  #690 (line in Coconut source)
    """
    timeZoneToDict :: TimeZone -> [(Text, GVal m)]
    """  #693 (line in Coconut source)
    return [((_coconut_op_U7e_U3e)(  #694 (line in Coconut source)
        "minutes", tz.timeZoneMinutes)),  #695 (line in Coconut source)
        ((_coconut_op_U7e_U3e)("summerOnly", tz.timeZoneSummerOnly)),  #696 (line in Coconut source)
        ((_coconut_op_U7e_U3e)("name", tz.timeZoneName))]  #697 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(timeZoneToDict)  #690 (line in Coconut source)


def zonedTimeToDict(time: ZonedTime) -> T.List[Pair]:  #701 (line in Coconut source)
    """
    zonedTimeToDict :: ZonedTime -> [(Text, GVal m)]
    """  #704 (line in Coconut source)
    return [((_coconut_op_U7e_U3e)("tz", time.zonedTimeZone)), *localTimeToDict(time.zonedTimeToLocalTime)]  #705 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(zonedTimeToDict)  #701 (line in Coconut source)


def timeLocaleToDict(locale: TimeLocale) -> T.List[Pair]:  #708 (line in Coconut source)
    """
    timeLocaleToDict :: TimeLocale -> [(Text, GVal m)]
    """  #711 (line in Coconut source)
    return [((_coconut_op_U7e_U3e)(  #712 (line in Coconut source)
        "wDays", [*locale.wDays,])), ((_coconut_op_U7e_U3e)(  #713 (line in Coconut source)
        "months", [*locale.months,])), ((_coconut_op_U7e_U3e)(  #714 (line in Coconut source)
        "amPm", locale.amPm)),  #715 (line in Coconut source)
        ((_coconut_op_U7e_U3e)("dateTimeFmt", locale.dateTimeFmt)),  #716 (line in Coconut source)
        ((_coconut_op_U7e_U3e)("dateFmt", locale.dateFmt)),  #717 (line in Coconut source)
        ((_coconut_op_U7e_U3e)("timeFmt", locale.timeFmt)),  #718 (line in Coconut source)
        ((_coconut_op_U7e_U3e)("time12Fmt", locale.time12Fmt)),  #719 (line in Coconut source)
        ((_coconut_op_U7e_U3e)("knownTimeZones", []))]  #720 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(timeLocaleToDict)  #708 (line in Coconut source)


@_coconut_tco  #724 (line in Coconut source)
def picoToScientific(seconds: T.Any) -> Scientific:  #724 (line in Coconut source)
    """
    picoToScientific :: Pico -> Scientific
    """  #727 (line in Coconut source)
    return _coconut_tail_call_of(scientific)(int(seconds * 10**12), -12)  #728 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(picoToScientific)  #724 (line in Coconut source)


@_coconut_tco  #731 (line in Coconut source)
def scientificToPico(x: Scientific) -> Pico:  #731 (line in Coconut source)
    """
    scientificToPico :: Scientific -> Pico
    """  #734 (line in Coconut source)
    return _coconut_tail_call_of(Pico.MkFixed)((x * Scientific(1, 12)).__floor__())  #735 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(scientificToPico)  #731 (line in Coconut source)


@_coconut_tco  #738 (line in Coconut source)
def scientificToText(x: Scientific) -> str:  #738 (line in Coconut source)
    """
    scientificToText :: Scientific -> Text
    -- a whole number, or else what it is as a Double
    """  #742 (line in Coconut source)
    return _coconut_tail_call_of(either)(show, str, floatingOrInteger(x))  #743 (line in Coconut source)


# Going back:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(scientificToText)  #738 (line in Coconut source)


_CONVERSIONS: T.Dict[T.Any, _coconut.typing.Callable[[GVal], Maybe[T.Any]]] = {  #749 (line in Coconut source)
    GVal: Just,  #750 (line in Coconut source)
    int: toInteger,  #751 (line in Coconut source)
    Scientific: toNumber,  #752 (line in Coconut source)
    float: lambda g: g.asNumber.__fmap__(toRealFloat),  #753 (line in Coconut source)
    str: lambda g: Just(g.asText),  #754 (line in Coconut source)
    bool: lambda g: Just(g.asBoolean),  #755 (line in Coconut source)
    bytes: ((lambda _coconut_obj: _coconut_obj.asBytes) if TYPE_CHECKING else _coconut.operator.attrgetter("asBytes")),  #756 (line in Coconut source)
    ByteString: ((lambda _coconut_obj: _coconut_obj.asBytes) if TYPE_CHECKING else _coconut.operator.attrgetter("asBytes")),  #757 (line in Coconut source)
    Html: lambda g: Just(g.asHtml),  #758 (line in Coconut source)
    Value: lambda g: Just(toJSON(g)),  #759 (line in Coconut source)
    type(None): lambda g: Just(None) if g.isNull else nothing,  #760 (line in Coconut source)
    (): lambda g: Just(()) if g.isNull else nothing,  #761 (line in Coconut source)
    Day: lambda g: _to_day(g),  #762 (line in Coconut source)
    TimeOfDay: lambda g: _to_time(g),  #763 (line in Coconut source)
    LocalTime: lambda g: _to_local_time(g),  #764 (line in Coconut source)
    TimeZone: lambda g: _to_zone(g),  #765 (line in Coconut source)
    ZonedTime: lambda g: _to_local_time(g).__bind__(  #766 (line in Coconut source)
        lambda time: ((_coconut_op_U7e_U21)(g, "tz")).__bind__(_to_zone).__fmap__(_coconut_partial(ZonedTime, time))),  #767 (line in Coconut source)
    TimeLocale: lambda g: Just(_to_locale(g)) if isDict(g) else nothing}  #769 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #749 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #773 (line in Coconut source)

def fromGVal(tp: TypeForm[_coconut_typevar_A_1], g: GVal) -> Maybe[_coconut_typevar_A_1]:  #773 (line in Coconut source)
    """
    fromGVal :: FromGVal m a => GVal m -> Maybe a
    -- instances define a static __fromGVal__(g), which gives a Maybe. A type
    --  that has none is read as JSON, if that can be done.
    """  #778 (line in Coconut source)
    return T.cast(T.Any, _from_gval(*type_parts(tp), g))  #779 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromGVal)  #773 (line in Coconut source)


@_coconut_tco  #782 (line in Coconut source)
def _each_of(func: _coconut.typing.Callable[[T.Any], Maybe[T.Any]], xs: T.Any) -> Maybe[T.Any]:  #782 (line in Coconut source)
    return _coconut_tail_call_of((asTypeOf))(traverse(func, xs), nothing)  #783 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_each_of)  #782 (line in Coconut source)


if TYPE_CHECKING:  #786 (line in Coconut source)
    @_coconut_tco  #786 (line in Coconut source)
    def _from_gval(tp: T.Any, args: _coconut.typing.Sequence[T.Any], g: GVal) -> Maybe[T.Any]:  #786 (line in Coconut source)

        _coconut_case_tp_0 = tp  #788 (line in Coconut source)
        if (defines)(_coconut_case_tp_0, "__fromGVal__"):  #788 (line in Coconut source)
            return _coconut_case_tp_0.__fromGVal__(g)  #788 (line in Coconut source)
        _coconut_case_tp_1 = _coconut_sentinel  #789 (line in Coconut source)
        if _coconut_case_tp_1 in _CONVERSIONS:  #789 (line in Coconut source)
            return _CONVERSIONS[_coconut_case_tp_1](g)  #789 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((args,)))  #790 (line in Coconut source)
        _coconut_case_item_2 = args  #790 (line in Coconut source)
        if _coconut.bool():  #790 (line in Coconut source)
            _coconut_case_tp_2 = _coconut_sentinel  #790 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_2, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_2, (_coconut.str, _coconut.bytes))  #790 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_2) == 1  #790 (line in Coconut source)
            _coconut_case_a_0 = _coconut_case_item_2[0]  # pyright: ignore[reportGeneralTypeIssues]  #790 (line in Coconut source)
            if _coconut_case_tp_2 == Maybe:  #790 (line in Coconut source)
                return Just(nothing) if g.isNull else fromGVal(_coconut_case_a_0, g).__fmap__(Just)  #791 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((args,)))  #792 (line in Coconut source)
        _coconut_case_item_3 = args  #792 (line in Coconut source)
        if _coconut.bool():  #792 (line in Coconut source)
            _coconut_case_tp_3 = _coconut_sentinel  #792 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_3, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_3, (_coconut.str, _coconut.bytes))  #792 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_3) == 1  #792 (line in Coconut source)
            _coconut_case_a_1 = _coconut_case_item_3[0]  # pyright: ignore[reportGeneralTypeIssues]  #792 (line in Coconut source)
            if _coconut_case_tp_3 in (list, _abc.Sequence, _abc.Iterable):  #792 (line in Coconut source)
                return g.asList.__bind__(lambda xs: _each_of(_coconut_partial(fromGVal, _coconut_case_a_1), [*xs,]))  #793 (line in Coconut source)
        _coconut_case_tp_4 = _coconut_sentinel  #794 (line in Coconut source)
        if _coconut_case_tp_4 is tuple:  #794 (line in Coconut source)
            return g.asList.__bind__(lambda xs: (  #794 (line in Coconut source)
                _each_of(_coconut_partial(fromGVal, args[0]), tuple(xs)) if args[1:] == (...,)  #795 (line in Coconut source)
                else nothing if len(xs) != len(args)  #796 (line in Coconut source)
                else _each_of(lambda a_x: fromGVal(*a_x), tuple(zip(args, xs)))))  #797 (line in Coconut source)
        _coconut_case_tp_5 = _coconut_sentinel  #799 (line in Coconut source)
        return _json_result(  #799 (line in Coconut source)
            fromJSON(_coconut_case_tp_5[args if len(args) > 1 else args[0]] if args else _coconut_case_tp_5, toJSON(g)))  #800 (line in Coconut source)


else:  #786 (line in Coconut source)
    @_coconut_tco  #786 (line in Coconut source)
    @_coconut_match_params('0 tp, args, g', {"tp": 'T.Any', "args": '_coconut.typing.Sequence[T.Any]', "g": 'GVal', "return": 'Maybe[T.Any]'})  #786 (line in Coconut source)
    def _from_gval(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #786 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #786 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #786 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #786 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #786 (line in Coconut source)
        if not _coconut_match_check_3:  #788 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #788 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("tp" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("g" in _coconut_match_kwargs)):  #788 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_args[0]  #788 (line in Coconut source)
                _coconut_match_temp_57 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("g")  #788 (line in Coconut source)
                _coconut_match_set_name_g = _coconut_match_temp_57  #788 (line in Coconut source)
                if not _coconut_match_kwargs:  #788 (line in Coconut source)
                    _coconut_match_check_3 = True  #788 (line in Coconut source)
            if _coconut_match_check_3:  #788 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #788 (line in Coconut source)
                g = _coconut_match_set_name_g  #788 (line in Coconut source)
                if (defines)(tp, "__fromGVal__"):  #788 (line in Coconut source)

                    return _coconut_tail_call_of(tp.__fromGVal__)(g)  #788 (line in Coconut source)
                else:  #788 (line in Coconut source)
                    _coconut_match_check_3 = False  #788 (line in Coconut source)

        if not _coconut_match_check_3:  #789 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #789 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("tp" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("g" in _coconut_match_kwargs)):  #789 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_args[0]  #789 (line in Coconut source)
                _coconut_match_temp_58 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("g")  #789 (line in Coconut source)
                _coconut_match_set_name_g = _coconut_match_temp_58  #789 (line in Coconut source)
                if not _coconut_match_kwargs:  #789 (line in Coconut source)
                    _coconut_match_check_3 = True  #789 (line in Coconut source)
            if _coconut_match_check_3:  #789 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #789 (line in Coconut source)
                g = _coconut_match_set_name_g  #789 (line in Coconut source)
                if tp in _CONVERSIONS:  #789 (line in Coconut source)

                    return _coconut_tail_call_of(_CONVERSIONS[tp])(g)  #789 (line in Coconut source)
                else:  #789 (line in Coconut source)
                    _coconut_match_check_3 = False  #789 (line in Coconut source)

        if not _coconut_match_check_3:  #790 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #790 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("tp" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("g" in _coconut_match_kwargs)):  #790 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_args[0]  #790 (line in Coconut source)
                _coconut_match_temp_59 = _coconut_match_args[1]  #790 (line in Coconut source)
                _coconut_match_temp_60 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("g")  #790 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_59, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_59, _coconut.list) or _coconut.isinstance(_coconut_match_temp_59, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_59, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_59) == 1):  #790 (line in Coconut source)
                    _coconut_match_set_name_a = _coconut_match_temp_59[0]  #790 (line in Coconut source)
                    _coconut_match_set_name_g = _coconut_match_temp_60  #790 (line in Coconut source)
                    if not _coconut_match_kwargs:  #790 (line in Coconut source)
                        _coconut_match_check_3 = True  #790 (line in Coconut source)
            if _coconut_match_check_3:  #790 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #790 (line in Coconut source)
                a = _coconut_match_set_name_a  #790 (line in Coconut source)
                g = _coconut_match_set_name_g  #790 (line in Coconut source)
                if tp == Maybe:  #790 (line in Coconut source)
                    if _coconut_match_check_3 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_59, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_59, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_59, _coconut.str_like_types)):  #790 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(tp, (a,), g if tp == Maybe)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #790 (line in Coconut source)

                    if g.isNull:  #791 (line in Coconut source)
                        return _coconut_tail_call_of(Just)(nothing)  #791 (line in Coconut source)
                    return _coconut_tail_call_of(fromGVal(a, g).__fmap__)(Just)  #791 (line in Coconut source)
                else:  #790 (line in Coconut source)
                    _coconut_match_check_3 = False  #790 (line in Coconut source)

        if not _coconut_match_check_3:  #792 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #792 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("tp" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("g" in _coconut_match_kwargs)):  #792 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_args[0]  #792 (line in Coconut source)
                _coconut_match_temp_61 = _coconut_match_args[1]  #792 (line in Coconut source)
                _coconut_match_temp_62 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("g")  #792 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_61, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_61, _coconut.list) or _coconut.isinstance(_coconut_match_temp_61, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_61, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_61) == 1):  #792 (line in Coconut source)
                    _coconut_match_set_name_a = _coconut_match_temp_61[0]  #792 (line in Coconut source)
                    _coconut_match_set_name_g = _coconut_match_temp_62  #792 (line in Coconut source)
                    if not _coconut_match_kwargs:  #792 (line in Coconut source)
                        _coconut_match_check_3 = True  #792 (line in Coconut source)
            if _coconut_match_check_3:  #792 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #792 (line in Coconut source)
                a = _coconut_match_set_name_a  #792 (line in Coconut source)
                g = _coconut_match_set_name_g  #792 (line in Coconut source)
                if tp in (list, _abc.Sequence, _abc.Iterable):  #792 (line in Coconut source)
                    if _coconut_match_check_3 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_61, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_61, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_61, _coconut.str_like_types)):  #792 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(tp, (a,), g if tp in (list, _abc.Sequence, _abc.Iterable))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #792 (line in Coconut source)

                    return _coconut_tail_call_of(g.asList.__bind__)(lambda xs: _each_of(_coconut_partial(fromGVal, a), [*xs,]))  #793 (line in Coconut source)
                else:  #792 (line in Coconut source)
                    _coconut_match_check_3 = False  #792 (line in Coconut source)

        if not _coconut_match_check_3:  #794 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #794 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("tp" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("args" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("g" in _coconut_match_kwargs)):  #794 (line in Coconut source)
                _coconut_match_temp_63 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("tp")  #794 (line in Coconut source)
                _coconut_match_temp_64 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("args")  #794 (line in Coconut source)
                _coconut_match_temp_65 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("g")  #794 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_temp_63  #794 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_temp_64  #794 (line in Coconut source)
                _coconut_match_set_name_g = _coconut_match_temp_65  #794 (line in Coconut source)
                if not _coconut_match_kwargs:  #794 (line in Coconut source)
                    _coconut_match_check_3 = True  #794 (line in Coconut source)
            if _coconut_match_check_3:  #794 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #794 (line in Coconut source)
                args = _coconut_match_set_name_args  #794 (line in Coconut source)
                g = _coconut_match_set_name_g  #794 (line in Coconut source)
                if tp is tuple:  #794 (line in Coconut source)

                    return _coconut_tail_call_of(g.asList.__bind__)(lambda xs: (  #794 (line in Coconut source)
                        _each_of(_coconut_partial(fromGVal, args[0]), tuple(xs)) if args[1:] == (...,)  #795 (line in Coconut source)
                        else nothing if len(xs) != len(args)  #796 (line in Coconut source)
                        else _each_of(lambda a_x: fromGVal(*a_x), tuple(zip(args, xs)))))  #797 (line in Coconut source)
                else:  #794 (line in Coconut source)
                    _coconut_match_check_3 = False  #794 (line in Coconut source)

        if not _coconut_match_check_3:  #799 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #799 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("tp" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("args" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("g" in _coconut_match_kwargs)):  #799 (line in Coconut source)
                _coconut_match_temp_66 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("tp")  #799 (line in Coconut source)
                _coconut_match_temp_67 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("args")  #799 (line in Coconut source)
                _coconut_match_temp_68 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("g")  #799 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_temp_66  #799 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_temp_67  #799 (line in Coconut source)
                _coconut_match_set_name_g = _coconut_match_temp_68  #799 (line in Coconut source)
                if not _coconut_match_kwargs:  #799 (line in Coconut source)
                    _coconut_match_check_3 = True  #799 (line in Coconut source)
            if _coconut_match_check_3:  #799 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #799 (line in Coconut source)
                args = _coconut_match_set_name_args  #799 (line in Coconut source)
                g = _coconut_match_set_name_g  #799 (line in Coconut source)

                return _coconut_tail_call_of(_json_result)(  #799 (line in Coconut source)
                    fromJSON(tp[args if len(args) > 1 else args[0]] if args else tp, toJSON(g)))  #800 (line in Coconut source)



        if _coconut_match_check_3 is False:  #786 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _from_gval', _coconut_match_args, _coconut_match_kwargs)  #786 (line in Coconut source)




if TYPE_CHECKING:  #804 (line in Coconut source)
    @_coconut_tco  #804 (line in Coconut source)
    def _json_result(result: T.Any) -> Maybe[T.Any]:  #804 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_1() -> None:  #804 (line in Coconut source)
            if _coconut.isinstance(result, _coconut.unhandled_data_type(Success, 1)[0] or Success) or _coconut.isinstance(result, _coconut.unhandled_data_type(Error, 1)[0] or Error):  #804 (line in Coconut source)
                pass  #804 (line in Coconut source)
            else:  #804 (line in Coconut source)
                _coconut.match_must_be_total(result)  #804 (line in Coconut source)
        _coconut_case_fields_13 = _coconut_match_fields(None, Success, 'Success', 1)  # type: _coconut_matched_fields  #806 (line in Coconut source)
        _coconut_case_fields_14 = _coconut_match_fields(None, Error, 'Error', 1)  # type: _coconut_matched_fields  #807 (line in Coconut source)
        if _coconut.isinstance(result, Success):  #806 (line in Coconut source)
            x = _coconut.data_fields_tuple(_coconut.fields_of(Success)(result))[0]  #806 (line in Coconut source)
            return Just(x)  #806 (line in Coconut source)
        if _coconut.isinstance(result, Error):  #807 (line in Coconut source)
            return nothing  #807 (line in Coconut source)


        raise _coconut.NotImplementedError  #804 (line in Coconut source)
else:  #804 (line in Coconut source)
    @_coconut_tco  #804 (line in Coconut source)
    @_coconut_match_params('1 result', {"result": 'T.Any', "return": 'Maybe[T.Any]'})  #804 (line in Coconut source)
    def _json_result(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #804 (line in Coconut source)

        _coconut_match_check_4 = False  # type: _coconut.bool  #804 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #804 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #804 (line in Coconut source)
        if not _coconut_match_check_4:  #806 (line in Coconut source)
            if _coconut_match_args_len == 1:  #806 (line in Coconut source)
                _coconut_match_temp_69 = _coconut_match_args[0]  #806 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_69, Success if TYPE_CHECKING or _coconut_type(Success) is _coconut_type else _coconut_checkable(Success)):  #806 (line in Coconut source)
                    _coconut_match_temp_70 = _coconut_match_fields(_coconut_match_temp_69, Success, 'Success', 1)  # type: _coconut_matched_fields  #806 (line in Coconut source)
                    if _coconut_match_temp_70 is not None:  #806 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_70[0]  #806 (line in Coconut source)
                        if not _coconut_match_kwargs:  #806 (line in Coconut source)
                            _coconut_match_check_4 = True  #806 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_70 is None:  #806 (line in Coconut source)
                        _coconut_match_check_4 = None  #806 (line in Coconut source)
                        _coconut_match_left_out_3 = (_coconut_match_temp_69, Success, 'Success', 1, ())  #806 (line in Coconut source)
            if _coconut_match_check_4:  #806 (line in Coconut source)
                x = _coconut_match_set_name_x  #806 (line in Coconut source)

                return _coconut_tail_call_of(Just)(x)  #806 (line in Coconut source)

        if not _coconut_match_check_4:  #807 (line in Coconut source)
            if _coconut_match_args_len == 1:  #807 (line in Coconut source)
                _coconut_match_temp_71 = _coconut_match_args[0]  #807 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_71, Error if TYPE_CHECKING or _coconut_type(Error) is _coconut_type else _coconut_checkable(Error)):  #807 (line in Coconut source)
                    _coconut_match_temp_72 = _coconut_match_fields(_coconut_match_temp_71, Error, 'Error', 1)  # type: _coconut_matched_fields  #807 (line in Coconut source)
                    if _coconut_match_temp_72 is not None:  #807 (line in Coconut source)
                        if not _coconut_match_kwargs:  #807 (line in Coconut source)
                            _coconut_match_check_4 = True  #807 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_72 is None:  #807 (line in Coconut source)
                        _coconut_match_check_4 = None  #807 (line in Coconut source)
                        _coconut_match_left_out_3 = (_coconut_match_temp_71, Error, 'Error', 1, ())  #807 (line in Coconut source)
            if _coconut_match_check_4:  #807 (line in Coconut source)

                return nothing  #807 (line in Coconut source)



        if not _coconut_match_check_4:  #804 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _json_result', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_4 is None and _coconut_match_left_out_3)  #804 (line in Coconut source)




_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #810 (line in Coconut source)

@_coconut_tco  #813 (line in Coconut source)
def fromGValEither(tp: TypeForm[_coconut_typevar_A_2], g: GVal) -> Either[str, _coconut_typevar_A_2]:  #810 (line in Coconut source)
    """
    fromGValEither :: FromGVal m a => GVal m -> Either String a
    """  #813 (line in Coconut source)
    return _coconut_tail_call_of(maybe)(Left("Conversion from GVal failed"), Right, fromGVal(tp, g))  #814 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromGValEither)  #810 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #817 (line in Coconut source)

@_coconut_tco  #820 (line in Coconut source)
def fromGValM(tp: TypeForm[_coconut_typevar_A_3], g: GVal) -> Monadic[_coconut_typevar_A_3]:  #817 (line in Coconut source)
    """
    fromGValM :: (MonadFail m, FromGVal m a) => GVal m -> m a
    """  #820 (line in Coconut source)
    from prelude.base.classes import fail  #821 (line in Coconut source)
    from prelude.base.classes import pure  #821 (line in Coconut source)
    return _coconut_tail_call_of(either)(fail, pure, fromGValEither(tp, g))  #822 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromGValM)  #817 (line in Coconut source)


@_coconut_tco  #825 (line in Coconut source)
def _parts(g: GVal, names: _coconut.typing.Sequence[str], types: _coconut.typing.Sequence[T.Any]) -> Maybe[T.List[T.Any]]:  #825 (line in Coconut source)
    """The values at some keys, as some types."""  #826 (line in Coconut source)
    return _coconut_tail_call_of(_each_of)(  #827 (line in Coconut source)
        lambda name_tp: ((_coconut_op_U7e_U21)(g, name_tp[0])).__bind__(_coconut_partial(fromGVal, name_tp[1])),  #828 (line in Coconut source)
        list(zip(names, types)))  #829 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_parts)  #825 (line in Coconut source)


@_coconut_tco  #833 (line in Coconut source)
def _to_day(g: GVal) -> Maybe[Day]:  #833 (line in Coconut source)
    return _coconut_tail_call_of(_parts(g, ["year", "month", "day"], [int, int, int]).__fmap__)(  #834 (line in Coconut source)
        lambda ymd: fromGregorian(*ymd))  #835 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_to_day)  #833 (line in Coconut source)


@_coconut_tco  #839 (line in Coconut source)
def _to_time(g: GVal) -> Maybe[TimeOfDay]:  #839 (line in Coconut source)
    return _coconut_tail_call_of(_parts(g, ["hours", "minutes", "seconds"], [int, int, Scientific]).__fmap__)(  #840 (line in Coconut source)
        lambda hms: TimeOfDay(hms[0], hms[1], scientificToPico(hms[2])))  #841 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_to_time)  #839 (line in Coconut source)


@_coconut_tco  #845 (line in Coconut source)
def _to_local_time(g: GVal) -> Maybe[LocalTime]:  #845 (line in Coconut source)
    _coconut_where_own_day_0 = _to_day(g)  #847 (line in Coconut source)
    _coconut_where_own_time_0 = _to_time(g)  #848 (line in Coconut source)
    _coconut_where_day_0 = _coconut_where_own_day_0 if isJust(_coconut_where_own_day_0) else ((_coconut_op_U7e_U21)(g, "date")).__bind__(_to_day)  #849 (line in Coconut source)
    _coconut_where_time_0 = _coconut_where_own_time_0 if isJust(_coconut_where_own_time_0) else ((_coconut_op_U7e_U21)(g, "time")).__bind__(_to_time)  #850 (line in Coconut source)


    return _coconut_tail_call_of(_coconut_where_day_0.__bind__)(lambda d: _coconut_where_time_0.__fmap__(_coconut_partial(LocalTime, d)))  #846 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_to_local_time)  #845 (line in Coconut source)


@_coconut_tco  #853 (line in Coconut source)
def _to_zone(g: GVal) -> Maybe[TimeZone]:  #853 (line in Coconut source)
    return _coconut_tail_call_of(_parts(g, ["minutes", "summerOnly", "name"], [int, bool, str]).__fmap__)(  #854 (line in Coconut source)
        lambda parts: TimeZone(*parts))  #855 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_to_zone)  #853 (line in Coconut source)


@_coconut_tco  #859 (line in Coconut source)
def _to_locale(g: GVal) -> TimeLocale:  #859 (line in Coconut source)
    """The locale that g describes, with English for what it leaves out."""  #860 (line in Coconut source)
    return _coconut_tail_call_of(TimeLocale)(**{  #861 (line in Coconut source)
        name: fromMaybe(  #862 (line in Coconut source)
            getattr(defaultTimeLocale, name), ((_coconut_op_U7e_U21)(g, name)).__bind__(_coconut_partial(fromGVal, tp)))  #863 (line in Coconut source)
        for name, tp in _LOCALE_TYPES.items()})  #865 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_to_locale)  #859 (line in Coconut source)


_LOCALE_TYPES: T.Dict[str, T.Any] = {  #869 (line in Coconut source)
    "wDays": T.List[T.Tuple[str, str]],  #870 (line in Coconut source)
    "months": T.List[T.Tuple[str, str]],  #871 (line in Coconut source)
    "amPm": T.Tuple[str, str],  #872 (line in Coconut source)
    "dateTimeFmt": str,  #873 (line in Coconut source)
    "dateFmt": str,  #874 (line in Coconut source)
    "timeFmt": str,  #875 (line in Coconut source)
    "time12Fmt": str,  #876 (line in Coconut source)
    "knownTimeZones": T.List[TimeZone]}  #877 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #869 (line in Coconut source)


__all__ = [  #881 (line in Coconut source)
    "Arguments",  #882 (line in Coconut source)
    "asHashMap",  #883 (line in Coconut source)
    "dayToDict",  #884 (line in Coconut source)
    "dict",  #885 (line in Coconut source)
    "dict_of",  #886 (line in Coconut source)
    "fromFunction",  #887 (line in Coconut source)
    "fromGVal",  #888 (line in Coconut source)
    "fromGValEither",  #889 (line in Coconut source)
    "fromGValM",  #890 (line in Coconut source)
    "Function",  #891 (line in Coconut source)
    "gappend",  #892 (line in Coconut source)
    "gcons",  #893 (line in Coconut source)
    "GVal",  #894 (line in Coconut source)
    "isDict",  #895 (line in Coconut source)
    "isList",  #896 (line in Coconut source)
    "keys",  #897 (line in Coconut source)
    "list_",  #898 (line in Coconut source)
    "localTimeToDict",  #899 (line in Coconut source)
    "lookupIndex",  #900 (line in Coconut source)
    "lookupKey",  #901 (line in Coconut source)
    "lookupLoose",  #902 (line in Coconut source)
    "lookupLooseDef",  #903 (line in Coconut source)
    "marshalFunction",  #904 (line in Coconut source)
    "marshalGVal",  #905 (line in Coconut source)
    "marshalGValEx",  #906 (line in Coconut source)
    "matchFuncArgs",  #907 (line in Coconut source)
    "null",  #908 (line in Coconut source)
    "orderedDict",  #909 (line in Coconut source)
    "Pair",  #910 (line in Coconut source)
    "picoToScientific",  #911 (line in Coconut source)
    "scientificToPico",  #912 (line in Coconut source)
    "scientificToText",  #913 (line in Coconut source)
    "timeLocaleToDict",  #914 (line in Coconut source)
    "timeToDict",  #915 (line in Coconut source)
    "timeZoneToDict",  #916 (line in Coconut source)
    "toBoolean",  #917 (line in Coconut source)
    "toFunction",  #918 (line in Coconut source)
    "toGVal",  #919 (line in Coconut source)
    "toInt",  #920 (line in Coconut source)
    "toInt0",  #921 (line in Coconut source)
    "toIntDef",  #922 (line in Coconut source)
    "toInteger",  #923 (line in Coconut source)
    "toNumber",  #924 (line in Coconut source)
    "zonedTimeToDict", "_coconut_op_U7e_U3e", "_coconut_op_U7e_U21"]  #925 (line in Coconut source)
