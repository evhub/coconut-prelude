#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x1f10645f

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../../prelude-source/Test/Tasty/QuickCheck.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Test.Tasty.QuickCheck: QuickCheck's properties as tests for tasty (the
tasty-quickcheck package).

    def reversing(xs: T.List[int]) -> bool = xs[::-1][::-1] == xs

    main = defaultMain(testProperty("reversing", reversing))

The rest of Test.QuickCheck is exported from here too.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev75', '39', True)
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
    from __coconut__ import TYPE_CHECKING, Expected, reduce, takewhile, dropwhile, tee, count, makedata, derive_data_methods, consume, process_map, thread_map, addpattern, recursive_generator, starmap, reiterable, scan, groupsof, memoize, zip_longest, override, flatten, ident, call, safe_call, flip, const, lift, lift_apart, all_equal, collectby, mapreduce, multi_enumerate, cartesian_product, multiset, frozendict, sentinel, cycle, iterate, unfold, windowsof, and_then, and_then_await, async_map, py_bytes, py_chr, py_dict, py_hex, py_input, py_int, py_map, py_object, py_oct, py_open, py_print, py_range, py_str, py_super, py_zip, py_filter, py_reversed, py_enumerate, py_repr, py_breakpoint, py_min, py_max, py_sum, py_pow, py_round, MatchError, CoconutWarning, MYPY, enumerate, filter, map, max, min, reversed, zip, concurrent_map, datamaker, of, parallel_map, prepattern, recursive_iterator  # pyright: ignore[reportAssignmentType]
else:
    from __coconut__ import *
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _coconut_except_star, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_SupportsLt, _coconut_SupportsLe, _coconut_SupportsGt, _coconut_SupportsGe, _coconut_StdlibProtocol, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_iterable_types, _coconut_match_take, _coconut_match_rest, _coconut_match_iterators, _coconut_pattern_iterators, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_matched_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_fields_eq, _coconut_fields_hash, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias, _coconut_star_import, _coconut_header_vars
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

import prelude.Test.QuickCheck as _QC  #14 (line in Coconut source)
from prelude.Test.QuickCheck import Args  #15 (line in Coconut source)
from prelude.base.classes import liftA2  #16 (line in Coconut source)
from prelude.base.classes import fmap  #16 (line in Coconut source)
from prelude.base.deriving import deriving  #17 (line in Coconut source)
from prelude.base.deriving import Ord  #17 (line in Coconut source)
from prelude.base.io import IO  #18 (line in Coconut source)
from prelude.base.types import Maybe  #19 (line in Coconut source)
from prelude.base.types import Just  #19 (line in Coconut source)
from prelude.base.types import nothing  #19 (line in Coconut source)
from prelude.Options.Applicative import Parser  #20 (line in Coconut source)
from prelude.Options.Applicative import metavar  #20 (line in Coconut source)
_coconut_star_import_0 = _coconut_star_import(_coconut.globals(), "prelude.Test.QuickCheck")  # type: ignore  # NOQA (re-exported)  #21 (line in Coconut source)
from prelude.Test.QuickCheck import *  # type: ignore  # NOQA (re-exported)  #21 (line in Coconut source)
_coconut_star_import_0.finish()  # type: ignore  # NOQA (re-exported)  #21 (line in Coconut source)
from prelude.Test.Tasty.Core import testGroup  #22 (line in Coconut source)
from prelude.Test.Tasty.Options import IsOption  #23 (line in Coconut source)
from prelude.Test.Tasty.Options import Option  #23 (line in Coconut source)
from prelude.Test.Tasty.Options import OptionSet  #23 (line in Coconut source)
from prelude.Test.Tasty.Options import idm  #23 (line in Coconut source)
from prelude.Test.Tasty.Options import lookupOption  #23 (line in Coconut source)
from prelude.Test.Tasty.Options import mkFlagCLParser  #23 (line in Coconut source)
from prelude.Test.Tasty.Options import mkOptionCLParser  #23 (line in Coconut source)
from prelude.Test.Tasty.Options import safeRead  #23 (line in Coconut source)
from prelude.Test.Tasty.Options import safeReadBool  #23 (line in Coconut source)
from prelude.Test.Tasty.Providers import IsTest  #34 (line in Coconut source)
from prelude.Test.Tasty.Providers import Progress  #34 (line in Coconut source)
from prelude.Test.Tasty.Providers import Result as TestResult  #34 (line in Coconut source)
from prelude.Test.Tasty.Providers import TestName  #34 (line in Coconut source)
from prelude.Test.Tasty.Providers import TestTree  #34 (line in Coconut source)
from prelude.Test.Tasty.Providers import singleTest  #34 (line in Coconut source)
from prelude.Test.Tasty.Providers import testFailed  #34 (line in Coconut source)
from prelude.Test.Tasty.Providers import testPassed  #34 (line in Coconut source)


@_coconut_tco  #46 (line in Coconut source)
def _number(tp: T.Any, text: str) -> Maybe[T.Any]:  #46 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(tp, safeRead(int, text.replace("_", "")))  #47 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_number)  #46 (line in Coconut source)


@deriving(Ord)  #51 (line in Coconut source)
class QuickCheckTests(_coconut.NamedTuple("QuickCheckTests", [("getTests", 'int')]), IsOption):  #52 (line in Coconut source)
    """
    newtype QuickCheckTests = QuickCheckTests Int
    """  #55 (line in Coconut source)
    __slots__ = ()  #52 (line in Coconut source)
    _coconut_is_data = True  #52 (line in Coconut source)
    __match_args__ = ('getTests',)  #52 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #52 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #52 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #52 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #52 (line in Coconut source)
    def __eq__(self, other):  #52 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #52 (line in Coconut source)
    def __hash__(self):  #52 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #52 (line in Coconut source)
    if not TYPE_CHECKING:  #52 (line in Coconut source)
        getTests: int  #52 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #52 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #52 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #52 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #52 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #52 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (getTests,) = _coconut.data_field_getters(1)  #52 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #52 (line in Coconut source)
    __optionName__ = "quickcheck-tests"  #56 (line in Coconut source)
    __optionHelp__ = "Number of test cases for QuickCheck to generate. Underscores accepted: e.g. 10_000_000"  #57 (line in Coconut source)

    @staticmethod  #59 (line in Coconut source)
    @_coconut_tco  #60 (line in Coconut source)
    def __defaultValue__() -> QuickCheckTests:  #60 (line in Coconut source)
        return _coconut_tail_call_of(QuickCheckTests)(100)  #60 (line in Coconut source)


    @staticmethod  #62 (line in Coconut source)
    @_coconut_tco  #63 (line in Coconut source)
    def __parseValue__(text: str) -> Maybe[QuickCheckTests]:  #63 (line in Coconut source)
        return _coconut_tail_call_of(_number)(  #63 (line in Coconut source)
            QuickCheckTests, text)  #64 (line in Coconut source)


    @staticmethod  #67 (line in Coconut source)
    @_coconut_tco  #68 (line in Coconut source)
    def __showDefaultValue__(x: QuickCheckTests) -> Maybe[str]:  #68 (line in Coconut source)
        return _coconut_tail_call_of(Just)(str(x.getTests))  #68 (line in Coconut source)


    @classmethod  #70 (line in Coconut source)
    @_coconut_tco  #71 (line in Coconut source)
    def __optionCLParser__(cls) -> Parser:  #71 (line in Coconut source)
        return _coconut_tail_call_of(mkOptionCLParser)(cls, metavar("NUMBER"))  #71 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('getTests',))  #71 (line in Coconut source)

class _coconut_union_QuickCheckReplay(_coconut.union_base, IsOption):  #74 (line in Coconut source)
    """
    data QuickCheckReplay
      = QuickCheckReplayNone
      | QuickCheckReplayLegacy Int
      | QuickCheckReplay (QCGen, Int)
    -- which test cases to try: any, those from a seed, or first the one that
    --  a failure said to replay (whose constructor is ReplayCase here)
    """  #82 (line in Coconut source)
    __slots__ = ()  #74 (line in Coconut source)
    if TYPE_CHECKING:  #74 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[QuickCheckReplayNone], _coconut.typing.Type[QuickCheckReplayLegacy], _coconut.typing.Type[ReplayCase]], ...]]'  #74 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_QuickCheckReplay]]'  #74 (line in Coconut source)
    else:  #74 (line in Coconut source)
        _coconut_union_variants = ('QuickCheckReplayNone', 'QuickCheckReplayLegacy', 'ReplayCase')  #74 (line in Coconut source)
    __optionName__ = "quickcheck-replay"  #87 (line in Coconut source)
    __optionHelp__ = "Random seed to use for replaying a previous test run"  #88 (line in Coconut source)

    @staticmethod  #90 (line in Coconut source)
    def __defaultValue__() -> QuickCheckReplay:  #91 (line in Coconut source)
        return QuickCheckReplayNone()  #91 (line in Coconut source)


    @staticmethod  #93 (line in Coconut source)
    @_coconut_tco  #94 (line in Coconut source)
    def __parseValue__(text: str) -> Maybe[QuickCheckReplay]:  #94 (line in Coconut source)
        _coconut_case_match_to_0 = text.strip("() ").split(",")  #94 (line in Coconut source)
        _coconut_case_match_check_0 = False  # type: _coconut.bool  #95 (line in Coconut source)
        if TYPE_CHECKING:  #95 (line in Coconut source)
            _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #95 (line in Coconut source)
            _coconut_match_set_name_seed = _coconut_sentinel  #95 (line in Coconut source)
            seed = _coconut_sentinel  #95 (line in Coconut source)
        if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence))) and (_coconut.len(_coconut_case_match_to_0) == 1):  #95 (line in Coconut source)
            _coconut_match_set_name_seed = _coconut_case_match_to_0[0]  #95 (line in Coconut source)
            _coconut_case_match_check_0 = True  #95 (line in Coconut source)
        if _coconut_case_match_check_0:  #95 (line in Coconut source)
            seed = _coconut_match_set_name_seed  #95 (line in Coconut source)
        if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)):  #95 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case [seed]\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #95 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #95 (line in Coconut source)
            return _coconut_tail_call_of((fmap))(QuickCheckReplayLegacy, safeRead(int, seed))  #95 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #96 (line in Coconut source)
            if TYPE_CHECKING:  #96 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #96 (line in Coconut source)
                _coconut_match_set_name_seed = _coconut_sentinel  #96 (line in Coconut source)
                _coconut_match_set_name_size = _coconut_sentinel  #96 (line in Coconut source)
                seed = _coconut_sentinel  #96 (line in Coconut source)
                size = _coconut_sentinel  #96 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence))) and (_coconut.len(_coconut_case_match_to_0) == 2):  #96 (line in Coconut source)
                _coconut_match_set_name_seed = _coconut_case_match_to_0[0]  #96 (line in Coconut source)
                _coconut_match_set_name_size = _coconut_case_match_to_0[1]  #96 (line in Coconut source)
                _coconut_case_match_check_0 = True  #96 (line in Coconut source)
            if _coconut_case_match_check_0:  #96 (line in Coconut source)
                seed = _coconut_match_set_name_seed  #96 (line in Coconut source)
                size = _coconut_match_set_name_size  #96 (line in Coconut source)
            if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)):  #96 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case [seed, size]\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #96 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #96 (line in Coconut source)
                return _coconut_tail_call_of(liftA2)(  #96 (line in Coconut source)
                    ReplayCase, safeRead(int, seed), safeRead(int, size))  #97 (line in Coconut source)
        return nothing  #99 (line in Coconut source)


    @classmethod  #101 (line in Coconut source)
    @_coconut_tco  #102 (line in Coconut source)
    def __optionCLParser__(cls) -> Parser:  #102 (line in Coconut source)
        return _coconut_tail_call_of(mkOptionCLParser)(cls, metavar("SEED"))  #102 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #74 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_QuickCheckReplay = _coconut.class_named(_coconut_py_str('QuickCheckReplay'))(_coconut_union_QuickCheckReplay)  #74 (line in Coconut source)
class QuickCheckReplayNone(_coconut_union_QuickCheckReplay, _coconut.collections.namedtuple("QuickCheckReplayNone", ()), _coconut.union_variant, IsOption):  #83 (line in Coconut source)
    __slots__ = ()  #83 (line in Coconut source)
    _coconut_is_data = True  #83 (line in Coconut source)
    __match_args__ = ()  #83 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #83 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #83 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #83 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #83 (line in Coconut source)
    def __eq__(self, other):  #83 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #83 (line in Coconut source)
    def __hash__(self):  #83 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #83 (line in Coconut source)
    if not TYPE_CHECKING:  #83 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #83 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #83 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #83 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #83 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #83 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #83 (line in Coconut source)

class QuickCheckReplayLegacy(_coconut_union_QuickCheckReplay, _coconut.NamedTuple("QuickCheckReplayLegacy", [("seed", 'int')]), _coconut.union_variant, IsOption):  #84 (line in Coconut source)
    __slots__ = ()  #84 (line in Coconut source)
    _coconut_is_data = True  #84 (line in Coconut source)
    __match_args__ = ('seed',)  #84 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #84 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #84 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #84 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #84 (line in Coconut source)
    def __eq__(self, other):  #84 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #84 (line in Coconut source)
    def __hash__(self):  #84 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #84 (line in Coconut source)
    if not TYPE_CHECKING:  #84 (line in Coconut source)
        seed: int  #84 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #84 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #84 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #84 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #84 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #84 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (seed,) = _coconut.data_field_getters(1)  #84 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #84 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('seed',))  #84 (line in Coconut source)
class ReplayCase(_coconut_union_QuickCheckReplay, _coconut.NamedTuple("ReplayCase", [("seed", 'int'), ("size", 'int')]), _coconut.union_variant, IsOption):  #85 (line in Coconut source)
    __slots__ = ()  #85 (line in Coconut source)
    _coconut_is_data = True  #85 (line in Coconut source)
    __match_args__ = ('seed', 'size')  #85 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #85 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #85 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #85 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #85 (line in Coconut source)
    def __eq__(self, other):  #85 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #85 (line in Coconut source)
    def __hash__(self):  #85 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #85 (line in Coconut source)
    if not TYPE_CHECKING:  #85 (line in Coconut source)
        seed: int  #85 (line in Coconut source)
        size: int  #85 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #85 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #85 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #85 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #85 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #85 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (seed, size,) = _coconut.data_field_getters(2)  #85 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #85 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('seed', 'size'))  #85 (line in Coconut source)
if TYPE_CHECKING:  #74 (line in Coconut source)
    QuickCheckReplay = QuickCheckReplayNone | QuickCheckReplayLegacy | ReplayCase  #74 (line in Coconut source)
else:  #74 (line in Coconut source)
    _coconut_union_QuickCheckReplay.__union_variants__ = (QuickCheckReplayNone, QuickCheckReplayLegacy, ReplayCase)  #74 (line in Coconut source)
    _coconut_union_QuickCheckReplay.__union__ = _coconut_union_QuickCheckReplay  #74 (line in Coconut source)
    QuickCheckReplay = _coconut_union_QuickCheckReplay  #74 (line in Coconut source)

class QuickCheckShowReplay(_coconut.NamedTuple("QuickCheckShowReplay", [("isShowing", 'bool')]), IsOption):  #105 (line in Coconut source)
    """
    newtype QuickCheckShowReplay = QuickCheckShowReplay Bool
    """  #108 (line in Coconut source)
    __slots__ = ()  #105 (line in Coconut source)
    _coconut_is_data = True  #105 (line in Coconut source)
    __match_args__ = ('isShowing',)  #105 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #105 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #105 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #105 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #105 (line in Coconut source)
    def __eq__(self, other):  #105 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #105 (line in Coconut source)
    def __hash__(self):  #105 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #105 (line in Coconut source)
    if not TYPE_CHECKING:  #105 (line in Coconut source)
        isShowing: bool  #105 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #105 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #105 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #105 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #105 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #105 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (isShowing,) = _coconut.data_field_getters(1)  #105 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #105 (line in Coconut source)
    __optionName__ = "quickcheck-show-replay"  #109 (line in Coconut source)
    __optionHelp__ = "Show a replay token for replaying tests"  #110 (line in Coconut source)

    @staticmethod  #112 (line in Coconut source)
    def __defaultValue__() -> QuickCheckShowReplay:  #113 (line in Coconut source)
        return QuickCheckShowReplay(True)  #113 (line in Coconut source)


    @staticmethod  #115 (line in Coconut source)
    @_coconut_tco  #116 (line in Coconut source)
    def __parseValue__(text: str) -> Maybe[QuickCheckShowReplay]:  #116 (line in Coconut source)
        return _coconut_tail_call_of((fmap))(QuickCheckShowReplay, safeReadBool(text))  #117 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('isShowing',))  #116 (line in Coconut source)

@deriving(Ord)  #121 (line in Coconut source)
class QuickCheckMaxSize(_coconut.NamedTuple("QuickCheckMaxSize", [("getMaxSize", 'int')]), IsOption):  #122 (line in Coconut source)
    """
    newtype QuickCheckMaxSize = QuickCheckMaxSize Int
    """  #125 (line in Coconut source)
    __slots__ = ()  #122 (line in Coconut source)
    _coconut_is_data = True  #122 (line in Coconut source)
    __match_args__ = ('getMaxSize',)  #122 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #122 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #122 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #122 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #122 (line in Coconut source)
    def __eq__(self, other):  #122 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #122 (line in Coconut source)
    def __hash__(self):  #122 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #122 (line in Coconut source)
    if not TYPE_CHECKING:  #122 (line in Coconut source)
        getMaxSize: int  #122 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #122 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #122 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #122 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #122 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #122 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (getMaxSize,) = _coconut.data_field_getters(1)  #122 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #122 (line in Coconut source)
    __optionName__ = "quickcheck-max-size"  #126 (line in Coconut source)
    __optionHelp__ = "Size of the biggest test cases quickcheck generates"  #127 (line in Coconut source)

    @staticmethod  #129 (line in Coconut source)
    @_coconut_tco  #130 (line in Coconut source)
    def __defaultValue__() -> QuickCheckMaxSize:  #130 (line in Coconut source)
        return _coconut_tail_call_of(QuickCheckMaxSize)(_QC.stdArgs.maxSize)  #130 (line in Coconut source)


    @staticmethod  #132 (line in Coconut source)
    @_coconut_tco  #133 (line in Coconut source)
    def __parseValue__(text: str) -> Maybe[QuickCheckMaxSize]:  #133 (line in Coconut source)
        return _coconut_tail_call_of(_number)(  #133 (line in Coconut source)
            QuickCheckMaxSize, text)  #134 (line in Coconut source)


    @staticmethod  #137 (line in Coconut source)
    @_coconut_tco  #138 (line in Coconut source)
    def __showDefaultValue__(x: QuickCheckMaxSize) -> Maybe[str]:  #138 (line in Coconut source)
        return _coconut_tail_call_of(Just)(  #138 (line in Coconut source)
            str(x.getMaxSize))  #139 (line in Coconut source)


    @classmethod  #142 (line in Coconut source)
    @_coconut_tco  #143 (line in Coconut source)
    def __optionCLParser__(cls) -> Parser:  #143 (line in Coconut source)
        return _coconut_tail_call_of(mkOptionCLParser)(cls, metavar("NUMBER"))  #143 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('getMaxSize',))  #143 (line in Coconut source)

@deriving(Ord)  #146 (line in Coconut source)
class QuickCheckMaxRatio(_coconut.NamedTuple("QuickCheckMaxRatio", [("getMaxRatio", 'int')]), IsOption):  #147 (line in Coconut source)
    """
    newtype QuickCheckMaxRatio = QuickCheckMaxRatio Int
    """  #150 (line in Coconut source)
    __slots__ = ()  #147 (line in Coconut source)
    _coconut_is_data = True  #147 (line in Coconut source)
    __match_args__ = ('getMaxRatio',)  #147 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #147 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #147 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #147 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #147 (line in Coconut source)
    def __eq__(self, other):  #147 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #147 (line in Coconut source)
    def __hash__(self):  #147 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #147 (line in Coconut source)
    if not TYPE_CHECKING:  #147 (line in Coconut source)
        getMaxRatio: int  #147 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #147 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #147 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #147 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #147 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #147 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (getMaxRatio,) = _coconut.data_field_getters(1)  #147 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #147 (line in Coconut source)
    __optionName__ = "quickcheck-max-ratio"  #151 (line in Coconut source)
    __optionHelp__ = (  #152 (line in Coconut source)
        "Maximum number of discarded tests per successful test before giving up")  #153 (line in Coconut source)

    @staticmethod  #156 (line in Coconut source)
    @_coconut_tco  #157 (line in Coconut source)
    def __defaultValue__() -> QuickCheckMaxRatio:  #157 (line in Coconut source)
        return _coconut_tail_call_of(QuickCheckMaxRatio)(  #157 (line in Coconut source)
            _QC.stdArgs.maxDiscardRatio)  #158 (line in Coconut source)


    @staticmethod  #161 (line in Coconut source)
    @_coconut_tco  #162 (line in Coconut source)
    def __parseValue__(text: str) -> Maybe[QuickCheckMaxRatio]:  #162 (line in Coconut source)
        return _coconut_tail_call_of(_number)(  #162 (line in Coconut source)
            QuickCheckMaxRatio, text)  #163 (line in Coconut source)


    @staticmethod  #166 (line in Coconut source)
    @_coconut_tco  #167 (line in Coconut source)
    def __showDefaultValue__(x: QuickCheckMaxRatio) -> Maybe[str]:  #167 (line in Coconut source)
        return _coconut_tail_call_of(Just)(  #167 (line in Coconut source)
            str(x.getMaxRatio))  #168 (line in Coconut source)


    @classmethod  #171 (line in Coconut source)
    @_coconut_tco  #172 (line in Coconut source)
    def __optionCLParser__(cls) -> Parser:  #172 (line in Coconut source)
        return _coconut_tail_call_of(mkOptionCLParser)(cls, metavar("NUMBER"))  #172 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('getMaxRatio',))  #172 (line in Coconut source)

class QuickCheckVerbose(_coconut.NamedTuple("QuickCheckVerbose", [("isVerbose", 'bool')]), IsOption):  #175 (line in Coconut source)
    """
    newtype QuickCheckVerbose = QuickCheckVerbose Bool
    """  #178 (line in Coconut source)
    __slots__ = ()  #175 (line in Coconut source)
    _coconut_is_data = True  #175 (line in Coconut source)
    __match_args__ = ('isVerbose',)  #175 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #175 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #175 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #175 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #175 (line in Coconut source)
    def __eq__(self, other):  #175 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #175 (line in Coconut source)
    def __hash__(self):  #175 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #175 (line in Coconut source)
    if not TYPE_CHECKING:  #175 (line in Coconut source)
        isVerbose: bool  #175 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #175 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #175 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #175 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #175 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #175 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (isVerbose,) = _coconut.data_field_getters(1)  #175 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #175 (line in Coconut source)
    __optionName__ = "quickcheck-verbose"  #179 (line in Coconut source)
    __optionHelp__ = "Show the generated test cases"  #180 (line in Coconut source)

    @staticmethod  #182 (line in Coconut source)
    def __defaultValue__() -> QuickCheckVerbose:  #183 (line in Coconut source)
        return QuickCheckVerbose(False)  #183 (line in Coconut source)


    @staticmethod  #185 (line in Coconut source)
    @_coconut_tco  #186 (line in Coconut source)
    def __parseValue__(text: str) -> Maybe[QuickCheckVerbose]:  #186 (line in Coconut source)
        return _coconut_tail_call_of((fmap))(QuickCheckVerbose, safeReadBool(text))  #187 (line in Coconut source)


    @classmethod  #190 (line in Coconut source)
    @_coconut_tco  #191 (line in Coconut source)
    def __optionCLParser__(cls) -> Parser:  #191 (line in Coconut source)
        return _coconut_tail_call_of(mkFlagCLParser)(idm, QuickCheckVerbose(True))  #191 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('isVerbose',))  #191 (line in Coconut source)

@deriving(Ord)  #194 (line in Coconut source)
class QuickCheckMaxShrinks(_coconut.NamedTuple("QuickCheckMaxShrinks", [("getMaxShrinks", 'int')]), IsOption):  #195 (line in Coconut source)
    """
    newtype QuickCheckMaxShrinks = QuickCheckMaxShrinks Int
    """  #198 (line in Coconut source)
    __slots__ = ()  #195 (line in Coconut source)
    _coconut_is_data = True  #195 (line in Coconut source)
    __match_args__ = ('getMaxShrinks',)  #195 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #195 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #195 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #195 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #195 (line in Coconut source)
    def __eq__(self, other):  #195 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #195 (line in Coconut source)
    def __hash__(self):  #195 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #195 (line in Coconut source)
    if not TYPE_CHECKING:  #195 (line in Coconut source)
        getMaxShrinks: int  #195 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #195 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #195 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #195 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #195 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #195 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (getMaxShrinks,) = _coconut.data_field_getters(1)  #195 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #195 (line in Coconut source)
    __optionName__ = "quickcheck-shrinks"  #199 (line in Coconut source)
    __optionHelp__ = "Number of shrinks allowed before QuickCheck will fail a test"  #200 (line in Coconut source)

    @staticmethod  #202 (line in Coconut source)
    @_coconut_tco  #203 (line in Coconut source)
    def __defaultValue__() -> QuickCheckMaxShrinks:  #203 (line in Coconut source)
        return _coconut_tail_call_of(QuickCheckMaxShrinks)(  #203 (line in Coconut source)
            _QC.stdArgs.maxShrinks)  #204 (line in Coconut source)


    @staticmethod  #207 (line in Coconut source)
    @_coconut_tco  #208 (line in Coconut source)
    def __parseValue__(text: str) -> Maybe[QuickCheckMaxShrinks]:  #208 (line in Coconut source)
        return _coconut_tail_call_of(_number)(  #208 (line in Coconut source)
            QuickCheckMaxShrinks, text)  #209 (line in Coconut source)


    @staticmethod  #212 (line in Coconut source)
    @_coconut_tco  #213 (line in Coconut source)
    def __showDefaultValue__(x: QuickCheckMaxShrinks) -> Maybe[str]:  #213 (line in Coconut source)
        return _coconut_tail_call_of(Just)(  #213 (line in Coconut source)
            str(x.getMaxShrinks))  #214 (line in Coconut source)


    @classmethod  #217 (line in Coconut source)
    @_coconut_tco  #218 (line in Coconut source)
    def __optionCLParser__(cls) -> Parser:  #218 (line in Coconut source)
        return _coconut_tail_call_of(mkOptionCLParser)(cls, metavar("NUMBER"))  #218 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('getMaxShrinks',))  #218 (line in Coconut source)

@_coconut_tco  #221 (line in Coconut source)
def optionSetToArgs(options: OptionSet) -> Args:  #221 (line in Coconut source)
    """
    optionSetToArgs :: OptionSet -> IO (Int, QC.Args)
    """  #224 (line in Coconut source)
    return _coconut_tail_call_of(_with_replay)(lookupOption(QuickCheckReplay, options), _QC.stdArgs._replace(  #225 (line in Coconut source)
        chatty=False,  #226 (line in Coconut source)
        maxSuccess=lookupOption(QuickCheckTests, options).getTests,  #227 (line in Coconut source)
        maxSize=lookupOption(QuickCheckMaxSize, options).getMaxSize,  #228 (line in Coconut source)
        maxDiscardRatio=lookupOption(QuickCheckMaxRatio, options).getMaxRatio,  #229 (line in Coconut source)
        maxShrinks=lookupOption(QuickCheckMaxShrinks, options).getMaxShrinks))  #230 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(optionSetToArgs)  #221 (line in Coconut source)


if TYPE_CHECKING:  #234 (line in Coconut source)
    @_coconut_tco  #234 (line in Coconut source)
    def _with_replay(replay: QuickCheckReplay, args: Args) -> Args:  #234 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #234 (line in Coconut source)
            if _coconut.isinstance(replay, QuickCheckReplayNone) or _coconut.isinstance(replay, QuickCheckReplayLegacy) or _coconut.isinstance(replay, ReplayCase):  #234 (line in Coconut source)
                pass  #234 (line in Coconut source)
            else:  #234 (line in Coconut source)
                _coconut.match_must_be_total(replay)  #234 (line in Coconut source)
        if _coconut.isinstance(replay, QuickCheckReplayNone):  #236 (line in Coconut source)
            return args  #236 (line in Coconut source)
        if _coconut.isinstance(replay, QuickCheckReplayLegacy):  #237 (line in Coconut source)
            _coconut_case_seed_0 = replay.seed  #237 (line in Coconut source)
            return args._replace(seed=_coconut_case_seed_0)  #237 (line in Coconut source)
        if _coconut.isinstance(replay, ReplayCase):  #238 (line in Coconut source)
            _coconut_case_seed_1 = replay.seed  #238 (line in Coconut source)
            size = replay.size  #238 (line in Coconut source)
            return args._replace(replay=(_coconut_case_seed_1, size))  #238 (line in Coconut source)


        raise _coconut.NotImplementedError  #234 (line in Coconut source)
else:  #234 (line in Coconut source)
    @_coconut_tco  #234 (line in Coconut source)
    @_coconut_match_params('1 replay, args', {"replay": 'QuickCheckReplay', "args": 'Args', "return": 'Args'})  #234 (line in Coconut source)
    def _with_replay(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #234 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #234 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #234 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #234 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #234 (line in Coconut source)
        if not _coconut_match_check_0:  #236 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #236 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("args" in _coconut_match_kwargs)):  #236 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #236 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("args")  #236 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, QuickCheckReplayNone):  #236 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_data_fields(_coconut_match_temp_0, QuickCheckReplayNone, 'QuickCheckReplayNone', 0)  #236 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_match_temp_1  #236 (line in Coconut source)
                    if _coconut_match_temp_2 is not None:  #236 (line in Coconut source)
                        if not _coconut_match_kwargs:  #236 (line in Coconut source)
                            _coconut_match_check_0 = True  #236 (line in Coconut source)
            if _coconut_match_check_0:  #236 (line in Coconut source)
                args = _coconut_match_set_name_args  #236 (line in Coconut source)

                return args  #236 (line in Coconut source)

        if not _coconut_match_check_0:  #237 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #237 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("args" in _coconut_match_kwargs)):  #237 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[0]  #237 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("args")  #237 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_3, QuickCheckReplayLegacy):  #237 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_data_fields(_coconut_match_temp_3, QuickCheckReplayLegacy, 'QuickCheckReplayLegacy', 1)  #237 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_match_temp_4  #237 (line in Coconut source)
                    if _coconut_match_temp_5 is not None:  #237 (line in Coconut source)
                        _coconut_match_set_name_seed = _coconut_match_temp_5[0]  #237 (line in Coconut source)
                        if not _coconut_match_kwargs:  #237 (line in Coconut source)
                            _coconut_match_check_0 = True  #237 (line in Coconut source)
            if _coconut_match_check_0:  #237 (line in Coconut source)
                seed = _coconut_match_set_name_seed  #237 (line in Coconut source)
                args = _coconut_match_set_name_args  #237 (line in Coconut source)

                return _coconut_tail_call_of(args._replace)(seed=seed)  #237 (line in Coconut source)

        if not _coconut_match_check_0:  #238 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #238 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("args" in _coconut_match_kwargs)):  #238 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[0]  #238 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("args")  #238 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_6, ReplayCase):  #238 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_data_fields(_coconut_match_temp_6, ReplayCase, 'ReplayCase', 2)  #238 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_match_temp_7  #238 (line in Coconut source)
                    if _coconut_match_temp_8 is not None:  #238 (line in Coconut source)
                        _coconut_match_set_name_seed = _coconut_match_temp_8[0]  #238 (line in Coconut source)
                        _coconut_match_set_name_size = _coconut_match_temp_8[1]  #238 (line in Coconut source)
                        if not _coconut_match_kwargs:  #238 (line in Coconut source)
                            _coconut_match_check_0 = True  #238 (line in Coconut source)
            if _coconut_match_check_0:  #238 (line in Coconut source)
                seed = _coconut_match_set_name_seed  #238 (line in Coconut source)
                size = _coconut_match_set_name_size  #238 (line in Coconut source)
                args = _coconut_match_set_name_args  #238 (line in Coconut source)

                return _coconut_tail_call_of(args._replace)(replay=(seed, size))  #238 (line in Coconut source)



        if _coconut_match_check_0 is False:  #234 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _with_replay', _coconut_match_args, _coconut_match_kwargs)  #234 (line in Coconut source)




if TYPE_CHECKING:  #241 (line in Coconut source)
    @_coconut_tco  #241 (line in Coconut source)
    def _outcome(show_replay: bool, result: Result) -> TestResult:  #241 (line in Coconut source)
        """A test's result, from QuickCheck's."""  #241 (line in Coconut source)

        if _QC.isSuccess(result):  #244 (line in Coconut source)
            return testPassed(result.output)  #244 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(_QC.Failure, _coconut.typing.cast(_QC.Failure, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #245 (line in Coconut source)
        if _coconut.isinstance(show_replay, _coconut.bool) and show_replay is True and _coconut.is_instance(result, _coconut_case_instance_0):  #245 (line in Coconut source)
            _coconut_case_result_0 = _coconut_sentinel  #245 (line in Coconut source)
            return testFailed(  #245 (line in Coconut source)
                f'{_coconut_case_result_0.output}\nUse --quickcheck-replay="({_coconut_case_result_0.usedSeed},{_coconut_case_result_0.usedSize})" to reproduce.')  #246 (line in Coconut source)
        _coconut_case_result_1 = _coconut_sentinel  #248 (line in Coconut source)
        return testFailed(_coconut_case_result_1.output)  #248 (line in Coconut source)


else:  #241 (line in Coconut source)
    @_coconut_tco  #241 (line in Coconut source)
    @_coconut_match_params('1 show_replay, result', {"show_replay": 'bool', "result": 'Result', "return": 'TestResult'})  #241 (line in Coconut source)
    def _outcome(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #241 (line in Coconut source)
        """A test's result, from QuickCheck's."""  #241 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #241 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #241 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #241 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #241 (line in Coconut source)
        if not _coconut_match_check_1:  #244 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #244 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("result" in _coconut_match_kwargs)):  #244 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("result")  #244 (line in Coconut source)
                _coconut_match_set_name_result = _coconut_match_temp_9  #244 (line in Coconut source)
                if not _coconut_match_kwargs:  #244 (line in Coconut source)
                    _coconut_match_check_1 = True  #244 (line in Coconut source)
            if _coconut_match_check_1:  #244 (line in Coconut source)
                result = _coconut_match_set_name_result  #244 (line in Coconut source)
                if _QC.isSuccess(result):  #244 (line in Coconut source)

                    return _coconut_tail_call_of(testPassed)(result.output)  #244 (line in Coconut source)
                else:  #244 (line in Coconut source)
                    _coconut_match_check_1 = False  #244 (line in Coconut source)

        if not _coconut_match_check_1:  #245 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #245 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("result" in _coconut_match_kwargs)):  #245 (line in Coconut source)
                if _coconut_match_args[0] is True:  #245 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("result")  #245 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_10, _QC.Failure):  #245 (line in Coconut source)
                        _coconut_match_set_name_result = _coconut_match_temp_10  #245 (line in Coconut source)
                        if not _coconut_match_kwargs:  #245 (line in Coconut source)
                            _coconut_match_check_1 = True  #245 (line in Coconut source)
            if _coconut_match_check_1:  #245 (line in Coconut source)
                result = _coconut_match_set_name_result  #245 (line in Coconut source)

                return _coconut_tail_call_of(testFailed)(  #245 (line in Coconut source)
                    f'{result.output}\nUse --quickcheck-replay="({result.usedSeed},{result.usedSize})" to reproduce.')  #246 (line in Coconut source)

        if not _coconut_match_check_1:  #248 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #248 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("result" in _coconut_match_kwargs)):  #248 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("result")  #248 (line in Coconut source)
                _coconut_match_set_name_result = _coconut_match_temp_11  #248 (line in Coconut source)
                if not _coconut_match_kwargs:  #248 (line in Coconut source)
                    _coconut_match_check_1 = True  #248 (line in Coconut source)
            if _coconut_match_check_1:  #248 (line in Coconut source)
                result = _coconut_match_set_name_result  #248 (line in Coconut source)

                return _coconut_tail_call_of(testFailed)(result.output)  #248 (line in Coconut source)



        if _coconut_match_check_1 is False:  #241 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _outcome', _coconut_match_args, _coconut_match_kwargs)  #241 (line in Coconut source)




class QC(_coconut.NamedTuple("QC", [("prop", 'T.Any')]), IsTest):  #251 (line in Coconut source)
    """
    newtype QC = QC QC.Property
    """  #254 (line in Coconut source)
    __slots__ = ()  #251 (line in Coconut source)
    _coconut_is_data = True  #251 (line in Coconut source)
    __match_args__ = ('prop',)  #251 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #251 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #251 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #251 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #251 (line in Coconut source)
    def __eq__(self, other):  #251 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #251 (line in Coconut source)
    def __hash__(self):  #251 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #251 (line in Coconut source)
    if not TYPE_CHECKING:  #251 (line in Coconut source)
        prop: T.Any  #251 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #251 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #251 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #251 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #251 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #251 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (prop,) = _coconut.data_field_getters(1)  #251 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #251 (line in Coconut source)
    __testOptions__ = [  #255 (line in Coconut source)
        Option(QuickCheckTests),  #256 (line in Coconut source)
        Option(QuickCheckReplay),  #257 (line in Coconut source)
        Option(QuickCheckShowReplay),  #258 (line in Coconut source)
        Option(QuickCheckMaxSize),  #259 (line in Coconut source)
        Option(QuickCheckMaxRatio),  #260 (line in Coconut source)
        Option(QuickCheckVerbose),  #261 (line in Coconut source)
        Option(QuickCheckMaxShrinks)]  #262 (line in Coconut source)

    @_coconut_tco  #265 (line in Coconut source)
    def __run__(  #265 (line in Coconut source)
        self,  #266 (line in Coconut source)
        options: OptionSet,  #267 (line in Coconut source)
        report: _coconut.typing.Callable[[Progress], IO[T.Any]]  #268 (line in Coconut source)
        ) -> IO[TestResult]:  #269 (line in Coconut source)
        _coconut_where_prop_0 = (_QC.verbose(self.prop)  #274 (line in Coconut source)
            if lookupOption(QuickCheckVerbose, options).isVerbose  #275 (line in Coconut source)
            else self.prop)  #276 (line in Coconut source)


        return _coconut_tail_call_of((fmap))(  #270 (line in Coconut source)
            _coconut_partial(_outcome, lookupOption(QuickCheckShowReplay, options).isShowing),  #271 (line in Coconut source)
            _QC.quickCheckWithResult(optionSetToArgs(options), _coconut_where_prop_0))  #270 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('prop',))  #273 (line in Coconut source)

@_coconut_tco  #280 (line in Coconut source)
def testProperty(name: TestName, prop: T.Any) -> TestTree:  #280 (line in Coconut source)
    """
    testProperty :: Testable a => TestName -> a -> TestTree
    """  #283 (line in Coconut source)
    return _coconut_tail_call_of(singleTest)(name, QC(prop))  #284 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(testProperty)  #280 (line in Coconut source)


@_coconut_tco  #287 (line in Coconut source)
def testProperties(name: TestName, props: _coconut.typing.Iterable[(_coconut.typing.Tuple[str, T.Any])]) -> TestTree:  #287 (line in Coconut source)
    """
    testProperties :: TestName -> [(String, Property)] -> TestTree
    -- testProperties("Lists", allProperties(module)), for example
    """  #291 (line in Coconut source)
    return _coconut_tail_call_of(testGroup)(name, [testProperty(title, prop) for title, prop in props])  #292 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(testProperties)  #287 (line in Coconut source)


__all__ = [  #295 (line in Coconut source)
    "testProperty",  #296 (line in Coconut source)
    "testProperties",  #297 (line in Coconut source)
    "QuickCheckTests",  #298 (line in Coconut source)
    "QuickCheckReplay",  #299 (line in Coconut source)
    "QuickCheckReplayNone",  #300 (line in Coconut source)
    "QuickCheckReplayLegacy",  #301 (line in Coconut source)
    "ReplayCase",  #302 (line in Coconut source)
    "QuickCheckShowReplay",  #303 (line in Coconut source)
    "QuickCheckMaxSize",  #304 (line in Coconut source)
    "QuickCheckMaxRatio",  #305 (line in Coconut source)
    "QuickCheckVerbose",  #306 (line in Coconut source)
    "QuickCheckMaxShrinks",  #307 (line in Coconut source)
    "QC",  #308 (line in Coconut source)
    "optionSetToArgs"]  #309 (line in Coconut source)
__all__.extend(_QC.__all__)  # NOQA (re-exported; pyright reads this form)  #311 (line in Coconut source)
