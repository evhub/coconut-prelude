#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xed014a07

# Compiled with Coconut version 3.4.0-post_dev140
# This file was compiled from ../../../prelude-source/Test/Tasty/Falsify.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Test.Tasty.Falsify: falsify's properties as tests for tasty (the tasty-falsify
package).

    main = defaultMain(testGroup("lists", [
        testProperty("reverse", prop_reverse()),
        testPropertyWith(TestOptions(expectFailure=True), "sorted", prop_sorted()),
    ]))

A failure says which --falsify-replay option runs the same test again.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev140', '39', True)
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



if TYPE_CHECKING:  #13 (line in Coconut source)
    import typing as T  #13 (line in Coconut source)
else:  #13 (line in Coconut source)
    try:  #13 (line in Coconut source)
        T = _coconut.typing  #13 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #13 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #13 (line in Coconut source)

from prelude.base.classes import fmap  #15 (line in Coconut source)
from prelude.base.io import IO  #16 (line in Coconut source)
from prelude.base.types import Just  #17 (line in Coconut source)
from prelude.base.types import Maybe  #17 (line in Coconut source)
from prelude.base.types import either  #17 (line in Coconut source)
from prelude.base.types import maybe  #17 (line in Coconut source)
from prelude.base.types import nothing  #17 (line in Coconut source)
from prelude.Test.Falsify.Driver import Options  #18 (line in Coconut source)
from prelude.Test.Falsify.Driver import ReplaySeed  #18 (line in Coconut source)
from prelude.Test.Falsify.Driver import falsify  #18 (line in Coconut source)
from prelude.Test.Falsify.Driver import parseReplaySeed  #18 (line in Coconut source)
from prelude.Test.Falsify.Driver import renderTestOutcome  #18 (line in Coconut source)
from prelude.Test.Falsify.Internal.Property import Property  #25 (line in Coconut source)
from prelude.Test.Tasty.Options import IsOption  #26 (line in Coconut source)
from prelude.Test.Tasty.Options import Option  #26 (line in Coconut source)
from prelude.Test.Tasty.Options import OptionSet  #26 (line in Coconut source)
from prelude.Test.Tasty.Options import lookupOption  #26 (line in Coconut source)
from prelude.Test.Tasty.Options import safeRead  #26 (line in Coconut source)
from prelude.Test.Tasty.Options import safeReadBool  #26 (line in Coconut source)
from prelude.Test.Tasty.Providers import IsTest  #34 (line in Coconut source)
from prelude.Test.Tasty.Providers import Progress  #34 (line in Coconut source)
from prelude.Test.Tasty.Providers import Result  #34 (line in Coconut source)
from prelude.Test.Tasty.Providers import TestName  #34 (line in Coconut source)
from prelude.Test.Tasty.Providers import TestTree  #34 (line in Coconut source)
from prelude.Test.Tasty.Providers import singleTest  #34 (line in Coconut source)
from prelude.Test.Tasty.Providers import testFailed  #34 (line in Coconut source)
from prelude.Test.Tasty.Providers import testPassed  #34 (line in Coconut source)


# Options:


@_coconut_tco  #42 (line in Coconut source)
def _number(text: str) -> Maybe[int]:  #42 (line in Coconut source)
    return _coconut_tail_call_of(safeRead)(int, text.replace("_", ""))  #42 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_number)  #42 (line in Coconut source)


class Tests(_coconut.NamedTuple("Tests", [("getTests", 'int')]), IsOption):  #45 (line in Coconut source)
    """
    newtype Tests = Tests {getTests :: Word}
    """  #48 (line in Coconut source)
    __slots__ = ()  #45 (line in Coconut source)
    _coconut_is_data = True  #45 (line in Coconut source)
    __match_args__ = ('getTests',)  #45 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #45 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #45 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #45 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #45 (line in Coconut source)
    def __eq__(self, other):  #45 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #45 (line in Coconut source)
    def __hash__(self):  #45 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #45 (line in Coconut source)
    if not TYPE_CHECKING:  #45 (line in Coconut source)
        getTests: int  #45 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #45 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #45 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #45 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #45 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #45 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (getTests,) = _coconut.data_field_getters(1)  #45 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #45 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #45 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #45 (line in Coconut source)
        __iter_getitem__ = None  #45 (line in Coconut source)
    __optionName__ = "falsify-tests"  #49 (line in Coconut source)
    __optionHelp__ = "Number of test cases to generate"  #50 (line in Coconut source)

    @staticmethod  #52 (line in Coconut source)
    def __defaultValue__() -> Tests:  #53 (line in Coconut source)
        return Tests(Options().tests)  #53 (line in Coconut source)


    @staticmethod  #55 (line in Coconut source)
    @_coconut_tco  #56 (line in Coconut source)
    def __parseValue__(text: str) -> Maybe[Tests]:  #56 (line in Coconut source)
        return _coconut_tail_call_of((fmap))(Tests, _number(text))  #56 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('getTests',))  #56 (line in Coconut source)

class MaxShrinks(_coconut.NamedTuple("MaxShrinks", [("getMaxShrinks", 'Maybe[int]')]), IsOption):  #59 (line in Coconut source)
    """
    newtype MaxShrinks = MaxShrinks {getMaxShrinks :: Maybe Word}
    """  #62 (line in Coconut source)
    __slots__ = ()  #59 (line in Coconut source)
    _coconut_is_data = True  #59 (line in Coconut source)
    __match_args__ = ('getMaxShrinks',)  #59 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #59 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #59 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #59 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #59 (line in Coconut source)
    def __eq__(self, other):  #59 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #59 (line in Coconut source)
    def __hash__(self):  #59 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #59 (line in Coconut source)
    if not TYPE_CHECKING:  #59 (line in Coconut source)
        getMaxShrinks: Maybe[int]  #59 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #59 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #59 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #59 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #59 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #59 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (getMaxShrinks,) = _coconut.data_field_getters(1)  #59 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #59 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #59 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #59 (line in Coconut source)
        __iter_getitem__ = None  #59 (line in Coconut source)
    __optionName__ = "falsify-shrinks"  #63 (line in Coconut source)
    __optionHelp__ = "Number of times that a failing test can shrink"  #64 (line in Coconut source)

    @staticmethod  #66 (line in Coconut source)
    def __defaultValue__() -> MaxShrinks:  #67 (line in Coconut source)
        return MaxShrinks(nothing)  #67 (line in Coconut source)


    @staticmethod  #69 (line in Coconut source)
    @_coconut_tco  #70 (line in Coconut source)
    def __parseValue__(text: str) -> Maybe[MaxShrinks]:  #70 (line in Coconut source)
        return _coconut_tail_call_of((fmap))(_coconut_base_compose(Just, (MaxShrinks, 0, False)), _number(text))  #71 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('getMaxShrinks',))  #71 (line in Coconut source)

class Replay(_coconut.NamedTuple("Replay", [("getReplay", 'Maybe[ReplaySeed]')]), IsOption):  #74 (line in Coconut source)
    """
    newtype Replay = Replay {getReplay :: Maybe ReplaySeed}
    """  #77 (line in Coconut source)
    __slots__ = ()  #74 (line in Coconut source)
    _coconut_is_data = True  #74 (line in Coconut source)
    __match_args__ = ('getReplay',)  #74 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #74 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #74 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #74 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #74 (line in Coconut source)
    def __eq__(self, other):  #74 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #74 (line in Coconut source)
    def __hash__(self):  #74 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #74 (line in Coconut source)
    if not TYPE_CHECKING:  #74 (line in Coconut source)
        getReplay: Maybe[ReplaySeed]  #74 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #74 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #74 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #74 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #74 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #74 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (getReplay,) = _coconut.data_field_getters(1)  #74 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #74 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #74 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #74 (line in Coconut source)
        __iter_getitem__ = None  #74 (line in Coconut source)
    __optionName__ = "falsify-replay"  #78 (line in Coconut source)
    __optionHelp__ = "Random seed to use for replaying test"  #79 (line in Coconut source)

    @staticmethod  #81 (line in Coconut source)
    def __defaultValue__() -> Replay:  #82 (line in Coconut source)
        return Replay(nothing)  #82 (line in Coconut source)


    @staticmethod  #84 (line in Coconut source)
    @_coconut_tco  #85 (line in Coconut source)
    def __parseValue__(text: str) -> Maybe[Replay]:  #85 (line in Coconut source)
        return _coconut_tail_call_of(either)(const(nothing), lambda seed: Just(Replay(Just(seed))), parseReplaySeed(text))  #86 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('getReplay',))  #86 (line in Coconut source)

class MaxRatio(_coconut.NamedTuple("MaxRatio", [("getMaxRatio", 'int')]), IsOption):  #89 (line in Coconut source)
    """
    newtype MaxRatio = MaxRatio {getMaxRatio :: Word}
    """  #92 (line in Coconut source)
    __slots__ = ()  #89 (line in Coconut source)
    _coconut_is_data = True  #89 (line in Coconut source)
    __match_args__ = ('getMaxRatio',)  #89 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #89 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #89 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #89 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #89 (line in Coconut source)
    def __eq__(self, other):  #89 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #89 (line in Coconut source)
    def __hash__(self):  #89 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #89 (line in Coconut source)
    if not TYPE_CHECKING:  #89 (line in Coconut source)
        getMaxRatio: int  #89 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #89 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #89 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #89 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #89 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #89 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (getMaxRatio,) = _coconut.data_field_getters(1)  #89 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #89 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #89 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #89 (line in Coconut source)
        __iter_getitem__ = None  #89 (line in Coconut source)
    __optionName__ = "falsify-max-ratio"  #93 (line in Coconut source)
    __optionHelp__ = "Maximum number of discarded tests per successful test"  #94 (line in Coconut source)

    @staticmethod  #96 (line in Coconut source)
    def __defaultValue__() -> MaxRatio:  #97 (line in Coconut source)
        return MaxRatio(Options().maxRatio)  #97 (line in Coconut source)


    @staticmethod  #99 (line in Coconut source)
    @_coconut_tco  #100 (line in Coconut source)
    def __parseValue__(text: str) -> Maybe[MaxRatio]:  #100 (line in Coconut source)
        return _coconut_tail_call_of((fmap))(MaxRatio, _number(text))  #100 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('getMaxRatio',))  #100 (line in Coconut source)

class Verbose(_coconut.NamedTuple("Verbose", [("isVerbose", 'bool')]), IsOption):  #103 (line in Coconut source)
    """
    data Verbose = Verbose | NotVerbose
    """  #106 (line in Coconut source)
    __slots__ = ()  #103 (line in Coconut source)
    _coconut_is_data = True  #103 (line in Coconut source)
    __match_args__ = ('isVerbose',)  #103 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #103 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #103 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #103 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #103 (line in Coconut source)
    def __eq__(self, other):  #103 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #103 (line in Coconut source)
    def __hash__(self):  #103 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #103 (line in Coconut source)
    if not TYPE_CHECKING:  #103 (line in Coconut source)
        isVerbose: bool  #103 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #103 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #103 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #103 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #103 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #103 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (isVerbose,) = _coconut.data_field_getters(1)  #103 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #103 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #103 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #103 (line in Coconut source)
        __iter_getitem__ = None  #103 (line in Coconut source)
    __optionName__ = "falsify-verbose"  #107 (line in Coconut source)
    __optionHelp__ = "Show the generated test cases"  #108 (line in Coconut source)

    @staticmethod  #110 (line in Coconut source)
    def __defaultValue__() -> Verbose:  #111 (line in Coconut source)
        return Verbose(False)  #111 (line in Coconut source)


    @staticmethod  #113 (line in Coconut source)
    @_coconut_tco  #114 (line in Coconut source)
    def __parseValue__(text: str) -> Maybe[Verbose]:  #114 (line in Coconut source)
        return _coconut_tail_call_of((fmap))(  #114 (line in Coconut source)
            Verbose,  #115 (line in Coconut source)
            safeReadBool(text))  #114 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('isVerbose',))  #114 (line in Coconut source)

class TestOptions(_coconut.NamedTuple("TestOptions", [("expectFailure", 'bool'), ("overrideVerbose", 'Maybe[bool]'), ("overrideMaxShrinks", 'Maybe[int]'), ("overrideNumTests", 'Maybe[int]'), ("overrideMaxRatio", 'Maybe[int]')])):  #119 (line in Coconut source)
    """
    data TestOptions
    -- what a test has instead of what the command line says, and whether it's
    --  supposed to fail
    """  #130 (line in Coconut source)
    __slots__ = ()  #119 (line in Coconut source)
    _coconut_is_data = True  #119 (line in Coconut source)
    __match_args__ = ('expectFailure', 'overrideVerbose', 'overrideMaxShrinks', 'overrideNumTests', 'overrideMaxRatio')  #119 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #119 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #119 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #119 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #119 (line in Coconut source)
    def __eq__(self, other):  #119 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #119 (line in Coconut source)
    def __hash__(self):  #119 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #119 (line in Coconut source)
    if not TYPE_CHECKING:  #119 (line in Coconut source)
        expectFailure: bool  #119 (line in Coconut source)
        overrideVerbose: Maybe[bool]  #119 (line in Coconut source)
        overrideMaxShrinks: Maybe[int]  #119 (line in Coconut source)
        overrideNumTests: Maybe[int]  #119 (line in Coconut source)
        overrideMaxRatio: Maybe[int]  #119 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #119 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #119 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #119 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #119 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #119 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (expectFailure, overrideVerbose, overrideMaxShrinks, overrideNumTests, overrideMaxRatio,) = _coconut.data_field_getters(5)  #119 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #119 (line in Coconut source)
    def __new__(cls,  #119 (line in Coconut source)
        expectFailure: bool=False,  #120 (line in Coconut source)
        overrideVerbose: Maybe[bool]=nothing,  #121 (line in Coconut source)
        overrideMaxShrinks: Maybe[int]=nothing,  #122 (line in Coconut source)
        overrideNumTests: Maybe[int]=nothing,  #123 (line in Coconut source)
        overrideMaxRatio: Maybe[int]=nothing):  #124 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (expectFailure, overrideVerbose, overrideMaxShrinks, overrideNumTests, overrideMaxRatio))  #119 (line in Coconut source)
    if not TYPE_CHECKING:  #119 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1], 2: __new__.__defaults__[2], 3: __new__.__defaults__[3], 4: __new__.__defaults__[4]}  #119 (line in Coconut source)
        _field_defaults = {"expectFailure": __new__.__defaults__[0], "overrideVerbose": __new__.__defaults__[1], "overrideMaxShrinks": __new__.__defaults__[2], "overrideNumTests": __new__.__defaults__[3], "overrideMaxRatio": __new__.__defaults__[4]}  #119 (line in Coconut source)

    @staticmethod  #131 (line in Coconut source)
    def __def__() -> TestOptions:  #132 (line in Coconut source)
        return TestOptions()  #132 (line in Coconut source)


    # Tests:



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('expectFailure', 'overrideVerbose', 'overrideMaxShrinks', 'overrideNumTests', 'overrideMaxRatio'))  #132 (line in Coconut source)

class _FalsifyTest(_coconut.NamedTuple("_FalsifyTest", [("options", 'TestOptions'), ("prop", 'Property[T.Any]')]), IsTest):  #138 (line in Coconut source)
    """A test that runs a property."""  #139 (line in Coconut source)

    __slots__ = ()  #138 (line in Coconut source)
    _coconut_is_data = True  #138 (line in Coconut source)
    __match_args__ = ('options', 'prop')  #138 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #138 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #138 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #138 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #138 (line in Coconut source)
    def __eq__(self, other):  #138 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #138 (line in Coconut source)
    def __hash__(self):  #138 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #138 (line in Coconut source)
    if not TYPE_CHECKING:  #138 (line in Coconut source)
        options: TestOptions  #138 (line in Coconut source)
        prop: Property[T.Any]  #138 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #138 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #138 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #138 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #138 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #138 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (options, prop,) = _coconut.data_field_getters(2)  #138 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #138 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #138 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #138 (line in Coconut source)
        __iter_getitem__ = None  #138 (line in Coconut source)

    @_coconut_tco  #141 (line in Coconut source)
    def __run__(self, options: OptionSet, _: _coconut.typing.Callable[[Progress], IO[None]]) -> IO[Result]:  #141 (line in Coconut source)
        _coconut_where_mine_0 = self.options  #161 (line in Coconut source)
        _coconut_where_verbose_0 = maybe(  #162 (line in Coconut source)
            lookupOption(Verbose, options).isVerbose, ident, _coconut_where_mine_0.overrideVerbose)  #163 (line in Coconut source)

        return _coconut_tail_call_of(falsify(  #142 (line in Coconut source)
            Options(  #143 (line in Coconut source)
                maybe(  #144 (line in Coconut source)
                    lookupOption(Tests, options).getTests, ident, _coconut_where_mine_0.overrideNumTests),  #145 (line in Coconut source)
                maybe(  #147 (line in Coconut source)
                    lookupOption(MaxShrinks, options).getMaxShrinks,  #148 (line in Coconut source)
                    Just,  #149 (line in Coconut source)
                    _coconut_where_mine_0.overrideMaxShrinks),  #150 (line in Coconut source)
                lookupOption(Replay, options).getReplay,  #152 (line in Coconut source)
                maybe(  #153 (line in Coconut source)
                    lookupOption(MaxRatio, options).getMaxRatio,  #154 (line in Coconut source)
                    ident,  #155 (line in Coconut source)
                    _coconut_where_mine_0.overrideMaxRatio)),  #156 (line in Coconut source)
            self.prop  #159 (line in Coconut source)
            ).__fmap__)(_coconut_base_compose(_coconut_partial(renderTestOutcome, _coconut_where_verbose_0, _coconut_where_mine_0.expectFailure), (_result, 0, False)))  #160 (line in Coconut source)


    __testOptions__ = [  #166 (line in Coconut source)
        Option(Verbose),  #167 (line in Coconut source)
        Option(Tests),  #168 (line in Coconut source)
        Option(MaxShrinks),  #169 (line in Coconut source)
        Option(Replay),  #170 (line in Coconut source)
        Option(MaxRatio)]  #171 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('options', 'prop'))  #166 (line in Coconut source)

@_coconut_tco  #175 (line in Coconut source)
def _result(rendered: T.Any) -> Result:  #175 (line in Coconut source)
    return _coconut_tail_call_of((testPassed if rendered.testPassed else testFailed))(rendered.testOutput)  #176 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_result)  #175 (line in Coconut source)


@_coconut_tco  #179 (line in Coconut source)
def testProperty(name: TestName, prop: Property[T.Any]) -> TestTree:  #179 (line in Coconut source)
    """
    testProperty :: TestName -> Property () -> TestTree
    """  #182 (line in Coconut source)
    return _coconut_tail_call_of(testPropertyWith)(TestOptions(), name, prop)  #183 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(testProperty)  #179 (line in Coconut source)


@_coconut_tco  #186 (line in Coconut source)
def testPropertyWith(  #186 (line in Coconut source)
    options: TestOptions,  #187 (line in Coconut source)
    name: TestName,  #188 (line in Coconut source)
    prop: Property[T.Any]  #189 (line in Coconut source)
    ) -> TestTree:  #190 (line in Coconut source)
    """
    testPropertyWith :: TestOptions -> TestName -> Property () -> TestTree
    """  #193 (line in Coconut source)
    return _coconut_tail_call_of(singleTest)(name, _FalsifyTest(options, prop))  #194 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(testPropertyWith)  #186 (line in Coconut source)


__all__ = [  #197 (line in Coconut source)
    "testProperty",  #198 (line in Coconut source)
    "testPropertyWith",  #199 (line in Coconut source)
    "TestOptions",  #200 (line in Coconut source)
    "Tests",  #201 (line in Coconut source)
    "MaxShrinks",  #202 (line in Coconut source)
    "Replay",  #203 (line in Coconut source)
    "MaxRatio",  #204 (line in Coconut source)
    "Verbose"]  #205 (line in Coconut source)
