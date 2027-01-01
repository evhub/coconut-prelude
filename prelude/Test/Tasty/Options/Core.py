#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x22596d08

# Compiled with Coconut version 3.4.0-post_dev141
# This file was compiled from ../../../../prelude-source/Test/Tasty/Options/Core.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Test.Tasty.Options.Core: the options that every test suite has.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev141', '39', True)
    _coconut_cached__coconut__ = _coconut_sys.modules.get('__coconut__')
    _coconut_file_dir = _coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.abspath(__file__)))))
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
            _coconut_module_name = ".".join((__name__ if "__path__" in globals() else __name__.rpartition(".")[0]).split(".")[:-3])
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



import re as _re  #5 (line in Coconut source)

from prelude.base.classes import mappend  #7 (line in Coconut source)
from prelude.base.classes import fmap  #7 (line in Coconut source)
from prelude.base.deriving import deriving  #8 (line in Coconut source)
from prelude.base.deriving import Ord  #8 (line in Coconut source)
from prelude.base.types import Maybe  #9 (line in Coconut source)
from prelude.base.types import Just  #9 (line in Coconut source)
from prelude.base.types import nothing  #9 (line in Coconut source)
from prelude.Control.Concurrent import getNumCapabilities  #10 (line in Coconut source)
from prelude.base.io import unsafePerformIO  #11 (line in Coconut source)
from prelude.Options.Applicative import metavar  #12 (line in Coconut source)
from prelude.Options.Applicative import short  #12 (line in Coconut source)
from prelude.Options.Applicative import Parser  #12 (line in Coconut source)
from prelude.Test.Tasty.Options import IsOption  #13 (line in Coconut source)
from prelude.Test.Tasty.Options import Option  #13 (line in Coconut source)
from prelude.Test.Tasty.Options import mkFlagCLParser  #13 (line in Coconut source)
from prelude.Test.Tasty.Options import mkOptionCLParser  #13 (line in Coconut source)
from prelude.Test.Tasty.Options import safeRead  #13 (line in Coconut source)
from prelude.Test.Tasty.Options import safeReadBool  #13 (line in Coconut source)
from prelude.Test.Tasty.Options import idm  #13 (line in Coconut source)
from prelude.Test.Tasty.Patterns import TestPattern  #16 (line in Coconut source)


@deriving(Ord)  #19 (line in Coconut source)
class NumThreads(_coconut.NamedTuple("NumThreads", [("getNumThreads", 'int')]), IsOption):  #20 (line in Coconut source)
    """
    newtype NumThreads = NumThreads {getNumThreads :: Int}
    -- how many tests can run at once (by default, only one on a Python with
    --  a global interpreter lock)
    """  #25 (line in Coconut source)
    __slots__ = ()  #20 (line in Coconut source)
    _coconut_is_data = True  #20 (line in Coconut source)
    __match_args__ = ('getNumThreads',)  #20 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #20 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #20 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #20 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #20 (line in Coconut source)
    def __eq__(self, other):  #20 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #20 (line in Coconut source)
    def __hash__(self):  #20 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #20 (line in Coconut source)
    if not TYPE_CHECKING:  #20 (line in Coconut source)
        getNumThreads: int  #20 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #20 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #20 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #20 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #20 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #20 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (getNumThreads,) = _coconut.data_field_getters(1)  #20 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #20 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #20 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #20 (line in Coconut source)
        __iter_getitem__ = None  #20 (line in Coconut source)
    __optionName__ = "num-threads"  #26 (line in Coconut source)
    __optionHelp__ = "Number of threads to use for tests execution"  #27 (line in Coconut source)

    @staticmethod  #29 (line in Coconut source)
    @_coconut_tco  #30 (line in Coconut source)
    def __defaultValue__() -> NumThreads:  #30 (line in Coconut source)
        return _coconut_tail_call_of(NumThreads)(  #30 (line in Coconut source)
            unsafePerformIO(getNumCapabilities))  #31 (line in Coconut source)


    @staticmethod  #34 (line in Coconut source)
    @_coconut_tco  #35 (line in Coconut source)
    def __parseValue__(text: str) -> Maybe[NumThreads]:  #35 (line in Coconut source)
        _coconut_case_match_to_0 = safeRead(int, text)  #35 (line in Coconut source)
        _coconut_case_match_check_0 = False  # type: _coconut.bool  #36 (line in Coconut source)
        if TYPE_CHECKING:  #36 (line in Coconut source)
            _coconut_match_set_name_n = _coconut.unmatched  #36 (line in Coconut source)
            n = _coconut.unmatched  #36 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #36 (line in Coconut source)
            _coconut_match_temp_0 = _coconut_match_fields(_coconut_case_match_to_0, Just, 'Just', 1)  # type: _coconut_matched_fields  #36 (line in Coconut source)
            if _coconut_match_temp_0 is not None:  #36 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_match_temp_0[0]  #36 (line in Coconut source)
                _coconut_case_match_check_0 = True  #36 (line in Coconut source)
        if _coconut_case_match_check_0:  #36 (line in Coconut source)
            n = _coconut_match_set_name_n  #36 (line in Coconut source)
        if _coconut_case_match_check_0 and not (n > 0):  #36 (line in Coconut source)
            _coconut_case_match_check_0 = False  #36 (line in Coconut source)

        if _coconut_case_match_check_0 is True:  #36 (line in Coconut source)
            if TYPE_CHECKING:  #36 (line in Coconut source)
                assert n > 0  #36 (line in Coconut source)
            return _coconut_tail_call_of(Just)(NumThreads(n))  #36 (line in Coconut source)
        return nothing  #37 (line in Coconut source)


    @staticmethod  #39 (line in Coconut source)
    @_coconut_tco  #40 (line in Coconut source)
    def __showDefaultValue__(x: NumThreads) -> Maybe[str]:  #40 (line in Coconut source)
        return _coconut_tail_call_of(Just)(  #40 (line in Coconut source)
            "# of cores/capabilities")  #41 (line in Coconut source)


    @classmethod  #44 (line in Coconut source)
    @_coconut_tco  #45 (line in Coconut source)
    def __optionCLParser__(cls) -> Parser:  #45 (line in Coconut source)
        return _coconut_tail_call_of(mkOptionCLParser)(  #45 (line in Coconut source)
            cls, (mappend)(short("j"), metavar("NUMBER")))  #46 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('getNumThreads',))  #45 (line in Coconut source)

@deriving(Ord)  #50 (line in Coconut source)
@_coconut.class_named(_coconut_py_str('Timeout'))  #51 (line in Coconut source)
class _coconut_union_Timeout(_coconut.union_base, IsOption):  #51 (line in Coconut source)
    """
    data Timeout = Timeout Integer String | NoTimeout
    -- how long each test can take: a number of microseconds, and how to show
    --  it. The first constructor is TimeoutAfter here, since a union can't
    --  have a variant with its own name; make one with mkTimeout
    """  #57 (line in Coconut source)
    __slots__ = ()  #51 (line in Coconut source)
    if TYPE_CHECKING:  #51 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[TimeoutAfter], _coconut.typing.Type[NoTimeout]], ...]]'  #51 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Timeout]]'  #51 (line in Coconut source)
    else:  #51 (line in Coconut source)
        _coconut_union_variants = ('TimeoutAfter', 'NoTimeout')  #51 (line in Coconut source)
    __optionName__ = "timeout"  #61 (line in Coconut source)
    __optionHelp__ = "Timeout for individual tests (suffixes: ms,s,m,h; default: s)"  #62 (line in Coconut source)

    @staticmethod  #64 (line in Coconut source)
    def __defaultValue__() -> Timeout:  #65 (line in Coconut source)
        return NoTimeout()  #65 (line in Coconut source)


    @staticmethod  #67 (line in Coconut source)
    @_coconut_tco  #68 (line in Coconut source)
    def __parseValue__(text: str) -> Maybe[Timeout]:  #68 (line in Coconut source)
        return _coconut_tail_call_of((fmap))(  #68 (line in Coconut source)
            lambda n: TimeoutAfter(n, text),  #69 (line in Coconut source)
            parseDuration(  #68 (line in Coconut source)
            text))  #69 (line in Coconut source)


    @classmethod  #72 (line in Coconut source)
    @_coconut_tco  #73 (line in Coconut source)
    def __optionCLParser__(cls) -> Parser:  #73 (line in Coconut source)
        return _coconut_tail_call_of(mkOptionCLParser)(  #73 (line in Coconut source)
            cls, (mappend)(short("t"), metavar("DURATION")))  #74 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #51 (line in Coconut source)
class TimeoutAfter(_coconut_union_Timeout, _coconut.NamedTuple("TimeoutAfter", [("micros", 'int'), ("shown", 'str')]), _coconut.union_variant, IsOption):  #58 (line in Coconut source)
    __slots__ = ()  #58 (line in Coconut source)
    _coconut_is_data = True  #58 (line in Coconut source)
    __match_args__ = ('micros', 'shown')  #58 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #58 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #58 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #58 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #58 (line in Coconut source)
    def __eq__(self, other):  #58 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #58 (line in Coconut source)
    def __hash__(self):  #58 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #58 (line in Coconut source)
    if not TYPE_CHECKING:  #58 (line in Coconut source)
        micros: int  #58 (line in Coconut source)
        shown: str  #58 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #58 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #58 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #58 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #58 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #58 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (micros, shown,) = _coconut.data_field_getters(2)  #58 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #58 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #58 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #58 (line in Coconut source)
        __iter_getitem__ = None  #58 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('micros', 'shown'))  #58 (line in Coconut source)
class NoTimeout(_coconut_union_Timeout, _coconut.collections.namedtuple("NoTimeout", ()), _coconut.union_variant, IsOption):  #59 (line in Coconut source)
    __slots__ = ()  #59 (line in Coconut source)
    _coconut_is_data = True  #59 (line in Coconut source)
    __match_args__ = ()  #59 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #59 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #59 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #59 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #59 (line in Coconut source)
    def __eq__(self, other):  #59 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #59 (line in Coconut source)
    def __hash__(self):  #59 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #59 (line in Coconut source)
    if not TYPE_CHECKING:  #59 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #59 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #59 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #59 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #59 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #59 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #59 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #59 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #59 (line in Coconut source)
        __iter_getitem__ = None  #59 (line in Coconut source)

if TYPE_CHECKING:  #51 (line in Coconut source)
    Timeout: _coconut.typing.TypeAlias = TimeoutAfter | NoTimeout  #51 (line in Coconut source)
else:  #51 (line in Coconut source)
    _coconut_union_Timeout.__union_variants__ = (TimeoutAfter, NoTimeout)  #51 (line in Coconut source)
    _coconut_union_Timeout.__union__ = _coconut_union_Timeout  #51 (line in Coconut source)
    Timeout = _coconut_union_Timeout  #51 (line in Coconut source)

_seconds = {"ms": 0.001, "": 1, "s": 1, "m": 60, "h": 3600}  #78 (line in Coconut source)


@_coconut_tco  #81 (line in Coconut source)
def parseDuration(text: str) -> Maybe[int]:  #81 (line in Coconut source)
    """
    parseDuration :: String -> Maybe Integer
    -- the microseconds in something like 10, 1.5s, 200ms, 3m, or 1h
    """  #85 (line in Coconut source)
    _coconut_where_found_0 = _re.fullmatch(r"\s*(\d+(?:\.\d+)?)\s*(ms|s|m|h|)", text)  #89 (line in Coconut source)


    if _coconut_where_found_0:  #87 (line in Coconut source)
        return _coconut_tail_call_of(Just)(round(float(_coconut_where_found_0[1]) * _seconds[_coconut_where_found_0[2]] * 10**6))  #87 (line in Coconut source)
    return nothing  #87 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseDuration)  #81 (line in Coconut source)


def mkTimeout(micros: int) -> Timeout:  #92 (line in Coconut source)
    """
    mkTimeout :: Integer -> Timeout
    """  #95 (line in Coconut source)
    return TimeoutAfter(micros, f"{micros / 10**6:.6f}".rstrip("0").rstrip(".") + "s")  #96 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mkTimeout)  #92 (line in Coconut source)


@deriving(Ord)  #99 (line in Coconut source)
class HideProgress(_coconut.NamedTuple("HideProgress", [("getHideProgress", 'bool')]), IsOption):  #100 (line in Coconut source)
    """
    newtype HideProgress = HideProgress {getHideProgress :: Bool}
    """  #103 (line in Coconut source)
    __slots__ = ()  #100 (line in Coconut source)
    _coconut_is_data = True  #100 (line in Coconut source)
    __match_args__ = ('getHideProgress',)  #100 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #100 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #100 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #100 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #100 (line in Coconut source)
    def __eq__(self, other):  #100 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #100 (line in Coconut source)
    def __hash__(self):  #100 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #100 (line in Coconut source)
    if not TYPE_CHECKING:  #100 (line in Coconut source)
        getHideProgress: bool  #100 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #100 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #100 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #100 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #100 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #100 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (getHideProgress,) = _coconut.data_field_getters(1)  #100 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #100 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #100 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #100 (line in Coconut source)
        __iter_getitem__ = None  #100 (line in Coconut source)
    __optionName__ = "hide-progress"  #104 (line in Coconut source)
    __optionHelp__ = "Do not show progress"  #105 (line in Coconut source)

    @staticmethod  #107 (line in Coconut source)
    @_coconut_tco  #108 (line in Coconut source)
    def __defaultValue__() -> HideProgress:  #108 (line in Coconut source)
        return _coconut_tail_call_of(HideProgress)(False)  #108 (line in Coconut source)


    @staticmethod  #110 (line in Coconut source)
    @_coconut_tco  #111 (line in Coconut source)
    def __parseValue__(text: str) -> Maybe[HideProgress]:  #111 (line in Coconut source)
        return _coconut_tail_call_of((fmap))(  #111 (line in Coconut source)
            HideProgress,  #112 (line in Coconut source)
            safeReadBool(text))  #111 (line in Coconut source)


    @classmethod  #115 (line in Coconut source)
    @_coconut_tco  #116 (line in Coconut source)
    def __optionCLParser__(cls) -> Parser:  #116 (line in Coconut source)
        return _coconut_tail_call_of(mkFlagCLParser)(idm, HideProgress(True))  #116 (line in Coconut source)


    #: coreOptions :: [OptionDescription]

    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('getHideProgress',))  #116 (line in Coconut source)

coreOptions = [Option(TestPattern), Option(Timeout), Option(HideProgress)]  #120 (line in Coconut source)


__all__ = [  #123 (line in Coconut source)
    "NumThreads",  #124 (line in Coconut source)
    "Timeout",  #125 (line in Coconut source)
    "TimeoutAfter",  #126 (line in Coconut source)
    "NoTimeout",  #127 (line in Coconut source)
    "parseDuration",  #128 (line in Coconut source)
    "mkTimeout",  #129 (line in Coconut source)
    "HideProgress",  #130 (line in Coconut source)
    "coreOptions"]  #131 (line in Coconut source)
