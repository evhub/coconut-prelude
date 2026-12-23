#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x8084a94b

# Compiled with Coconut version 3.4.0-post_dev36
# This file was compiled from ../../../prelude-source/Test/Tasty/Hedgehog.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Test.Tasty.Hedgehog: Hedgehog's properties as tests for tasty (the
tasty-hedgehog package).

    @property
    async def prop_reverse():
        xs = await forAll(Gen.list(Range.linear(0, 100), Gen.alpha))
        return reverse(reverse(xs)) === xs

    main = defaultMain(testProperty("reverse", prop_reverse))

An option such as --hedgehog-tests takes the place of what a property has with
withTests and the like.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev36', '39', True)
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



if TYPE_CHECKING:  #16 (line in Coconut source)
    import typing as T  #16 (line in Coconut source)
else:  #16 (line in Coconut source)
    try:  #16 (line in Coconut source)
        T = _coconut.typing  #16 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #16 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #16 (line in Coconut source)

from prelude.base.classes import fmap  #18 (line in Coconut source)
from prelude.base.io import IO  #19 (line in Coconut source)
from prelude.base.io import unIO  #19 (line in Coconut source)
from prelude.base.types import Just  #20 (line in Coconut source)
from prelude.base.types import Maybe  #20 (line in Coconut source)
from prelude.base.types import maybe  #20 (line in Coconut source)
from prelude.base.types import nothing  #20 (line in Coconut source)
from prelude.Hedgehog.Internal.Property import Group  #21 (line in Coconut source)
from prelude.Hedgehog.Internal.Property import Property  #21 (line in Coconut source)
from prelude.Hedgehog.Internal.Property import PropertyName  #21 (line in Coconut source)
from prelude.Hedgehog.Internal.Property import Skip  #21 (line in Coconut source)
from prelude.Hedgehog.Internal.Property import SkipToShrink  #21 (line in Coconut source)
from prelude.Hedgehog.Internal.Property import skipCompress  #21 (line in Coconut source)
from prelude.Hedgehog.Internal.Property import skipDecompress  #21 (line in Coconut source)
from prelude.Hedgehog.Internal.Property import withDiscards  #21 (line in Coconut source)
from prelude.Hedgehog.Internal.Property import withRetries  #21 (line in Coconut source)
from prelude.Hedgehog.Internal.Property import withShrinks  #21 (line in Coconut source)
from prelude.Hedgehog.Internal.Property import withSkip  #21 (line in Coconut source)
from prelude.Hedgehog.Internal.Property import withTests  #21 (line in Coconut source)
from prelude.Hedgehog.Internal.Report import Failed  #34 (line in Coconut source)
from prelude.Hedgehog.Internal.Report import GaveUp  #34 (line in Coconut source)
from prelude.Hedgehog.Internal.Report import OK  #34 (line in Coconut source)
from prelude.Hedgehog.Internal.Report import Progress as HedgehogProgress  #34 (line in Coconut source)
from prelude.Hedgehog.Internal.Report import Report  #34 (line in Coconut source)
from prelude.Hedgehog.Internal.Report import Result as HedgehogResult  #34 (line in Coconut source)
from prelude.Hedgehog.Internal.Report import Running  #34 (line in Coconut source)
from prelude.Hedgehog.Internal.Report import paintNothing  #34 (line in Coconut source)
from prelude.Hedgehog.Internal.Report import renderResult  #34 (line in Coconut source)
from prelude.Hedgehog.Internal.Runner import checkReport  #38 (line in Coconut source)
from prelude.Hedgehog.Internal.Seed import Seed  #39 (line in Coconut source)
from prelude.Hedgehog.Internal.Seed import random  #39 (line in Coconut source)
from prelude.Test.Tasty.Core import testGroup  #40 (line in Coconut source)
from prelude.Test.Tasty.Options import IsOption  #41 (line in Coconut source)
from prelude.Test.Tasty.Options import Option  #41 (line in Coconut source)
from prelude.Test.Tasty.Options import OptionSet  #41 (line in Coconut source)
from prelude.Test.Tasty.Options import lookupOption  #41 (line in Coconut source)
from prelude.Test.Tasty.Options import safeRead  #41 (line in Coconut source)
from prelude.Test.Tasty.Options import safeReadBool  #41 (line in Coconut source)
from prelude.Test.Tasty.Providers import IsTest  #42 (line in Coconut source)
from prelude.Test.Tasty.Providers import Progress  #42 (line in Coconut source)
from prelude.Test.Tasty.Providers import Result  #42 (line in Coconut source)
from prelude.Test.Tasty.Providers import TestName  #42 (line in Coconut source)
from prelude.Test.Tasty.Providers import TestTree  #42 (line in Coconut source)
from prelude.Test.Tasty.Providers import singleTest  #42 (line in Coconut source)
from prelude.Test.Tasty.Providers import testFailed  #42 (line in Coconut source)
from prelude.Test.Tasty.Providers import testPassed  #42 (line in Coconut source)


@_coconut_tco  #47 (line in Coconut source)
def _number(tp: T.Any, text: str) -> Maybe[T.Any]:  #47 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(_coconut_base_compose(Just, (tp, 0, False)), safeRead(int, text.replace("_", "")))  #47 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_number)  #47 (line in Coconut source)


class HedgehogReplay(_coconut.typing.NamedTuple("HedgehogReplay", [("replay", 'Maybe[(_coconut.typing.Tuple[Skip, Seed])]')]), IsOption):  #50 (line in Coconut source)
    """
    newtype HedgehogReplay = HedgehogReplay (Maybe (Skip, Seed))
    -- what a failure's report gives: "12:aB2 Seed 123 456"
    """  #54 (line in Coconut source)
    __slots__ = ()  #50 (line in Coconut source)
    _coconut_is_data = True  #50 (line in Coconut source)
    __match_args__ = ('replay',)  #50 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #50 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #50 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #50 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #50 (line in Coconut source)
    def __eq__(self, other):  #50 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #50 (line in Coconut source)
    def __hash__(self):  #50 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #50 (line in Coconut source)
    if not TYPE_CHECKING:  #50 (line in Coconut source)
        replay: Maybe[(_coconut.typing.Tuple[Skip, Seed])]  #50 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #50 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #50 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #50 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #50 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #50 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (replay,) = _coconut.data_field_getters(1)  #50 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #50 (line in Coconut source)
    __optionName__ = "hedgehog-replay"  #55 (line in Coconut source)
    __optionHelp__ = "Replay token to use for replaying a previous test run"  #56 (line in Coconut source)

    @staticmethod  #58 (line in Coconut source)
    def __defaultValue__() -> HedgehogReplay:  #59 (line in Coconut source)
        return HedgehogReplay(nothing)  #59 (line in Coconut source)


    @staticmethod  #61 (line in Coconut source)
    @_coconut_tco  #62 (line in Coconut source)
    def __parseValue__(text: str) -> Maybe[HedgehogReplay]:  #62 (line in Coconut source)
        _coconut_match_to_0 = text.split()  #63 (line in Coconut source)
        _coconut_match_check_0 = False  #63 (line in Coconut source)
        if TYPE_CHECKING:  #63 (line in Coconut source)
            _coconut_match_set_name_skip = _coconut_sentinel  #63 (line in Coconut source)
            _coconut_match_set_name_value = _coconut_sentinel  #63 (line in Coconut source)
            _coconut_match_set_name_gamma = _coconut_sentinel  #63 (line in Coconut source)
            skip = _coconut_sentinel  #63 (line in Coconut source)
            value = _coconut_sentinel  #63 (line in Coconut source)
            gamma = _coconut_sentinel  #63 (line in Coconut source)
        if ((_coconut.isinstance(_coconut_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_match_to_0, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_to_0) == 4) and (_coconut_match_to_0[1] == "Seed"):  #63 (line in Coconut source)
            _coconut_match_set_name_skip = _coconut_match_to_0[0]  #63 (line in Coconut source)
            _coconut_match_set_name_value = _coconut_match_to_0[2]  #63 (line in Coconut source)
            _coconut_match_set_name_gamma = _coconut_match_to_0[3]  #63 (line in Coconut source)
            _coconut_match_check_0 = True  #63 (line in Coconut source)
        if _coconut_match_check_0:  #63 (line in Coconut source)
            skip = _coconut_match_set_name_skip  #63 (line in Coconut source)
            value = _coconut_match_set_name_value  #63 (line in Coconut source)
            gamma = _coconut_match_set_name_gamma  #63 (line in Coconut source)
        if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_match_to_0, _coconut.str_like_types)):  #63 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'match [skip, "Seed", value, gamma] in text.split():\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #63 (line in Coconut source)
        if _coconut_match_check_0:  #63 (line in Coconut source)
            if value.isdigit() and gamma.isdigit():  #64 (line in Coconut source)
                return _coconut_tail_call_of((fmap))(  #65 (line in Coconut source)
                    lambda found: HedgehogReplay(Just((found, Seed(int(value), int(gamma))))),  #66 (line in Coconut source)
                    skipDecompress(skip))  #65 (line in Coconut source)
        return nothing  #68 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('replay',))  #68 (line in Coconut source)

class HedgehogShowReplay(_coconut.typing.NamedTuple("HedgehogShowReplay", [("isShowing", 'bool')]), IsOption):  #71 (line in Coconut source)
    """
    newtype HedgehogShowReplay = HedgehogShowReplay Bool
    """  #74 (line in Coconut source)
    __slots__ = ()  #71 (line in Coconut source)
    _coconut_is_data = True  #71 (line in Coconut source)
    __match_args__ = ('isShowing',)  #71 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #71 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #71 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #71 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #71 (line in Coconut source)
    def __eq__(self, other):  #71 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #71 (line in Coconut source)
    def __hash__(self):  #71 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #71 (line in Coconut source)
    if not TYPE_CHECKING:  #71 (line in Coconut source)
        isShowing: bool  #71 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #71 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #71 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #71 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #71 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #71 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (isShowing,) = _coconut.data_field_getters(1)  #71 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #71 (line in Coconut source)
    __optionName__ = "hedgehog-show-replay"  #75 (line in Coconut source)
    __optionHelp__ = "Show a replay token for replaying tests"  #76 (line in Coconut source)

    @staticmethod  #78 (line in Coconut source)
    def __defaultValue__() -> HedgehogShowReplay:  #79 (line in Coconut source)
        return HedgehogShowReplay(True)  #79 (line in Coconut source)


    @staticmethod  #81 (line in Coconut source)
    @_coconut_tco  #82 (line in Coconut source)
    def __parseValue__(text: str) -> Maybe[HedgehogShowReplay]:  #82 (line in Coconut source)
        return _coconut_tail_call_of((fmap))(HedgehogShowReplay, safeReadBool(text))  #82 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('isShowing',))  #82 (line in Coconut source)

class HedgehogTestLimit(_coconut.typing.NamedTuple("HedgehogTestLimit", [("limit", 'Maybe[int]')]), IsOption):  #85 (line in Coconut source)
    """
    newtype HedgehogTestLimit = HedgehogTestLimit (Maybe TestLimit)
    """  #88 (line in Coconut source)
    __slots__ = ()  #85 (line in Coconut source)
    _coconut_is_data = True  #85 (line in Coconut source)
    __match_args__ = ('limit',)  #85 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #85 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #85 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #85 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #85 (line in Coconut source)
    def __eq__(self, other):  #85 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #85 (line in Coconut source)
    def __hash__(self):  #85 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #85 (line in Coconut source)
    if not TYPE_CHECKING:  #85 (line in Coconut source)
        limit: Maybe[int]  #85 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #85 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #85 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #85 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #85 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #85 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (limit,) = _coconut.data_field_getters(1)  #85 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #85 (line in Coconut source)
    __optionName__ = "hedgehog-tests"  #89 (line in Coconut source)
    __optionHelp__ = "Number of successful test cases required before Hedgehog will pass a test"  #90 (line in Coconut source)

    @staticmethod  #92 (line in Coconut source)
    def __defaultValue__() -> HedgehogTestLimit:  #93 (line in Coconut source)
        return HedgehogTestLimit(nothing)  #93 (line in Coconut source)


    @staticmethod  #95 (line in Coconut source)
    @_coconut_tco  #96 (line in Coconut source)
    def __parseValue__(text: str) -> Maybe[HedgehogTestLimit]:  #96 (line in Coconut source)
        return _coconut_tail_call_of(_number)(HedgehogTestLimit, text)  #96 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('limit',))  #96 (line in Coconut source)

class HedgehogDiscardLimit(_coconut.typing.NamedTuple("HedgehogDiscardLimit", [("limit", 'Maybe[int]')]), IsOption):  #99 (line in Coconut source)
    """
    newtype HedgehogDiscardLimit = HedgehogDiscardLimit (Maybe DiscardLimit)
    """  #102 (line in Coconut source)
    __slots__ = ()  #99 (line in Coconut source)
    _coconut_is_data = True  #99 (line in Coconut source)
    __match_args__ = ('limit',)  #99 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #99 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #99 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #99 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #99 (line in Coconut source)
    def __eq__(self, other):  #99 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #99 (line in Coconut source)
    def __hash__(self):  #99 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #99 (line in Coconut source)
    if not TYPE_CHECKING:  #99 (line in Coconut source)
        limit: Maybe[int]  #99 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #99 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #99 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #99 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #99 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #99 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (limit,) = _coconut.data_field_getters(1)  #99 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #99 (line in Coconut source)
    __optionName__ = "hedgehog-discards"  #103 (line in Coconut source)
    __optionHelp__ = "Number of discarded cases allowed before Hedgehog will fail a test"  #104 (line in Coconut source)

    @staticmethod  #106 (line in Coconut source)
    def __defaultValue__() -> HedgehogDiscardLimit:  #107 (line in Coconut source)
        return HedgehogDiscardLimit(nothing)  #107 (line in Coconut source)


    @staticmethod  #109 (line in Coconut source)
    @_coconut_tco  #110 (line in Coconut source)
    def __parseValue__(text: str) -> Maybe[HedgehogDiscardLimit]:  #110 (line in Coconut source)
        return _coconut_tail_call_of(_number)(HedgehogDiscardLimit, text)  #110 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('limit',))  #110 (line in Coconut source)

class HedgehogShrinkLimit(_coconut.typing.NamedTuple("HedgehogShrinkLimit", [("limit", 'Maybe[int]')]), IsOption):  #113 (line in Coconut source)
    """
    newtype HedgehogShrinkLimit = HedgehogShrinkLimit (Maybe ShrinkLimit)
    """  #116 (line in Coconut source)
    __slots__ = ()  #113 (line in Coconut source)
    _coconut_is_data = True  #113 (line in Coconut source)
    __match_args__ = ('limit',)  #113 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #113 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #113 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #113 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #113 (line in Coconut source)
    def __eq__(self, other):  #113 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #113 (line in Coconut source)
    def __hash__(self):  #113 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #113 (line in Coconut source)
    if not TYPE_CHECKING:  #113 (line in Coconut source)
        limit: Maybe[int]  #113 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #113 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #113 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #113 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #113 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #113 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (limit,) = _coconut.data_field_getters(1)  #113 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #113 (line in Coconut source)
    __optionName__ = "hedgehog-shrinks"  #117 (line in Coconut source)
    __optionHelp__ = "Number of shrinks allowed before Hedgehog will fail a test"  #118 (line in Coconut source)

    @staticmethod  #120 (line in Coconut source)
    def __defaultValue__() -> HedgehogShrinkLimit:  #121 (line in Coconut source)
        return HedgehogShrinkLimit(nothing)  #121 (line in Coconut source)


    @staticmethod  #123 (line in Coconut source)
    @_coconut_tco  #124 (line in Coconut source)
    def __parseValue__(text: str) -> Maybe[HedgehogShrinkLimit]:  #124 (line in Coconut source)
        return _coconut_tail_call_of(_number)(HedgehogShrinkLimit, text)  #124 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('limit',))  #124 (line in Coconut source)

class HedgehogShrinkRetries(_coconut.typing.NamedTuple("HedgehogShrinkRetries", [("limit", 'Maybe[int]')]), IsOption):  #127 (line in Coconut source)
    """
    newtype HedgehogShrinkRetries = HedgehogShrinkRetries (Maybe ShrinkRetries)
    """  #130 (line in Coconut source)
    __slots__ = ()  #127 (line in Coconut source)
    _coconut_is_data = True  #127 (line in Coconut source)
    __match_args__ = ('limit',)  #127 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #127 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #127 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #127 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #127 (line in Coconut source)
    def __eq__(self, other):  #127 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #127 (line in Coconut source)
    def __hash__(self):  #127 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #127 (line in Coconut source)
    if not TYPE_CHECKING:  #127 (line in Coconut source)
        limit: Maybe[int]  #127 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #127 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #127 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #127 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #127 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #127 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (limit,) = _coconut.data_field_getters(1)  #127 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #127 (line in Coconut source)
    __optionName__ = "hedgehog-retries"  #131 (line in Coconut source)
    __optionHelp__ = "Number of times to re-run a test during shrinking"  #132 (line in Coconut source)

    @staticmethod  #134 (line in Coconut source)
    def __defaultValue__() -> HedgehogShrinkRetries:  #135 (line in Coconut source)
        return HedgehogShrinkRetries(nothing)  #135 (line in Coconut source)


    @staticmethod  #137 (line in Coconut source)
    @_coconut_tco  #138 (line in Coconut source)
    def __parseValue__(text: str) -> Maybe[HedgehogShrinkRetries]:  #138 (line in Coconut source)
        return _coconut_tail_call_of(_number)(HedgehogShrinkRetries, text)  #138 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('limit',))  #138 (line in Coconut source)

_limits = (  #141 (line in Coconut source)
    (withTests, HedgehogTestLimit),  #142 (line in Coconut source)
    (withDiscards, HedgehogDiscardLimit),  #143 (line in Coconut source)
    (withShrinks, HedgehogShrinkLimit),  #144 (line in Coconut source)
    (withRetries, HedgehogShrinkRetries))  #145 (line in Coconut source)


def _configured(options: OptionSet, prop: Property) -> Property:  #149 (line in Coconut source)
    if TYPE_CHECKING:  #150 (line in Coconut source)
        _coconut_lambda_0 = (lambda acc, _coconut_lambda_arg_1: ([(maybe(acc, _coconut_complex_partial(with_limit, {1: acc}, 2, ()), lookupOption(option, options).limit)) for [with_limit, option] in ((_coconut_lambda_arg_1,) if _coconut.isinstance(_coconut_lambda_arg_1, _coconut.abc.Iterable) else ())][0]))  #151 (line in Coconut source)
    else:  #150 (line in Coconut source)
        @_coconut_tco  #150 (line in Coconut source)
        @_coconut_match_params('2 acc, _coconut_match_arg_1')  #150 (line in Coconut source)
        def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #150 (line in Coconut source)
            _coconut_match_check_1 = False  #150 (line in Coconut source)
            if TYPE_CHECKING:  #150 (line in Coconut source)
                _coconut_match_set_name_acc = _coconut_sentinel  #150 (line in Coconut source)
                _coconut_match_set_name_with_limit = _coconut_sentinel  #150 (line in Coconut source)
                _coconut_match_set_name_option = _coconut_sentinel  #150 (line in Coconut source)
                acc = _coconut_sentinel  #150 (line in Coconut source)
                with_limit = _coconut_sentinel  #150 (line in Coconut source)
                option = _coconut_sentinel  #150 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #150 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #150 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("acc" not in _coconut_match_kwargs):  #150 (line in Coconut source)
                _coconut_match_set_name_acc = _coconut_match_args[0]  #150 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[1]  #150 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list) or _coconut.isinstance(_coconut_match_temp_0, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_0) == 2):  #150 (line in Coconut source)
                    _coconut_match_set_name_with_limit = _coconut_match_temp_0[0]  #150 (line in Coconut source)
                    _coconut_match_set_name_option = _coconut_match_temp_0[1]  #150 (line in Coconut source)
                    if not _coconut_match_kwargs:  #150 (line in Coconut source)
                        _coconut_match_check_1 = True  #150 (line in Coconut source)
            if _coconut_match_check_1:  #150 (line in Coconut source)
                acc = _coconut_match_set_name_acc  #150 (line in Coconut source)
                with_limit = _coconut_match_set_name_with_limit  #150 (line in Coconut source)
                option = _coconut_match_set_name_option  #150 (line in Coconut source)
            if _coconut_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_0, _coconut.str_like_types)):  #150 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'(def (acc, (with_limit, option)) => maybe(acc, with_limit$(?, acc), lookupOption(option, options).limit)),\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #150 (line in Coconut source)
            if _coconut_match_check_1 is False:  #150 (line in Coconut source)
                raise _coconut_FunctionMatchError('(def (acc, (with_limit, option)) => maybe(acc, with_limit$(?, acc), lookupOption(option, options).limit)),', _coconut_match_args, _coconut_match_kwargs)  #150 (line in Coconut source)
            return _coconut_tail_call_of(maybe)(acc, _coconut_complex_partial(with_limit, {1: acc}, 2, ()), lookupOption(option, options).limit)  #151 (line in Coconut source)

    return reduce(  #150 (line in Coconut source)
        (((lambda acc, _coconut_lambda_arg_1: ([(maybe(acc, _coconut_complex_partial(with_limit, {1: acc}, 2, ()), lookupOption(option, options).limit)) for [with_limit, option] in ((_coconut_lambda_arg_1,) if _coconut.isinstance(_coconut_lambda_arg_1, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_0)),  #151 (line in Coconut source)
        _limits,  #152 (line in Coconut source)
        prop)  #153 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_configured)  #149 (line in Coconut source)


if TYPE_CHECKING:  #157 (line in Coconut source)
    @_coconut_tco  #157 (line in Coconut source)
    def _outcome(name: TestName, show_replay: bool, report: Report[HedgehogResult], result: HedgehogResult) -> Result:  #157 (line in Coconut source)
        """A test's result, from Hedgehog's."""  #157 (line in Coconut source)

        _coconut_case_fields_0 = _coconut_match_fields(None, OK, 'OK', 0)  # type: _coconut_matched_fields  #160 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, GaveUp, 'GaveUp', 0)  # type: _coconut_matched_fields  #161 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, Failed, 'Failed', 1)  # type: _coconut_matched_fields  #162 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(OK, _coconut.typing.cast(OK, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #160 (line in Coconut source)
        if _coconut.is_instance(result, _coconut_case_instance_0):  #160 (line in Coconut source)
            return testPassed(_without_icon(report))  #160 (line in Coconut source)
        _coconut_case_instance_1 = _coconut.instance_of(GaveUp, _coconut.typing.cast(GaveUp, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #161 (line in Coconut source)
        if _coconut.is_instance(result, _coconut_case_instance_1):  #161 (line in Coconut source)
            return testFailed(renderResult(paintNothing, name, report))  #161 (line in Coconut source)
        if _coconut.isinstance(result, Failed):  #162 (line in Coconut source)
            failed = _coconut.fields_of(Failed)(result)[0]  #162 (line in Coconut source)
            _coconut_where_skip_0 = skipCompress(SkipToShrink(report.reportTests, report.reportDiscards, failed.failureShrinkPath))  #165 (line in Coconut source)
            _coconut_where_seed_0 = f"Seed {report.reportSeed.seedValue} {report.reportSeed.seedGamma}"  #166 (line in Coconut source)
            _coconut_where_replay_0 = (  #167 (line in Coconut source)
                f"\nUse '--pattern \"{name}\" --hedgehog-replay \"{_coconut_where_skip_0} {_coconut_where_seed_0}\"' to reproduce from the command-line.")  #168 (line in Coconut source)


            return testFailed(  #162 (line in Coconut source)
                renderResult(paintNothing, name, report) + (_coconut_where_replay_0 if show_replay else ""))  #163 (line in Coconut source)

        raise _coconut.NotImplementedError  #157 (line in Coconut source)
    def _coconut_case_def_exhaustiveness_check_0_0(name: TestName, show_replay: bool, report: Report[HedgehogResult], result: HedgehogResult) -> None:  #157 (line in Coconut source)
        if _coconut.isinstance(result, _coconut.unhandled_data_type(OK, 0)[0] or OK) or _coconut.isinstance(result, _coconut.unhandled_data_type(GaveUp, 0)[0] or GaveUp) or _coconut.isinstance(result, _coconut.unhandled_data_type(Failed, 1)[0] or Failed):  #157 (line in Coconut source)
            pass  #157 (line in Coconut source)
        else:  #157 (line in Coconut source)
            _coconut.match_must_be_total(result)  #157 (line in Coconut source)

else:  #157 (line in Coconut source)
    @_coconut_tco  #157 (line in Coconut source)
    @_coconut_match_params('4 name, show_replay, report, result', {"name": 'TestName', "show_replay": 'bool', "report": 'Report[HedgehogResult]', "result": 'HedgehogResult', "return": 'Result'})  #158 (line in Coconut source)
    def _outcome(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #157 (line in Coconut source)
        """A test's result, from Hedgehog's."""  #157 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #157 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #157 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #157 (line in Coconut source)
        if not _coconut_match_check_2:  #160 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("report" not in _coconut_match_kwargs):  #160 (line in Coconut source)
                _coconut_match_set_name_report = _coconut_match_args[2]  #160 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[3]  #160 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_1, OK):  #160 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_fields(_coconut_match_temp_1, OK, 'OK', 0)  # type: _coconut_matched_fields  #160 (line in Coconut source)
                    if _coconut_match_temp_2 is not None:  #160 (line in Coconut source)
                        if not _coconut_match_kwargs:  #160 (line in Coconut source)
                            _coconut_match_check_2 = True  #160 (line in Coconut source)
            if _coconut_match_check_2:  #160 (line in Coconut source)
                report = _coconut_match_set_name_report  #160 (line in Coconut source)

                return _coconut_tail_call_of(testPassed)(_without_icon(report))  #160 (line in Coconut source)

        if not _coconut_match_check_2:  #161 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("name" not in _coconut_match_kwargs) and ("report" not in _coconut_match_kwargs):  #161 (line in Coconut source)
                _coconut_match_set_name_name = _coconut_match_args[0]  #161 (line in Coconut source)
                _coconut_match_set_name_report = _coconut_match_args[2]  #161 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[3]  #161 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_3, GaveUp):  #161 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_fields(_coconut_match_temp_3, GaveUp, 'GaveUp', 0)  # type: _coconut_matched_fields  #161 (line in Coconut source)
                    if _coconut_match_temp_4 is not None:  #161 (line in Coconut source)
                        if not _coconut_match_kwargs:  #161 (line in Coconut source)
                            _coconut_match_check_2 = True  #161 (line in Coconut source)
            if _coconut_match_check_2:  #161 (line in Coconut source)
                name = _coconut_match_set_name_name  #161 (line in Coconut source)
                report = _coconut_match_set_name_report  #161 (line in Coconut source)

                return _coconut_tail_call_of(testFailed)(renderResult(paintNothing, name, report))  #161 (line in Coconut source)

        if not _coconut_match_check_2:  #162 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("name" not in _coconut_match_kwargs) and ("show_replay" not in _coconut_match_kwargs) and ("report" not in _coconut_match_kwargs):  #162 (line in Coconut source)
                _coconut_match_set_name_name = _coconut_match_args[0]  #162 (line in Coconut source)
                _coconut_match_set_name_show_replay = _coconut_match_args[1]  #162 (line in Coconut source)
                _coconut_match_set_name_report = _coconut_match_args[2]  #162 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[3]  #162 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_5, Failed):  #162 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_fields(_coconut_match_temp_5, Failed, 'Failed', 1)  # type: _coconut_matched_fields  #162 (line in Coconut source)
                    if _coconut_match_temp_6 is not None:  #162 (line in Coconut source)
                        _coconut_match_set_name_failed = _coconut_match_temp_6[0]  #162 (line in Coconut source)
                        if not _coconut_match_kwargs:  #162 (line in Coconut source)
                            _coconut_match_check_2 = True  #162 (line in Coconut source)
            if _coconut_match_check_2:  #162 (line in Coconut source)
                name = _coconut_match_set_name_name  #162 (line in Coconut source)
                show_replay = _coconut_match_set_name_show_replay  #162 (line in Coconut source)
                report = _coconut_match_set_name_report  #162 (line in Coconut source)
                failed = _coconut_match_set_name_failed  #162 (line in Coconut source)

                _coconut_where_skip_0 = skipCompress(SkipToShrink(report.reportTests, report.reportDiscards, failed.failureShrinkPath))  #165 (line in Coconut source)
                _coconut_where_seed_0 = f"Seed {report.reportSeed.seedValue} {report.reportSeed.seedGamma}"  #166 (line in Coconut source)
                _coconut_where_replay_0 = (f"\nUse '--pattern \"{name}\" --hedgehog-replay \"{_coconut_where_skip_0} {_coconut_where_seed_0}\"' to reproduce from the command-line.")  #168 (line in Coconut source)


                return _coconut_tail_call_of(testFailed)(  #162 (line in Coconut source)
                    renderResult(paintNothing, name, report) + (_coconut_where_replay_0 if show_replay else ""))  #163 (line in Coconut source)


        if _coconut_match_check_2 is False:  #157 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _outcome:', _coconut_match_args, _coconut_match_kwargs)  #157 (line in Coconut source)




@_coconut_tco  #165 (line in Coconut source)
def _without_icon(report: Report[HedgehogResult]) -> str:  #172 (line in Coconut source)
    return _coconut_tail_call_of(renderResult(paintNothing, "", report).replace("✓ ", "", 1).strip)()  #173 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_without_icon)  #172 (line in Coconut source)


if TYPE_CHECKING:  #176 (line in Coconut source)
    @_coconut_tco  #176 (line in Coconut source)
    def _progress(limit: int, report: Report[HedgehogProgress], status: HedgehogProgress) -> Progress:  #176 (line in Coconut source)

        _coconut_case_fields_3 = _coconut_match_fields(None, Running, 'Running', 0)  # type: _coconut_matched_fields  #178 (line in Coconut source)
        _coconut_case_instance_2 = _coconut.instance_of(Running, _coconut.typing.cast(Running, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #178 (line in Coconut source)
        if _coconut.is_instance(status, _coconut_case_instance_2):  #178 (line in Coconut source)
            return Progress("", report.reportTests / max(limit, 1))  #178 (line in Coconut source)
        return Progress(f"Shrinking ({status.failure.failureShrinks})", 0.0)  #179 (line in Coconut source)


else:  #176 (line in Coconut source)
    @_coconut_tco  #176 (line in Coconut source)
    @_coconut_match_params('0 limit, report, status', {"limit": 'int', "report": 'Report[HedgehogProgress]', "status": 'HedgehogProgress', "return": 'Progress'})  #177 (line in Coconut source)
    def _progress(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #176 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #176 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #176 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #176 (line in Coconut source)
        if not _coconut_match_check_3:  #178 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("limit" not in _coconut_match_kwargs) and ("report" not in _coconut_match_kwargs):  #178 (line in Coconut source)
                _coconut_match_set_name_limit = _coconut_match_args[0]  #178 (line in Coconut source)
                _coconut_match_set_name_report = _coconut_match_args[1]  #178 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[2]  #178 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_7, Running):  #178 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_fields(_coconut_match_temp_7, Running, 'Running', 0)  # type: _coconut_matched_fields  #178 (line in Coconut source)
                    if _coconut_match_temp_8 is not None:  #178 (line in Coconut source)
                        if not _coconut_match_kwargs:  #178 (line in Coconut source)
                            _coconut_match_check_3 = True  #178 (line in Coconut source)
            if _coconut_match_check_3:  #178 (line in Coconut source)
                limit = _coconut_match_set_name_limit  #178 (line in Coconut source)
                report = _coconut_match_set_name_report  #178 (line in Coconut source)

                return _coconut_tail_call_of(Progress)("", report.reportTests / max(limit, 1))  #178 (line in Coconut source)

        if not _coconut_match_check_3:  #179 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("status" in _coconut_match_kwargs)):  #179 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("status")  #179 (line in Coconut source)
                _coconut_match_set_name_status = _coconut_match_temp_9  #179 (line in Coconut source)
                if not _coconut_match_kwargs:  #179 (line in Coconut source)
                    _coconut_match_check_3 = True  #179 (line in Coconut source)
            if _coconut_match_check_3:  #179 (line in Coconut source)
                status = _coconut_match_set_name_status  #179 (line in Coconut source)

                return _coconut_tail_call_of(Progress)(f"Shrinking ({status.failure.failureShrinks})", 0.0)  #179 (line in Coconut source)



        if _coconut_match_check_3 is False:  #176 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _progress:', _coconut_match_args, _coconut_match_kwargs)  #176 (line in Coconut source)




class HP(_coconut.typing.NamedTuple("HP", [("name", 'TestName'), ("prop", 'Property')]), IsTest):  #182 (line in Coconut source)
    """
    data HP = HP PropertyName Property
    """  #185 (line in Coconut source)
    __slots__ = ()  #182 (line in Coconut source)
    _coconut_is_data = True  #182 (line in Coconut source)
    __match_args__ = ('name', 'prop')  #182 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #182 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #182 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #182 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #182 (line in Coconut source)
    def __eq__(self, other):  #182 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #182 (line in Coconut source)
    def __hash__(self):  #182 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #182 (line in Coconut source)
    if not TYPE_CHECKING:  #182 (line in Coconut source)
        name: TestName  #182 (line in Coconut source)
        prop: Property  #182 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #182 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #182 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #182 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #182 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #182 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (name, prop,) = _coconut.data_field_getters(2)  #182 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #182 (line in Coconut source)
    __testOptions__ = [  #186 (line in Coconut source)
        Option(HedgehogReplay),  #187 (line in Coconut source)
        Option(HedgehogShowReplay),  #188 (line in Coconut source)
        Option(HedgehogTestLimit),  #189 (line in Coconut source)
        Option(HedgehogDiscardLimit),  #190 (line in Coconut source)
        Option(HedgehogShrinkLimit),  #191 (line in Coconut source)
        Option(HedgehogShrinkRetries)]  #192 (line in Coconut source)

    @_coconut_tco  #195 (line in Coconut source)
    def __run__(self, options: OptionSet, report: _coconut.typing.Callable[[Progress], IO[T.Any]]) -> IO[Result]:  #195 (line in Coconut source)
        prop = _configured(options, self.prop)  #196 (line in Coconut source)
        limit = prop.propertyConfig.propertyTerminationCriteria.tests  #197 (line in Coconut source)
        replay = lookupOption(HedgehogReplay, options).replay  #198 (line in Coconut source)
        replayed = maybe(prop, (lambda found: withSkip(found[0], prop)), replay)  #199 (line in Coconut source)
        return _coconut_tail_call_of(maybe(random, (lambda found: IO.__pure__(found[1])), replay).__bind__(lambda seed: checkReport(  #200 (line in Coconut source)
            replayed.propertyConfig, 0, seed, replayed.propertyTest,  #201 (line in Coconut source)
            lambda progress: (const(None))(unIO(report(_progress(limit, progress, progress.reportStatus))))  #202 (line in Coconut source)
            )).__fmap__)(  #203 (line in Coconut source)
            lambda found: _outcome(  #204 (line in Coconut source)
                self.name, lookupOption(HedgehogShowReplay, options).isShowing, found, found.reportStatus))  #205 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('name', 'prop'))  #200 (line in Coconut source)

@_coconut_tco  #210 (line in Coconut source)
def testProperty(name: TestName, prop: Property) -> TestTree:  #210 (line in Coconut source)
    """
    testProperty :: TestName -> Property -> TestTree
    """  #213 (line in Coconut source)
    return _coconut_tail_call_of(singleTest)(name, HP(name, prop))  #214 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(testProperty)  #210 (line in Coconut source)


@_coconut_tco  #217 (line in Coconut source)
def testPropertyNamed(name: TestName, prop_name: PropertyName, prop: Property) -> TestTree:  #217 (line in Coconut source)
    """
    testPropertyNamed :: TestName -> PropertyName -> Property -> TestTree
    -- prop_name is what the property is called in the program, which a
    --  failure's report gives as how to run it again
    """  #222 (line in Coconut source)
    return _coconut_tail_call_of(singleTest)(name, HP(prop_name, prop))  #223 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(testPropertyNamed)  #217 (line in Coconut source)


@_coconut_tco  #226 (line in Coconut source)
def fromGroup(group: Group) -> TestTree:  #226 (line in Coconut source)
    """
    fromGroup :: Group -> TestTree
    -- fromGroup(discover()), for example
    """  #230 (line in Coconut source)
    return _coconut_tail_call_of(testGroup)(group.groupName, [testProperty(name, prop) for name, prop in group.groupProperties])  #231 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromGroup)  #226 (line in Coconut source)


__all__ = [  #234 (line in Coconut source)
    "testProperty",  #235 (line in Coconut source)
    "testPropertyNamed",  #236 (line in Coconut source)
    "fromGroup",  #237 (line in Coconut source)
    "HedgehogReplay",  #238 (line in Coconut source)
    "HedgehogShowReplay",  #239 (line in Coconut source)
    "HedgehogTestLimit",  #240 (line in Coconut source)
    "HedgehogDiscardLimit",  #241 (line in Coconut source)
    "HedgehogShrinkLimit",  #242 (line in Coconut source)
    "HedgehogShrinkRetries",  #243 (line in Coconut source)
    "HP"]  #244 (line in Coconut source)
