#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xac042990

# Compiled with Coconut version 3.4.0-post_dev35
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
import os as _coconut_os
_coconut_header_info = ('3.4.0-post_dev35', '39', True)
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
from prelude.base.io import IO  #17 (line in Coconut source)
from prelude.base.types import Maybe  #18 (line in Coconut source)
from prelude.base.types import Just  #18 (line in Coconut source)
from prelude.base.types import nothing  #18 (line in Coconut source)
from prelude.Options.Applicative import Parser  #19 (line in Coconut source)
from prelude.Options.Applicative import metavar  #19 (line in Coconut source)
from prelude.Test.QuickCheck import *  # type: ignore  # NOQA (re-exported)  #20 (line in Coconut source)
from prelude.Test.Tasty.Core import testGroup  #21 (line in Coconut source)
from prelude.Test.Tasty.Options import IsOption  #22 (line in Coconut source)
from prelude.Test.Tasty.Options import Option  #22 (line in Coconut source)
from prelude.Test.Tasty.Options import OptionSet  #22 (line in Coconut source)
from prelude.Test.Tasty.Options import idm  #22 (line in Coconut source)
from prelude.Test.Tasty.Options import lookupOption  #22 (line in Coconut source)
from prelude.Test.Tasty.Options import mkFlagCLParser  #22 (line in Coconut source)
from prelude.Test.Tasty.Options import mkOptionCLParser  #22 (line in Coconut source)
from prelude.Test.Tasty.Options import safeRead  #22 (line in Coconut source)
from prelude.Test.Tasty.Options import safeReadBool  #22 (line in Coconut source)
from prelude.Test.Tasty.Providers import IsTest  #25 (line in Coconut source)
from prelude.Test.Tasty.Providers import Progress  #25 (line in Coconut source)
from prelude.Test.Tasty.Providers import Result as TestResult  #25 (line in Coconut source)
from prelude.Test.Tasty.Providers import TestName  #25 (line in Coconut source)
from prelude.Test.Tasty.Providers import TestTree  #25 (line in Coconut source)
from prelude.Test.Tasty.Providers import singleTest  #25 (line in Coconut source)
from prelude.Test.Tasty.Providers import testFailed  #25 (line in Coconut source)
from prelude.Test.Tasty.Providers import testPassed  #25 (line in Coconut source)
from prelude.util import deriving  #28 (line in Coconut source)


@_coconut_tco  #31 (line in Coconut source)
def _number(tp: T.Any, text: str) -> Maybe[T.Any]:  #31 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(tp, safeRead(int, text.replace("_", "")))  #31 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_number)  #31 (line in Coconut source)


class QuickCheckTests(_coconut.typing.NamedTuple("QuickCheckTests", [("getTests", 'int')]), IsOption):  #34 (line in Coconut source)
    """
    newtype QuickCheckTests = QuickCheckTests Int
    """  #37 (line in Coconut source)
    __slots__ = ()  #34 (line in Coconut source)
    _coconut_is_data = True  #34 (line in Coconut source)
    __match_args__ = ('getTests',)  #34 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #34 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #34 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #34 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #34 (line in Coconut source)
    def __eq__(self, other):  #34 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #34 (line in Coconut source)
    def __hash__(self):  #34 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #34 (line in Coconut source)
    if not TYPE_CHECKING:  #34 (line in Coconut source)
        getTests: int  #34 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #34 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #34 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #34 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #34 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #34 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (getTests,) = _coconut.data_field_getters(1)  #34 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #34 (line in Coconut source)
    __optionName__ = "quickcheck-tests"  #38 (line in Coconut source)
    __optionHelp__ = "Number of test cases for QuickCheck to generate. Underscores accepted: e.g. 10_000_000"  #39 (line in Coconut source)

    @staticmethod  #41 (line in Coconut source)
    def __defaultValue__() -> QuickCheckTests:  #42 (line in Coconut source)
        return QuickCheckTests(100)  #42 (line in Coconut source)


    @staticmethod  #44 (line in Coconut source)
    @_coconut_tco  #45 (line in Coconut source)
    def __parseValue__(text: str) -> Maybe[QuickCheckTests]:  #45 (line in Coconut source)
        return _coconut_tail_call_of(_number)(QuickCheckTests, text)  #45 (line in Coconut source)


    @staticmethod  #47 (line in Coconut source)
    @_coconut_tco  #48 (line in Coconut source)
    def __showDefaultValue__(x: QuickCheckTests) -> Maybe[str]:  #48 (line in Coconut source)
        return _coconut_tail_call_of(Just)(str(x.getTests))  #48 (line in Coconut source)


    @classmethod  #50 (line in Coconut source)
    @_coconut_tco  #51 (line in Coconut source)
    def __optionCLParser__(cls) -> Parser:  #51 (line in Coconut source)
        return _coconut_tail_call_of(mkOptionCLParser)(cls, metavar("NUMBER"))  #51 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('getTests',))  #51 (line in Coconut source)

class _coconut_union_QuickCheckReplay(_coconut.union_base, IsOption):  #54 (line in Coconut source)
    """
    data QuickCheckReplay
      = QuickCheckReplayNone
      | QuickCheckReplayLegacy Int
      | QuickCheckReplay (QCGen, Int)
    -- which test cases to try: any, those from a seed, or first the one that
    --  a failure said to replay (whose constructor is ReplayCase here)
    """  #62 (line in Coconut source)
    __slots__ = ()  #54 (line in Coconut source)
    if TYPE_CHECKING:  #54 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[QuickCheckReplayNone], _coconut.typing.Type[QuickCheckReplayLegacy], _coconut.typing.Type[ReplayCase]], ...]]'  #54 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_QuickCheckReplay]]'  #54 (line in Coconut source)
    else:  #54 (line in Coconut source)
        _coconut_union_variants = ('QuickCheckReplayNone', 'QuickCheckReplayLegacy', 'ReplayCase')  #54 (line in Coconut source)
    __optionName__ = "quickcheck-replay"  #67 (line in Coconut source)
    __optionHelp__ = "Random seed to use for replaying a previous test run"  #68 (line in Coconut source)

    @staticmethod  #70 (line in Coconut source)
    def __defaultValue__() -> QuickCheckReplay:  #71 (line in Coconut source)
        return QuickCheckReplayNone()  #71 (line in Coconut source)


    @staticmethod  #73 (line in Coconut source)
    @_coconut_tco  #74 (line in Coconut source)
    def __parseValue__(text: str) -> Maybe[QuickCheckReplay]:  #74 (line in Coconut source)
        _coconut_case_match_to_0 = text.strip("() ").split(",")  #74 (line in Coconut source)
        _coconut_case_match_check_0 = False  # type: _coconut.bool  #75 (line in Coconut source)
        if TYPE_CHECKING:  #75 (line in Coconut source)
            _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #75 (line in Coconut source)
            _coconut_match_set_name_seed = _coconut_sentinel  #75 (line in Coconut source)
            seed = _coconut_sentinel  #75 (line in Coconut source)
        if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence))) and (_coconut.len(_coconut_case_match_to_0) == 1):  #75 (line in Coconut source)
            _coconut_match_set_name_seed = _coconut_case_match_to_0[0]  #75 (line in Coconut source)
            _coconut_case_match_check_0 = True  #75 (line in Coconut source)
        if _coconut_case_match_check_0:  #75 (line in Coconut source)
            seed = _coconut_match_set_name_seed  #75 (line in Coconut source)
        if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)):  #75 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case [seed] = safeRead(int, seed) |> fmap$(QuickCheckReplayLegacy)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #75 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #75 (line in Coconut source)
            return _coconut_tail_call_of((fmap))(QuickCheckReplayLegacy, safeRead(int, seed))  #75 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #76 (line in Coconut source)
            if TYPE_CHECKING:  #76 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #76 (line in Coconut source)
                _coconut_match_set_name_seed = _coconut_sentinel  #76 (line in Coconut source)
                _coconut_match_set_name_size = _coconut_sentinel  #76 (line in Coconut source)
                seed = _coconut_sentinel  #76 (line in Coconut source)
                size = _coconut_sentinel  #76 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence))) and (_coconut.len(_coconut_case_match_to_0) == 2):  #76 (line in Coconut source)
                _coconut_match_set_name_seed = _coconut_case_match_to_0[0]  #76 (line in Coconut source)
                _coconut_match_set_name_size = _coconut_case_match_to_0[1]  #76 (line in Coconut source)
                _coconut_case_match_check_0 = True  #76 (line in Coconut source)
            if _coconut_case_match_check_0:  #76 (line in Coconut source)
                seed = _coconut_match_set_name_seed  #76 (line in Coconut source)
                size = _coconut_match_set_name_size  #76 (line in Coconut source)
            if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)):  #76 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case [seed, size] = liftA2(ReplayCase, safeRead(int, seed), safeRead(int, size))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #76 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #76 (line in Coconut source)
                return _coconut_tail_call_of(liftA2)(ReplayCase, safeRead(int, seed), safeRead(int, size))  #76 (line in Coconut source)
        return nothing  #77 (line in Coconut source)


    @classmethod  #79 (line in Coconut source)
    @_coconut_tco  #80 (line in Coconut source)
    def __optionCLParser__(cls) -> Parser:  #80 (line in Coconut source)
        return _coconut_tail_call_of(mkOptionCLParser)(cls, metavar("SEED"))  #80 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #54 (line in Coconut source)
_coconut.class_named(_coconut_py_str('QuickCheckReplay'))(_coconut_union_QuickCheckReplay)  #54 (line in Coconut source)
class QuickCheckReplayNone(_coconut_union_QuickCheckReplay, _coconut.collections.namedtuple("QuickCheckReplayNone", ()), _coconut.union_variant, IsOption):  #63 (line in Coconut source)
    __slots__ = ()  #63 (line in Coconut source)
    _coconut_is_data = True  #63 (line in Coconut source)
    __match_args__ = ()  #63 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #63 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #63 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #63 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #63 (line in Coconut source)
    def __eq__(self, other):  #63 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #63 (line in Coconut source)
    def __hash__(self):  #63 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #63 (line in Coconut source)
    if not TYPE_CHECKING:  #63 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #63 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #63 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #63 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #63 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #63 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #63 (line in Coconut source)

class QuickCheckReplayLegacy(_coconut_union_QuickCheckReplay, _coconut.typing.NamedTuple("QuickCheckReplayLegacy", [("seed", 'int')]), _coconut.union_variant, IsOption):  #64 (line in Coconut source)
    __slots__ = ()  #64 (line in Coconut source)
    _coconut_is_data = True  #64 (line in Coconut source)
    __match_args__ = ('seed',)  #64 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #64 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #64 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #64 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #64 (line in Coconut source)
    def __eq__(self, other):  #64 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #64 (line in Coconut source)
    def __hash__(self):  #64 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #64 (line in Coconut source)
    if not TYPE_CHECKING:  #64 (line in Coconut source)
        seed: int  #64 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #64 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #64 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #64 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #64 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #64 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (seed,) = _coconut.data_field_getters(1)  #64 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #64 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('seed',))  #64 (line in Coconut source)
class ReplayCase(_coconut_union_QuickCheckReplay, _coconut.typing.NamedTuple("ReplayCase", [("seed", 'int'), ("size", 'int')]), _coconut.union_variant, IsOption):  #65 (line in Coconut source)
    __slots__ = ()  #65 (line in Coconut source)
    _coconut_is_data = True  #65 (line in Coconut source)
    __match_args__ = ('seed', 'size')  #65 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #65 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #65 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #65 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #65 (line in Coconut source)
    def __eq__(self, other):  #65 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #65 (line in Coconut source)
    def __hash__(self):  #65 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #65 (line in Coconut source)
    if not TYPE_CHECKING:  #65 (line in Coconut source)
        seed: int  #65 (line in Coconut source)
        size: int  #65 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #65 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #65 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #65 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #65 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #65 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (seed, size,) = _coconut.data_field_getters(2)  #65 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #65 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('seed', 'size'))  #65 (line in Coconut source)
if TYPE_CHECKING:  #54 (line in Coconut source)
    QuickCheckReplay = QuickCheckReplayNone | QuickCheckReplayLegacy | ReplayCase  #54 (line in Coconut source)
else:  #54 (line in Coconut source)
    _coconut_union_QuickCheckReplay.__union_variants__ = (QuickCheckReplayNone, QuickCheckReplayLegacy, ReplayCase)  #54 (line in Coconut source)
    _coconut_union_QuickCheckReplay.__union__ = _coconut_union_QuickCheckReplay  #54 (line in Coconut source)
    QuickCheckReplay = _coconut_union_QuickCheckReplay  #54 (line in Coconut source)

class QuickCheckShowReplay(_coconut.typing.NamedTuple("QuickCheckShowReplay", [("isShowing", 'bool')]), IsOption):  #83 (line in Coconut source)
    """
    newtype QuickCheckShowReplay = QuickCheckShowReplay Bool
    """  #86 (line in Coconut source)
    __slots__ = ()  #83 (line in Coconut source)
    _coconut_is_data = True  #83 (line in Coconut source)
    __match_args__ = ('isShowing',)  #83 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #83 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #83 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #83 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #83 (line in Coconut source)
    def __eq__(self, other):  #83 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #83 (line in Coconut source)
    def __hash__(self):  #83 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #83 (line in Coconut source)
    if not TYPE_CHECKING:  #83 (line in Coconut source)
        isShowing: bool  #83 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #83 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #83 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #83 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #83 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #83 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (isShowing,) = _coconut.data_field_getters(1)  #83 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #83 (line in Coconut source)
    __optionName__ = "quickcheck-show-replay"  #87 (line in Coconut source)
    __optionHelp__ = "Show a replay token for replaying tests"  #88 (line in Coconut source)

    @staticmethod  #90 (line in Coconut source)
    def __defaultValue__() -> QuickCheckShowReplay:  #91 (line in Coconut source)
        return QuickCheckShowReplay(True)  #91 (line in Coconut source)


    @staticmethod  #93 (line in Coconut source)
    @_coconut_tco  #94 (line in Coconut source)
    def __parseValue__(text: str) -> Maybe[QuickCheckShowReplay]:  #94 (line in Coconut source)
        return _coconut_tail_call_of((fmap))(QuickCheckShowReplay, safeReadBool(text))  #94 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('isShowing',))  #94 (line in Coconut source)

class QuickCheckMaxSize(_coconut.typing.NamedTuple("QuickCheckMaxSize", [("getMaxSize", 'int')]), IsOption):  #97 (line in Coconut source)
    """
    newtype QuickCheckMaxSize = QuickCheckMaxSize Int
    """  #100 (line in Coconut source)
    __slots__ = ()  #97 (line in Coconut source)
    _coconut_is_data = True  #97 (line in Coconut source)
    __match_args__ = ('getMaxSize',)  #97 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #97 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #97 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #97 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #97 (line in Coconut source)
    def __eq__(self, other):  #97 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #97 (line in Coconut source)
    def __hash__(self):  #97 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #97 (line in Coconut source)
    if not TYPE_CHECKING:  #97 (line in Coconut source)
        getMaxSize: int  #97 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #97 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #97 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #97 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #97 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #97 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (getMaxSize,) = _coconut.data_field_getters(1)  #97 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #97 (line in Coconut source)
    __optionName__ = "quickcheck-max-size"  #101 (line in Coconut source)
    __optionHelp__ = "Size of the biggest test cases quickcheck generates"  #102 (line in Coconut source)

    @staticmethod  #104 (line in Coconut source)
    def __defaultValue__() -> QuickCheckMaxSize:  #105 (line in Coconut source)
        return QuickCheckMaxSize(_QC.stdArgs.maxSize)  #105 (line in Coconut source)


    @staticmethod  #107 (line in Coconut source)
    @_coconut_tco  #108 (line in Coconut source)
    def __parseValue__(text: str) -> Maybe[QuickCheckMaxSize]:  #108 (line in Coconut source)
        return _coconut_tail_call_of(_number)(QuickCheckMaxSize, text)  #108 (line in Coconut source)


    @staticmethod  #110 (line in Coconut source)
    @_coconut_tco  #111 (line in Coconut source)
    def __showDefaultValue__(x: QuickCheckMaxSize) -> Maybe[str]:  #111 (line in Coconut source)
        return _coconut_tail_call_of(Just)(str(x.getMaxSize))  #111 (line in Coconut source)


    @classmethod  #113 (line in Coconut source)
    @_coconut_tco  #114 (line in Coconut source)
    def __optionCLParser__(cls) -> Parser:  #114 (line in Coconut source)
        return _coconut_tail_call_of(mkOptionCLParser)(cls, metavar("NUMBER"))  #114 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('getMaxSize',))  #114 (line in Coconut source)

class QuickCheckMaxRatio(_coconut.typing.NamedTuple("QuickCheckMaxRatio", [("getMaxRatio", 'int')]), IsOption):  #117 (line in Coconut source)
    """
    newtype QuickCheckMaxRatio = QuickCheckMaxRatio Int
    """  #120 (line in Coconut source)
    __slots__ = ()  #117 (line in Coconut source)
    _coconut_is_data = True  #117 (line in Coconut source)
    __match_args__ = ('getMaxRatio',)  #117 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #117 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #117 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #117 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #117 (line in Coconut source)
    def __eq__(self, other):  #117 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #117 (line in Coconut source)
    def __hash__(self):  #117 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #117 (line in Coconut source)
    if not TYPE_CHECKING:  #117 (line in Coconut source)
        getMaxRatio: int  #117 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #117 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #117 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #117 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #117 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #117 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (getMaxRatio,) = _coconut.data_field_getters(1)  #117 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #117 (line in Coconut source)
    __optionName__ = "quickcheck-max-ratio"  #121 (line in Coconut source)
    __optionHelp__ = "Maximum number of discarded tests per successful test before giving up"  #122 (line in Coconut source)

    @staticmethod  #124 (line in Coconut source)
    def __defaultValue__() -> QuickCheckMaxRatio:  #125 (line in Coconut source)
        return QuickCheckMaxRatio(_QC.stdArgs.maxDiscardRatio)  #125 (line in Coconut source)


    @staticmethod  #127 (line in Coconut source)
    @_coconut_tco  #128 (line in Coconut source)
    def __parseValue__(text: str) -> Maybe[QuickCheckMaxRatio]:  #128 (line in Coconut source)
        return _coconut_tail_call_of(_number)(QuickCheckMaxRatio, text)  #128 (line in Coconut source)


    @staticmethod  #130 (line in Coconut source)
    @_coconut_tco  #131 (line in Coconut source)
    def __showDefaultValue__(x: QuickCheckMaxRatio) -> Maybe[str]:  #131 (line in Coconut source)
        return _coconut_tail_call_of(Just)(str(x.getMaxRatio))  #131 (line in Coconut source)


    @classmethod  #133 (line in Coconut source)
    @_coconut_tco  #134 (line in Coconut source)
    def __optionCLParser__(cls) -> Parser:  #134 (line in Coconut source)
        return _coconut_tail_call_of(mkOptionCLParser)(cls, metavar("NUMBER"))  #134 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('getMaxRatio',))  #134 (line in Coconut source)

class QuickCheckVerbose(_coconut.typing.NamedTuple("QuickCheckVerbose", [("isVerbose", 'bool')]), IsOption):  #137 (line in Coconut source)
    """
    newtype QuickCheckVerbose = QuickCheckVerbose Bool
    """  #140 (line in Coconut source)
    __slots__ = ()  #137 (line in Coconut source)
    _coconut_is_data = True  #137 (line in Coconut source)
    __match_args__ = ('isVerbose',)  #137 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #137 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #137 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #137 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #137 (line in Coconut source)
    def __eq__(self, other):  #137 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #137 (line in Coconut source)
    def __hash__(self):  #137 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #137 (line in Coconut source)
    if not TYPE_CHECKING:  #137 (line in Coconut source)
        isVerbose: bool  #137 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #137 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #137 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #137 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #137 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #137 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (isVerbose,) = _coconut.data_field_getters(1)  #137 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #137 (line in Coconut source)
    __optionName__ = "quickcheck-verbose"  #141 (line in Coconut source)
    __optionHelp__ = "Show the generated test cases"  #142 (line in Coconut source)

    @staticmethod  #144 (line in Coconut source)
    def __defaultValue__() -> QuickCheckVerbose:  #145 (line in Coconut source)
        return QuickCheckVerbose(False)  #145 (line in Coconut source)


    @staticmethod  #147 (line in Coconut source)
    @_coconut_tco  #148 (line in Coconut source)
    def __parseValue__(text: str) -> Maybe[QuickCheckVerbose]:  #148 (line in Coconut source)
        return _coconut_tail_call_of((fmap))(QuickCheckVerbose, safeReadBool(text))  #148 (line in Coconut source)


    @classmethod  #150 (line in Coconut source)
    @_coconut_tco  #151 (line in Coconut source)
    def __optionCLParser__(cls) -> Parser:  #151 (line in Coconut source)
        return _coconut_tail_call_of(mkFlagCLParser)(idm, QuickCheckVerbose(True))  #151 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('isVerbose',))  #151 (line in Coconut source)

class QuickCheckMaxShrinks(_coconut.typing.NamedTuple("QuickCheckMaxShrinks", [("getMaxShrinks", 'int')]), IsOption):  #154 (line in Coconut source)
    """
    newtype QuickCheckMaxShrinks = QuickCheckMaxShrinks Int
    """  #157 (line in Coconut source)
    __slots__ = ()  #154 (line in Coconut source)
    _coconut_is_data = True  #154 (line in Coconut source)
    __match_args__ = ('getMaxShrinks',)  #154 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #154 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #154 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #154 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #154 (line in Coconut source)
    def __eq__(self, other):  #154 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #154 (line in Coconut source)
    def __hash__(self):  #154 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #154 (line in Coconut source)
    if not TYPE_CHECKING:  #154 (line in Coconut source)
        getMaxShrinks: int  #154 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #154 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #154 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #154 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #154 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #154 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (getMaxShrinks,) = _coconut.data_field_getters(1)  #154 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #154 (line in Coconut source)
    __optionName__ = "quickcheck-shrinks"  #158 (line in Coconut source)
    __optionHelp__ = "Number of shrinks allowed before QuickCheck will fail a test"  #159 (line in Coconut source)

    @staticmethod  #161 (line in Coconut source)
    def __defaultValue__() -> QuickCheckMaxShrinks:  #162 (line in Coconut source)
        return QuickCheckMaxShrinks(_QC.stdArgs.maxShrinks)  #162 (line in Coconut source)


    @staticmethod  #164 (line in Coconut source)
    @_coconut_tco  #165 (line in Coconut source)
    def __parseValue__(text: str) -> Maybe[QuickCheckMaxShrinks]:  #165 (line in Coconut source)
        return _coconut_tail_call_of(_number)(QuickCheckMaxShrinks, text)  #165 (line in Coconut source)


    @staticmethod  #167 (line in Coconut source)
    @_coconut_tco  #168 (line in Coconut source)
    def __showDefaultValue__(x: QuickCheckMaxShrinks) -> Maybe[str]:  #168 (line in Coconut source)
        return _coconut_tail_call_of(Just)(str(x.getMaxShrinks))  #168 (line in Coconut source)


    @classmethod  #170 (line in Coconut source)
    @_coconut_tco  #171 (line in Coconut source)
    def __optionCLParser__(cls) -> Parser:  #171 (line in Coconut source)
        return _coconut_tail_call_of(mkOptionCLParser)(cls, metavar("NUMBER"))  #171 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('getMaxShrinks',))  #171 (line in Coconut source)

deriving("Ord")(QuickCheckTests)  #174 (line in Coconut source)
deriving("Ord")(QuickCheckMaxSize)  #175 (line in Coconut source)
deriving("Ord")(QuickCheckMaxRatio)  #176 (line in Coconut source)
deriving("Ord")(QuickCheckMaxShrinks)  #177 (line in Coconut source)


@_coconut_tco  #180 (line in Coconut source)
def optionSetToArgs(options: OptionSet) -> Args:  #180 (line in Coconut source)
    """
    optionSetToArgs :: OptionSet -> IO (Int, QC.Args)
    """  #183 (line in Coconut source)
    return _coconut_tail_call_of(_with_replay)(lookupOption(QuickCheckReplay, options), _QC.stdArgs._replace(  #184 (line in Coconut source)
        chatty=False,  #185 (line in Coconut source)
        maxSuccess=lookupOption(QuickCheckTests, options).getTests,  #186 (line in Coconut source)
        maxSize=lookupOption(QuickCheckMaxSize, options).getMaxSize,  #187 (line in Coconut source)
        maxDiscardRatio=lookupOption(QuickCheckMaxRatio, options).getMaxRatio,  #188 (line in Coconut source)
        maxShrinks=lookupOption(QuickCheckMaxShrinks, options).getMaxShrinks))  #189 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(optionSetToArgs)  #180 (line in Coconut source)


if TYPE_CHECKING:  #193 (line in Coconut source)
    @_coconut_tco  #193 (line in Coconut source)
    def _with_replay(replay: QuickCheckReplay, args: Args) -> Args:  #193 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #193 (line in Coconut source)
    def _coconut_case_def_exhaustiveness_check_0_0(replay: QuickCheckReplay, args: Args) -> None:  #193 (line in Coconut source)
        if _coconut.isinstance(replay, QuickCheckReplayNone) or _coconut.isinstance(replay, QuickCheckReplayLegacy) or _coconut.isinstance(replay, ReplayCase):  #193 (line in Coconut source)
            pass  #193 (line in Coconut source)
        else:  #193 (line in Coconut source)
            _coconut.match_must_be_total(replay)  #193 (line in Coconut source)

else:  #193 (line in Coconut source)
    @_coconut_tco  #193 (line in Coconut source)
    @_coconut_match_params('1 replay, args', {"replay": 'QuickCheckReplay', "args": 'Args', "return": 'Args'})  #194 (line in Coconut source)
    def _with_replay(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #193 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #193 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #193 (line in Coconut source)

        if TYPE_CHECKING:  #193 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #193 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #193 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #193 (line in Coconut source)
        if not _coconut_match_check_0:  #195 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #195 (line in Coconut source)
            if TYPE_CHECKING:  #195 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_sentinel  #195 (line in Coconut source)
                args = _coconut_sentinel  #195 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("args" in _coconut_match_kwargs)):  #195 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #195 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("args")  #195 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, QuickCheckReplayNone):  #195 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_data_fields(_coconut_match_temp_0, QuickCheckReplayNone, 'QuickCheckReplayNone', 0)  #195 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_match_temp_1  #195 (line in Coconut source)
                    if _coconut_match_temp_2 is not None:  #195 (line in Coconut source)
                        if not _coconut_match_kwargs:  #195 (line in Coconut source)
                            _coconut_match_check_0 = True  #195 (line in Coconut source)
            if _coconut_match_check_0:  #195 (line in Coconut source)
                args = _coconut_match_set_name_args  #195 (line in Coconut source)

                return args  #195 (line in Coconut source)

        if not _coconut_match_check_0:  #196 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #196 (line in Coconut source)
            if TYPE_CHECKING:  #196 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #196 (line in Coconut source)
                _coconut_match_set_name_seed = _coconut_sentinel  #196 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_sentinel  #196 (line in Coconut source)
                seed = _coconut_sentinel  #196 (line in Coconut source)
                args = _coconut_sentinel  #196 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("args" in _coconut_match_kwargs)):  #196 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[0]  #196 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("args")  #196 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_3, QuickCheckReplayLegacy):  #196 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_data_fields(_coconut_match_temp_3, QuickCheckReplayLegacy, 'QuickCheckReplayLegacy', 1)  #196 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_match_temp_4  #196 (line in Coconut source)
                    if _coconut_match_temp_5 is not None:  #196 (line in Coconut source)
                        _coconut_match_set_name_seed = _coconut_match_temp_5[0]  #196 (line in Coconut source)
                        if not _coconut_match_kwargs:  #196 (line in Coconut source)
                            _coconut_match_check_0 = True  #196 (line in Coconut source)
            if _coconut_match_check_0:  #196 (line in Coconut source)
                seed = _coconut_match_set_name_seed  #196 (line in Coconut source)
                args = _coconut_match_set_name_args  #196 (line in Coconut source)

                return _coconut_tail_call_of(args._replace)(seed=seed)  #196 (line in Coconut source)

        if not _coconut_match_check_0:  #197 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #197 (line in Coconut source)
            if TYPE_CHECKING:  #197 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #197 (line in Coconut source)
                _coconut_match_set_name_seed = _coconut_sentinel  #197 (line in Coconut source)
                _coconut_match_set_name_size = _coconut_sentinel  #197 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_sentinel  #197 (line in Coconut source)
                seed = _coconut_sentinel  #197 (line in Coconut source)
                size = _coconut_sentinel  #197 (line in Coconut source)
                args = _coconut_sentinel  #197 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("args" in _coconut_match_kwargs)):  #197 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[0]  #197 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("args")  #197 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_6, ReplayCase):  #197 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_data_fields(_coconut_match_temp_6, ReplayCase, 'ReplayCase', 2)  #197 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_match_temp_7  #197 (line in Coconut source)
                    if _coconut_match_temp_8 is not None:  #197 (line in Coconut source)
                        _coconut_match_set_name_seed = _coconut_match_temp_8[0]  #197 (line in Coconut source)
                        _coconut_match_set_name_size = _coconut_match_temp_8[1]  #197 (line in Coconut source)
                        if not _coconut_match_kwargs:  #197 (line in Coconut source)
                            _coconut_match_check_0 = True  #197 (line in Coconut source)
            if _coconut_match_check_0:  #197 (line in Coconut source)
                seed = _coconut_match_set_name_seed  #197 (line in Coconut source)
                size = _coconut_match_set_name_size  #197 (line in Coconut source)
                args = _coconut_match_set_name_args  #197 (line in Coconut source)

                return _coconut_tail_call_of(args._replace)(replay=(seed, size))  #197 (line in Coconut source)



        if _coconut_match_check_0 is False:  #193 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _with_replay:', _coconut_match_args, _coconut_match_kwargs)  #193 (line in Coconut source)




if TYPE_CHECKING:  #200 (line in Coconut source)
    @_coconut_tco  #200 (line in Coconut source)
    def _outcome(show_replay: bool, result: Result) -> TestResult:  #200 (line in Coconut source)
        """A test's result, from QuickCheck's."""  #200 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #200 (line in Coconut source)
else:  #200 (line in Coconut source)
    @_coconut_tco  #200 (line in Coconut source)
    @_coconut_match_params('1 show_replay, result', {"show_replay": 'bool', "result": 'Result', "return": 'TestResult'})  #201 (line in Coconut source)
    def _outcome(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #200 (line in Coconut source)
        """A test's result, from QuickCheck's."""  #200 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #200 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #200 (line in Coconut source)

        if TYPE_CHECKING:  #200 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #200 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #200 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #200 (line in Coconut source)
        if not _coconut_match_check_1:  #203 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #203 (line in Coconut source)
            if TYPE_CHECKING:  #203 (line in Coconut source)
                _coconut_match_set_name_result = _coconut_sentinel  #203 (line in Coconut source)
                result = _coconut_sentinel  #203 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("result" in _coconut_match_kwargs)):  #203 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("result")  #203 (line in Coconut source)
                _coconut_match_set_name_result = _coconut_match_temp_9  #203 (line in Coconut source)
                if not _coconut_match_kwargs:  #203 (line in Coconut source)
                    _coconut_match_check_1 = True  #203 (line in Coconut source)
            if _coconut_match_check_1:  #203 (line in Coconut source)
                result = _coconut_match_set_name_result  #203 (line in Coconut source)
                if _QC.isSuccess(result):  #203 (line in Coconut source)

                    return _coconut_tail_call_of(testPassed)(result.output)  #203 (line in Coconut source)
                else:  #203 (line in Coconut source)
                    _coconut_match_check_1 = False  #203 (line in Coconut source)

        if not _coconut_match_check_1:  #204 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #204 (line in Coconut source)
            if TYPE_CHECKING:  #204 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #204 (line in Coconut source)
                _coconut_match_set_name_result = _coconut_sentinel  #204 (line in Coconut source)
                result = _coconut_sentinel  #204 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("result" in _coconut_match_kwargs)):  #204 (line in Coconut source)
                if _coconut_match_args[0] is True:  #204 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("result")  #204 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_10, _QC.Failure):  #204 (line in Coconut source)
                        _coconut_match_set_name_result = _coconut_match_temp_10  #204 (line in Coconut source)
                        if not _coconut_match_kwargs:  #204 (line in Coconut source)
                            _coconut_match_check_1 = True  #204 (line in Coconut source)
            if _coconut_match_check_1:  #204 (line in Coconut source)
                result = _coconut_match_set_name_result  #204 (line in Coconut source)

                return _coconut_tail_call_of(testFailed)(  #204 (line in Coconut source)
                    f'{result.output}\nUse --quickcheck-replay="({result.usedSeed},{result.usedSize})" to reproduce.')  #205 (line in Coconut source)

        if not _coconut_match_check_1:  #207 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #207 (line in Coconut source)
            if TYPE_CHECKING:  #207 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #207 (line in Coconut source)
                _coconut_match_set_name_result = _coconut_sentinel  #207 (line in Coconut source)
                result = _coconut_sentinel  #207 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("result" in _coconut_match_kwargs)):  #207 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("result")  #207 (line in Coconut source)
                _coconut_match_set_name_result = _coconut_match_temp_11  #207 (line in Coconut source)
                if not _coconut_match_kwargs:  #207 (line in Coconut source)
                    _coconut_match_check_1 = True  #207 (line in Coconut source)
            if _coconut_match_check_1:  #207 (line in Coconut source)
                result = _coconut_match_set_name_result  #207 (line in Coconut source)

                return _coconut_tail_call_of(testFailed)(result.output)  #207 (line in Coconut source)



        if _coconut_match_check_1 is False:  #200 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _outcome:', _coconut_match_args, _coconut_match_kwargs)  #200 (line in Coconut source)




class QC(_coconut.typing.NamedTuple("QC", [("prop", 'T.Any')]), IsTest):  #210 (line in Coconut source)
    """
    newtype QC = QC QC.Property
    """  #213 (line in Coconut source)
    __slots__ = ()  #210 (line in Coconut source)
    _coconut_is_data = True  #210 (line in Coconut source)
    __match_args__ = ('prop',)  #210 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #210 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #210 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #210 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #210 (line in Coconut source)
    def __eq__(self, other):  #210 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #210 (line in Coconut source)
    def __hash__(self):  #210 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #210 (line in Coconut source)
    if not TYPE_CHECKING:  #210 (line in Coconut source)
        prop: T.Any  #210 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #210 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #210 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #210 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #210 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #210 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (prop,) = _coconut.data_field_getters(1)  #210 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #210 (line in Coconut source)
    __testOptions__ = [  #214 (line in Coconut source)
        Option(QuickCheckTests),  #215 (line in Coconut source)
        Option(QuickCheckReplay),  #216 (line in Coconut source)
        Option(QuickCheckShowReplay),  #217 (line in Coconut source)
        Option(QuickCheckMaxSize),  #218 (line in Coconut source)
        Option(QuickCheckMaxRatio),  #219 (line in Coconut source)
        Option(QuickCheckVerbose),  #220 (line in Coconut source)
        Option(QuickCheckMaxShrinks)]  #221 (line in Coconut source)

    @_coconut_tco  #224 (line in Coconut source)
    def __run__(self, options: OptionSet, report: _coconut.typing.Callable[[Progress], IO[T.Any]]) -> IO[TestResult]:  #224 (line in Coconut source)
        _coconut_where_prop_0 = _QC.verbose(self.prop) if lookupOption(QuickCheckVerbose, options).isVerbose else self.prop  #228 (line in Coconut source)


        return _coconut_tail_call_of((fmap))(  #225 (line in Coconut source)
            _coconut_partial(_outcome, lookupOption(QuickCheckShowReplay, options).isShowing),  #226 (line in Coconut source)
            _QC.quickCheckWithResult(optionSetToArgs(options), _coconut_where_prop_0))  #225 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('prop',))  #224 (line in Coconut source)

@_coconut_tco  #225 (line in Coconut source)
def testProperty(name: TestName, prop: T.Any) -> TestTree:  #231 (line in Coconut source)
    """
    testProperty :: Testable a => TestName -> a -> TestTree
    """  #234 (line in Coconut source)
    return _coconut_tail_call_of(singleTest)(name, QC(prop))  #235 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(testProperty)  #231 (line in Coconut source)


@_coconut_tco  #238 (line in Coconut source)
def testProperties(name: TestName, props: _coconut.typing.Iterable[(_coconut.typing.Tuple[str, T.Any])]) -> TestTree:  #238 (line in Coconut source)
    """
    testProperties :: TestName -> [(String, Property)] -> TestTree
    -- testProperties("Lists", allProperties(module)), for example
    """  #242 (line in Coconut source)
    return _coconut_tail_call_of(testGroup)(name, [testProperty(title, prop) for title, prop in props])  #243 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(testProperties)  #238 (line in Coconut source)


__all__ = [  #246 (line in Coconut source)
    "testProperty",  #247 (line in Coconut source)
    "testProperties",  #248 (line in Coconut source)
    "QuickCheckTests",  #249 (line in Coconut source)
    "QuickCheckReplay",  #250 (line in Coconut source)
    "QuickCheckReplayNone",  #251 (line in Coconut source)
    "QuickCheckReplayLegacy",  #252 (line in Coconut source)
    "ReplayCase",  #253 (line in Coconut source)
    "QuickCheckShowReplay",  #254 (line in Coconut source)
    "QuickCheckMaxSize",  #255 (line in Coconut source)
    "QuickCheckMaxRatio",  #256 (line in Coconut source)
    "QuickCheckVerbose",  #257 (line in Coconut source)
    "QuickCheckMaxShrinks",  #258 (line in Coconut source)
    "QC",  #259 (line in Coconut source)
    "optionSetToArgs"]  #260 (line in Coconut source)
__all__.extend(_QC.__all__)  # NOQA (re-exported; pyright reads this form)  #262 (line in Coconut source)
