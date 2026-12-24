#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x5fe0aac1

# Compiled with Coconut version 3.4.0-post_dev38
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
    _coconut_header_info = ('3.4.0-post_dev38', '39', True)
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



if TYPE_CHECKING:  #12 (line in Coconut source)
    import typing as T  #12 (line in Coconut source)
else:  #12 (line in Coconut source)
    try:  #12 (line in Coconut source)
        T = _coconut.typing  #12 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #12 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #12 (line in Coconut source)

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
from prelude.Test.QuickCheck import *  # type: ignore  # NOQA (re-exported)  #21 (line in Coconut source)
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
class QuickCheckTests(_coconut.typing.NamedTuple("QuickCheckTests", [("getTests", 'int')]), IsOption):  #52 (line in Coconut source)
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
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #52 (line in Coconut source)
    def __hash__(self):  #52 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #52 (line in Coconut source)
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
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case [seed] = safeRead(int, seed) |> fmap$(QuickCheckReplayLegacy)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #95 (line in Coconut source)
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
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case [seed, size] = liftA2(ReplayCase, safeRead(int, seed), safeRead(int, size))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #96 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #96 (line in Coconut source)
                return _coconut_tail_call_of(liftA2)(ReplayCase, safeRead(int, seed), safeRead(int, size))  #96 (line in Coconut source)
        return nothing  #97 (line in Coconut source)


    @classmethod  #99 (line in Coconut source)
    @_coconut_tco  #100 (line in Coconut source)
    def __optionCLParser__(cls) -> Parser:  #100 (line in Coconut source)
        return _coconut_tail_call_of(mkOptionCLParser)(cls, metavar("SEED"))  #100 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #74 (line in Coconut source)
_coconut.class_named(_coconut_py_str('QuickCheckReplay'))(_coconut_union_QuickCheckReplay)  #74 (line in Coconut source)
class QuickCheckReplayNone(_coconut_union_QuickCheckReplay, _coconut.collections.namedtuple("QuickCheckReplayNone", ()), _coconut.union_variant, IsOption):  #83 (line in Coconut source)
    __slots__ = ()  #83 (line in Coconut source)
    _coconut_is_data = True  #83 (line in Coconut source)
    __match_args__ = ()  #83 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #83 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #83 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #83 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #83 (line in Coconut source)
    def __eq__(self, other):  #83 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #83 (line in Coconut source)
    def __hash__(self):  #83 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #83 (line in Coconut source)
    if not TYPE_CHECKING:  #83 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #83 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #83 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #83 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #83 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #83 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #83 (line in Coconut source)

class QuickCheckReplayLegacy(_coconut_union_QuickCheckReplay, _coconut.typing.NamedTuple("QuickCheckReplayLegacy", [("seed", 'int')]), _coconut.union_variant, IsOption):  #84 (line in Coconut source)
    __slots__ = ()  #84 (line in Coconut source)
    _coconut_is_data = True  #84 (line in Coconut source)
    __match_args__ = ('seed',)  #84 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #84 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #84 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #84 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #84 (line in Coconut source)
    def __eq__(self, other):  #84 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #84 (line in Coconut source)
    def __hash__(self):  #84 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #84 (line in Coconut source)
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
class ReplayCase(_coconut_union_QuickCheckReplay, _coconut.typing.NamedTuple("ReplayCase", [("seed", 'int'), ("size", 'int')]), _coconut.union_variant, IsOption):  #85 (line in Coconut source)
    __slots__ = ()  #85 (line in Coconut source)
    _coconut_is_data = True  #85 (line in Coconut source)
    __match_args__ = ('seed', 'size')  #85 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #85 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #85 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #85 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #85 (line in Coconut source)
    def __eq__(self, other):  #85 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #85 (line in Coconut source)
    def __hash__(self):  #85 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #85 (line in Coconut source)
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

class QuickCheckShowReplay(_coconut.typing.NamedTuple("QuickCheckShowReplay", [("isShowing", 'bool')]), IsOption):  #103 (line in Coconut source)
    """
    newtype QuickCheckShowReplay = QuickCheckShowReplay Bool
    """  #106 (line in Coconut source)
    __slots__ = ()  #103 (line in Coconut source)
    _coconut_is_data = True  #103 (line in Coconut source)
    __match_args__ = ('isShowing',)  #103 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #103 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #103 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #103 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #103 (line in Coconut source)
    def __eq__(self, other):  #103 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #103 (line in Coconut source)
    def __hash__(self):  #103 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #103 (line in Coconut source)
    if not TYPE_CHECKING:  #103 (line in Coconut source)
        isShowing: bool  #103 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #103 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #103 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #103 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #103 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #103 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (isShowing,) = _coconut.data_field_getters(1)  #103 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #103 (line in Coconut source)
    __optionName__ = "quickcheck-show-replay"  #107 (line in Coconut source)
    __optionHelp__ = "Show a replay token for replaying tests"  #108 (line in Coconut source)

    @staticmethod  #110 (line in Coconut source)
    def __defaultValue__() -> QuickCheckShowReplay:  #111 (line in Coconut source)
        return QuickCheckShowReplay(True)  #111 (line in Coconut source)


    @staticmethod  #113 (line in Coconut source)
    @_coconut_tco  #114 (line in Coconut source)
    def __parseValue__(text: str) -> Maybe[QuickCheckShowReplay]:  #114 (line in Coconut source)
        return _coconut_tail_call_of((fmap))(QuickCheckShowReplay, safeReadBool(text))  #115 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('isShowing',))  #114 (line in Coconut source)

@deriving(Ord)  #119 (line in Coconut source)
class QuickCheckMaxSize(_coconut.typing.NamedTuple("QuickCheckMaxSize", [("getMaxSize", 'int')]), IsOption):  #120 (line in Coconut source)
    """
    newtype QuickCheckMaxSize = QuickCheckMaxSize Int
    """  #123 (line in Coconut source)
    __slots__ = ()  #120 (line in Coconut source)
    _coconut_is_data = True  #120 (line in Coconut source)
    __match_args__ = ('getMaxSize',)  #120 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #120 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #120 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #120 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #120 (line in Coconut source)
    def __eq__(self, other):  #120 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #120 (line in Coconut source)
    def __hash__(self):  #120 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #120 (line in Coconut source)
    if not TYPE_CHECKING:  #120 (line in Coconut source)
        getMaxSize: int  #120 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #120 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #120 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #120 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #120 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #120 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (getMaxSize,) = _coconut.data_field_getters(1)  #120 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #120 (line in Coconut source)
    __optionName__ = "quickcheck-max-size"  #124 (line in Coconut source)
    __optionHelp__ = "Size of the biggest test cases quickcheck generates"  #125 (line in Coconut source)

    @staticmethod  #127 (line in Coconut source)
    @_coconut_tco  #128 (line in Coconut source)
    def __defaultValue__() -> QuickCheckMaxSize:  #128 (line in Coconut source)
        return _coconut_tail_call_of(QuickCheckMaxSize)(_QC.stdArgs.maxSize)  #128 (line in Coconut source)


    @staticmethod  #130 (line in Coconut source)
    @_coconut_tco  #131 (line in Coconut source)
    def __parseValue__(text: str) -> Maybe[QuickCheckMaxSize]:  #131 (line in Coconut source)
        return _coconut_tail_call_of(_number)(  #131 (line in Coconut source)
            QuickCheckMaxSize, text)  #132 (line in Coconut source)


    @staticmethod  #135 (line in Coconut source)
    @_coconut_tco  #136 (line in Coconut source)
    def __showDefaultValue__(x: QuickCheckMaxSize) -> Maybe[str]:  #136 (line in Coconut source)
        return _coconut_tail_call_of(Just)(  #136 (line in Coconut source)
            str(x.getMaxSize))  #137 (line in Coconut source)


    @classmethod  #140 (line in Coconut source)
    @_coconut_tco  #141 (line in Coconut source)
    def __optionCLParser__(cls) -> Parser:  #141 (line in Coconut source)
        return _coconut_tail_call_of(mkOptionCLParser)(cls, metavar("NUMBER"))  #141 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('getMaxSize',))  #141 (line in Coconut source)

@deriving(Ord)  #144 (line in Coconut source)
class QuickCheckMaxRatio(_coconut.typing.NamedTuple("QuickCheckMaxRatio", [("getMaxRatio", 'int')]), IsOption):  #145 (line in Coconut source)
    """
    newtype QuickCheckMaxRatio = QuickCheckMaxRatio Int
    """  #148 (line in Coconut source)
    __slots__ = ()  #145 (line in Coconut source)
    _coconut_is_data = True  #145 (line in Coconut source)
    __match_args__ = ('getMaxRatio',)  #145 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #145 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #145 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #145 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #145 (line in Coconut source)
    def __eq__(self, other):  #145 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #145 (line in Coconut source)
    def __hash__(self):  #145 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #145 (line in Coconut source)
    if not TYPE_CHECKING:  #145 (line in Coconut source)
        getMaxRatio: int  #145 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #145 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #145 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #145 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #145 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #145 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (getMaxRatio,) = _coconut.data_field_getters(1)  #145 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #145 (line in Coconut source)
    __optionName__ = "quickcheck-max-ratio"  #149 (line in Coconut source)
    __optionHelp__ = (  #150 (line in Coconut source)
        "Maximum number of discarded tests per successful test before giving up")  #151 (line in Coconut source)

    @staticmethod  #154 (line in Coconut source)
    @_coconut_tco  #155 (line in Coconut source)
    def __defaultValue__() -> QuickCheckMaxRatio:  #155 (line in Coconut source)
        return _coconut_tail_call_of(QuickCheckMaxRatio)(  #155 (line in Coconut source)
            _QC.stdArgs.maxDiscardRatio)  #156 (line in Coconut source)


    @staticmethod  #159 (line in Coconut source)
    @_coconut_tco  #160 (line in Coconut source)
    def __parseValue__(text: str) -> Maybe[QuickCheckMaxRatio]:  #160 (line in Coconut source)
        return _coconut_tail_call_of(_number)(  #160 (line in Coconut source)
            QuickCheckMaxRatio, text)  #161 (line in Coconut source)


    @staticmethod  #164 (line in Coconut source)
    @_coconut_tco  #165 (line in Coconut source)
    def __showDefaultValue__(x: QuickCheckMaxRatio) -> Maybe[str]:  #165 (line in Coconut source)
        return _coconut_tail_call_of(Just)(  #165 (line in Coconut source)
            str(x.getMaxRatio))  #166 (line in Coconut source)


    @classmethod  #169 (line in Coconut source)
    @_coconut_tco  #170 (line in Coconut source)
    def __optionCLParser__(cls) -> Parser:  #170 (line in Coconut source)
        return _coconut_tail_call_of(mkOptionCLParser)(cls, metavar("NUMBER"))  #170 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('getMaxRatio',))  #170 (line in Coconut source)

class QuickCheckVerbose(_coconut.typing.NamedTuple("QuickCheckVerbose", [("isVerbose", 'bool')]), IsOption):  #173 (line in Coconut source)
    """
    newtype QuickCheckVerbose = QuickCheckVerbose Bool
    """  #176 (line in Coconut source)
    __slots__ = ()  #173 (line in Coconut source)
    _coconut_is_data = True  #173 (line in Coconut source)
    __match_args__ = ('isVerbose',)  #173 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #173 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #173 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #173 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #173 (line in Coconut source)
    def __eq__(self, other):  #173 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #173 (line in Coconut source)
    def __hash__(self):  #173 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #173 (line in Coconut source)
    if not TYPE_CHECKING:  #173 (line in Coconut source)
        isVerbose: bool  #173 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #173 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #173 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #173 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #173 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #173 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (isVerbose,) = _coconut.data_field_getters(1)  #173 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #173 (line in Coconut source)
    __optionName__ = "quickcheck-verbose"  #177 (line in Coconut source)
    __optionHelp__ = "Show the generated test cases"  #178 (line in Coconut source)

    @staticmethod  #180 (line in Coconut source)
    def __defaultValue__() -> QuickCheckVerbose:  #181 (line in Coconut source)
        return QuickCheckVerbose(False)  #181 (line in Coconut source)


    @staticmethod  #183 (line in Coconut source)
    @_coconut_tco  #184 (line in Coconut source)
    def __parseValue__(text: str) -> Maybe[QuickCheckVerbose]:  #184 (line in Coconut source)
        return _coconut_tail_call_of((fmap))(QuickCheckVerbose, safeReadBool(text))  #185 (line in Coconut source)


    @classmethod  #188 (line in Coconut source)
    @_coconut_tco  #189 (line in Coconut source)
    def __optionCLParser__(cls) -> Parser:  #189 (line in Coconut source)
        return _coconut_tail_call_of(mkFlagCLParser)(idm, QuickCheckVerbose(True))  #189 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('isVerbose',))  #189 (line in Coconut source)

@deriving(Ord)  #192 (line in Coconut source)
class QuickCheckMaxShrinks(_coconut.typing.NamedTuple("QuickCheckMaxShrinks", [("getMaxShrinks", 'int')]), IsOption):  #193 (line in Coconut source)
    """
    newtype QuickCheckMaxShrinks = QuickCheckMaxShrinks Int
    """  #196 (line in Coconut source)
    __slots__ = ()  #193 (line in Coconut source)
    _coconut_is_data = True  #193 (line in Coconut source)
    __match_args__ = ('getMaxShrinks',)  #193 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #193 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #193 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #193 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #193 (line in Coconut source)
    def __eq__(self, other):  #193 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #193 (line in Coconut source)
    def __hash__(self):  #193 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #193 (line in Coconut source)
    if not TYPE_CHECKING:  #193 (line in Coconut source)
        getMaxShrinks: int  #193 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #193 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #193 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #193 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #193 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #193 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (getMaxShrinks,) = _coconut.data_field_getters(1)  #193 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #193 (line in Coconut source)
    __optionName__ = "quickcheck-shrinks"  #197 (line in Coconut source)
    __optionHelp__ = "Number of shrinks allowed before QuickCheck will fail a test"  #198 (line in Coconut source)

    @staticmethod  #200 (line in Coconut source)
    @_coconut_tco  #201 (line in Coconut source)
    def __defaultValue__() -> QuickCheckMaxShrinks:  #201 (line in Coconut source)
        return _coconut_tail_call_of(QuickCheckMaxShrinks)(  #201 (line in Coconut source)
            _QC.stdArgs.maxShrinks)  #202 (line in Coconut source)


    @staticmethod  #205 (line in Coconut source)
    @_coconut_tco  #206 (line in Coconut source)
    def __parseValue__(text: str) -> Maybe[QuickCheckMaxShrinks]:  #206 (line in Coconut source)
        return _coconut_tail_call_of(_number)(  #206 (line in Coconut source)
            QuickCheckMaxShrinks, text)  #207 (line in Coconut source)


    @staticmethod  #210 (line in Coconut source)
    @_coconut_tco  #211 (line in Coconut source)
    def __showDefaultValue__(x: QuickCheckMaxShrinks) -> Maybe[str]:  #211 (line in Coconut source)
        return _coconut_tail_call_of(Just)(  #211 (line in Coconut source)
            str(x.getMaxShrinks))  #212 (line in Coconut source)


    @classmethod  #215 (line in Coconut source)
    @_coconut_tco  #216 (line in Coconut source)
    def __optionCLParser__(cls) -> Parser:  #216 (line in Coconut source)
        return _coconut_tail_call_of(mkOptionCLParser)(cls, metavar("NUMBER"))  #216 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('getMaxShrinks',))  #216 (line in Coconut source)

@_coconut_tco  #219 (line in Coconut source)
def optionSetToArgs(options: OptionSet) -> Args:  #219 (line in Coconut source)
    """
    optionSetToArgs :: OptionSet -> IO (Int, QC.Args)
    """  #222 (line in Coconut source)
    return _coconut_tail_call_of(_with_replay)(lookupOption(QuickCheckReplay, options), _QC.stdArgs._replace(  #223 (line in Coconut source)
        chatty=False,  #224 (line in Coconut source)
        maxSuccess=lookupOption(QuickCheckTests, options).getTests,  #225 (line in Coconut source)
        maxSize=lookupOption(QuickCheckMaxSize, options).getMaxSize,  #226 (line in Coconut source)
        maxDiscardRatio=lookupOption(QuickCheckMaxRatio, options).getMaxRatio,  #227 (line in Coconut source)
        maxShrinks=lookupOption(QuickCheckMaxShrinks, options).getMaxShrinks))  #228 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(optionSetToArgs)  #219 (line in Coconut source)


if TYPE_CHECKING:  #232 (line in Coconut source)
    @_coconut_tco  #232 (line in Coconut source)
    def _with_replay(replay: QuickCheckReplay, args: Args) -> Args:  #232 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #232 (line in Coconut source)
            if _coconut.isinstance(replay, QuickCheckReplayNone) or _coconut.isinstance(replay, QuickCheckReplayLegacy) or _coconut.isinstance(replay, ReplayCase):  #232 (line in Coconut source)
                pass  #232 (line in Coconut source)
            else:  #232 (line in Coconut source)
                _coconut.match_must_be_total(replay)  #232 (line in Coconut source)
        if _coconut.isinstance(replay, QuickCheckReplayNone):  #234 (line in Coconut source)
            return args  #234 (line in Coconut source)
        if _coconut.isinstance(replay, QuickCheckReplayLegacy):  #235 (line in Coconut source)
            _coconut_case_seed_0 = replay.seed  #235 (line in Coconut source)
            return args._replace(seed=_coconut_case_seed_0)  #235 (line in Coconut source)
        if _coconut.isinstance(replay, ReplayCase):  #236 (line in Coconut source)
            _coconut_case_seed_1 = replay.seed  #236 (line in Coconut source)
            size = replay.size  #236 (line in Coconut source)
            return args._replace(replay=(_coconut_case_seed_1, size))  #236 (line in Coconut source)


        raise _coconut.NotImplementedError  #232 (line in Coconut source)
else:  #232 (line in Coconut source)
    @_coconut_tco  #232 (line in Coconut source)
    @_coconut_match_params('1 replay, args', {"replay": 'QuickCheckReplay', "args": 'Args', "return": 'Args'})  #233 (line in Coconut source)
    def _with_replay(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #232 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #232 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #232 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #232 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #232 (line in Coconut source)
        if not _coconut_match_check_0:  #234 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #234 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("args" in _coconut_match_kwargs)):  #234 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #234 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("args")  #234 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, QuickCheckReplayNone):  #234 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_data_fields(_coconut_match_temp_0, QuickCheckReplayNone, 'QuickCheckReplayNone', 0)  #234 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_match_temp_1  #234 (line in Coconut source)
                    if _coconut_match_temp_2 is not None:  #234 (line in Coconut source)
                        if not _coconut_match_kwargs:  #234 (line in Coconut source)
                            _coconut_match_check_0 = True  #234 (line in Coconut source)
            if _coconut_match_check_0:  #234 (line in Coconut source)
                args = _coconut_match_set_name_args  #234 (line in Coconut source)

                return args  #234 (line in Coconut source)

        if not _coconut_match_check_0:  #235 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #235 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("args" in _coconut_match_kwargs)):  #235 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[0]  #235 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("args")  #235 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_3, QuickCheckReplayLegacy):  #235 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_data_fields(_coconut_match_temp_3, QuickCheckReplayLegacy, 'QuickCheckReplayLegacy', 1)  #235 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_match_temp_4  #235 (line in Coconut source)
                    if _coconut_match_temp_5 is not None:  #235 (line in Coconut source)
                        _coconut_match_set_name_seed = _coconut_match_temp_5[0]  #235 (line in Coconut source)
                        if not _coconut_match_kwargs:  #235 (line in Coconut source)
                            _coconut_match_check_0 = True  #235 (line in Coconut source)
            if _coconut_match_check_0:  #235 (line in Coconut source)
                seed = _coconut_match_set_name_seed  #235 (line in Coconut source)
                args = _coconut_match_set_name_args  #235 (line in Coconut source)

                return _coconut_tail_call_of(args._replace)(seed=seed)  #235 (line in Coconut source)

        if not _coconut_match_check_0:  #236 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #236 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("args" in _coconut_match_kwargs)):  #236 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[0]  #236 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("args")  #236 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_6, ReplayCase):  #236 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_data_fields(_coconut_match_temp_6, ReplayCase, 'ReplayCase', 2)  #236 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_match_temp_7  #236 (line in Coconut source)
                    if _coconut_match_temp_8 is not None:  #236 (line in Coconut source)
                        _coconut_match_set_name_seed = _coconut_match_temp_8[0]  #236 (line in Coconut source)
                        _coconut_match_set_name_size = _coconut_match_temp_8[1]  #236 (line in Coconut source)
                        if not _coconut_match_kwargs:  #236 (line in Coconut source)
                            _coconut_match_check_0 = True  #236 (line in Coconut source)
            if _coconut_match_check_0:  #236 (line in Coconut source)
                seed = _coconut_match_set_name_seed  #236 (line in Coconut source)
                size = _coconut_match_set_name_size  #236 (line in Coconut source)
                args = _coconut_match_set_name_args  #236 (line in Coconut source)

                return _coconut_tail_call_of(args._replace)(replay=(seed, size))  #236 (line in Coconut source)



        if _coconut_match_check_0 is False:  #232 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _with_replay:', _coconut_match_args, _coconut_match_kwargs)  #232 (line in Coconut source)




if TYPE_CHECKING:  #239 (line in Coconut source)
    @_coconut_tco  #239 (line in Coconut source)
    def _outcome(show_replay: bool, result: Result) -> TestResult:  #239 (line in Coconut source)
        """A test's result, from QuickCheck's."""  #239 (line in Coconut source)

        if _QC.isSuccess(result):  #242 (line in Coconut source)
            return testPassed(result.output)  #242 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(_QC.Failure, _coconut.typing.cast(_QC.Failure, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #243 (line in Coconut source)
        if _coconut.isinstance(show_replay, _coconut.bool) and show_replay is True and _coconut.is_instance(result, _coconut_case_instance_0):  #243 (line in Coconut source)
            _coconut_case_result_0 = _coconut_sentinel  #243 (line in Coconut source)
            return testFailed(  #243 (line in Coconut source)
                f'{_coconut_case_result_0.output}\nUse --quickcheck-replay="({_coconut_case_result_0.usedSeed},{_coconut_case_result_0.usedSize})" to reproduce.')  #244 (line in Coconut source)
        _coconut_case_result_1 = _coconut_sentinel  #246 (line in Coconut source)
        return testFailed(_coconut_case_result_1.output)  #246 (line in Coconut source)


else:  #239 (line in Coconut source)
    @_coconut_tco  #239 (line in Coconut source)
    @_coconut_match_params('1 show_replay, result', {"show_replay": 'bool', "result": 'Result', "return": 'TestResult'})  #240 (line in Coconut source)
    def _outcome(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #239 (line in Coconut source)
        """A test's result, from QuickCheck's."""  #239 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #239 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #239 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #239 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #239 (line in Coconut source)
        if not _coconut_match_check_1:  #242 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #242 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("result" in _coconut_match_kwargs)):  #242 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("result")  #242 (line in Coconut source)
                _coconut_match_set_name_result = _coconut_match_temp_9  #242 (line in Coconut source)
                if not _coconut_match_kwargs:  #242 (line in Coconut source)
                    _coconut_match_check_1 = True  #242 (line in Coconut source)
            if _coconut_match_check_1:  #242 (line in Coconut source)
                result = _coconut_match_set_name_result  #242 (line in Coconut source)
                if _QC.isSuccess(result):  #242 (line in Coconut source)

                    return _coconut_tail_call_of(testPassed)(result.output)  #242 (line in Coconut source)
                else:  #242 (line in Coconut source)
                    _coconut_match_check_1 = False  #242 (line in Coconut source)

        if not _coconut_match_check_1:  #243 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #243 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("result" in _coconut_match_kwargs)):  #243 (line in Coconut source)
                if _coconut_match_args[0] is True:  #243 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("result")  #243 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_10, _QC.Failure):  #243 (line in Coconut source)
                        _coconut_match_set_name_result = _coconut_match_temp_10  #243 (line in Coconut source)
                        if not _coconut_match_kwargs:  #243 (line in Coconut source)
                            _coconut_match_check_1 = True  #243 (line in Coconut source)
            if _coconut_match_check_1:  #243 (line in Coconut source)
                result = _coconut_match_set_name_result  #243 (line in Coconut source)

                return _coconut_tail_call_of(testFailed)(  #243 (line in Coconut source)
                    f'{result.output}\nUse --quickcheck-replay="({result.usedSeed},{result.usedSize})" to reproduce.')  #244 (line in Coconut source)

        if not _coconut_match_check_1:  #246 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #246 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("result" in _coconut_match_kwargs)):  #246 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("result")  #246 (line in Coconut source)
                _coconut_match_set_name_result = _coconut_match_temp_11  #246 (line in Coconut source)
                if not _coconut_match_kwargs:  #246 (line in Coconut source)
                    _coconut_match_check_1 = True  #246 (line in Coconut source)
            if _coconut_match_check_1:  #246 (line in Coconut source)
                result = _coconut_match_set_name_result  #246 (line in Coconut source)

                return _coconut_tail_call_of(testFailed)(result.output)  #246 (line in Coconut source)



        if _coconut_match_check_1 is False:  #239 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _outcome:', _coconut_match_args, _coconut_match_kwargs)  #239 (line in Coconut source)




class QC(_coconut.typing.NamedTuple("QC", [("prop", 'T.Any')]), IsTest):  #249 (line in Coconut source)
    """
    newtype QC = QC QC.Property
    """  #252 (line in Coconut source)
    __slots__ = ()  #249 (line in Coconut source)
    _coconut_is_data = True  #249 (line in Coconut source)
    __match_args__ = ('prop',)  #249 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #249 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #249 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #249 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #249 (line in Coconut source)
    def __eq__(self, other):  #249 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #249 (line in Coconut source)
    def __hash__(self):  #249 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #249 (line in Coconut source)
    if not TYPE_CHECKING:  #249 (line in Coconut source)
        prop: T.Any  #249 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #249 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #249 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #249 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #249 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #249 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (prop,) = _coconut.data_field_getters(1)  #249 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #249 (line in Coconut source)
    __testOptions__ = [  #253 (line in Coconut source)
        Option(QuickCheckTests),  #254 (line in Coconut source)
        Option(QuickCheckReplay),  #255 (line in Coconut source)
        Option(QuickCheckShowReplay),  #256 (line in Coconut source)
        Option(QuickCheckMaxSize),  #257 (line in Coconut source)
        Option(QuickCheckMaxRatio),  #258 (line in Coconut source)
        Option(QuickCheckVerbose),  #259 (line in Coconut source)
        Option(QuickCheckMaxShrinks)]  #260 (line in Coconut source)

    @_coconut_tco  #263 (line in Coconut source)
    def __run__(  #263 (line in Coconut source)
        self,  #264 (line in Coconut source)
        options: OptionSet,  #265 (line in Coconut source)
        report: _coconut.typing.Callable[[Progress], IO[T.Any]]  #266 (line in Coconut source)
        ) -> IO[TestResult]:  #267 (line in Coconut source)
        _coconut_where_prop_0 = (  #271 (line in Coconut source)
            _QC.verbose(self.prop)  #272 (line in Coconut source)
            if lookupOption(QuickCheckVerbose, options).isVerbose  #273 (line in Coconut source)
            else self.prop)  #274 (line in Coconut source)


        return _coconut_tail_call_of((fmap))(  #268 (line in Coconut source)
            _coconut_partial(_outcome, lookupOption(QuickCheckShowReplay, options).isShowing),  #269 (line in Coconut source)
            _QC.quickCheckWithResult(optionSetToArgs(options), _coconut_where_prop_0))  #268 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('prop',))  #263 (line in Coconut source)

@_coconut_tco  #268 (line in Coconut source)
def testProperty(name: TestName, prop: T.Any) -> TestTree:  #278 (line in Coconut source)
    """
    testProperty :: Testable a => TestName -> a -> TestTree
    """  #281 (line in Coconut source)
    return _coconut_tail_call_of(singleTest)(name, QC(prop))  #282 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(testProperty)  #278 (line in Coconut source)


@_coconut_tco  #285 (line in Coconut source)
def testProperties(name: TestName, props: _coconut.typing.Iterable[(_coconut.typing.Tuple[str, T.Any])]) -> TestTree:  #285 (line in Coconut source)
    """
    testProperties :: TestName -> [(String, Property)] -> TestTree
    -- testProperties("Lists", allProperties(module)), for example
    """  #289 (line in Coconut source)
    return _coconut_tail_call_of(testGroup)(name, [testProperty(title, prop) for title, prop in props])  #290 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(testProperties)  #285 (line in Coconut source)


__all__ = [  #293 (line in Coconut source)
    "testProperty",  #294 (line in Coconut source)
    "testProperties",  #295 (line in Coconut source)
    "QuickCheckTests",  #296 (line in Coconut source)
    "QuickCheckReplay",  #297 (line in Coconut source)
    "QuickCheckReplayNone",  #298 (line in Coconut source)
    "QuickCheckReplayLegacy",  #299 (line in Coconut source)
    "ReplayCase",  #300 (line in Coconut source)
    "QuickCheckShowReplay",  #301 (line in Coconut source)
    "QuickCheckMaxSize",  #302 (line in Coconut source)
    "QuickCheckMaxRatio",  #303 (line in Coconut source)
    "QuickCheckVerbose",  #304 (line in Coconut source)
    "QuickCheckMaxShrinks",  #305 (line in Coconut source)
    "QC",  #306 (line in Coconut source)
    "optionSetToArgs"]  #307 (line in Coconut source)
__all__.extend(_QC.__all__)  # NOQA (re-exported; pyright reads this form)  #309 (line in Coconut source)
