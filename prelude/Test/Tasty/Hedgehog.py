#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xaff2f115

# Compiled with Coconut version 3.4.0-post_dev142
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



if TYPE_CHECKING:  #16 (line in Coconut source)
    import typing as T  #16 (line in Coconut source)
else:  #16 (line in Coconut source)
    try:  #16 (line in Coconut source)
        T = _coconut.typing  #16 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #16 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #16 (line in Coconut source)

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
from prelude.Hedgehog.Internal.Runner import checkReport  #45 (line in Coconut source)
from prelude.Hedgehog.Internal.Seed import Seed  #46 (line in Coconut source)
from prelude.Hedgehog.Internal.Seed import random  #46 (line in Coconut source)
from prelude.Test.Tasty.Core import testGroup  #47 (line in Coconut source)
from prelude.Test.Tasty.Options import IsOption  #48 (line in Coconut source)
from prelude.Test.Tasty.Options import Option  #48 (line in Coconut source)
from prelude.Test.Tasty.Options import OptionSet  #48 (line in Coconut source)
from prelude.Test.Tasty.Options import lookupOption  #48 (line in Coconut source)
from prelude.Test.Tasty.Options import safeRead  #48 (line in Coconut source)
from prelude.Test.Tasty.Options import safeReadBool  #48 (line in Coconut source)
from prelude.Test.Tasty.Providers import IsTest  #56 (line in Coconut source)
from prelude.Test.Tasty.Providers import Progress  #56 (line in Coconut source)
from prelude.Test.Tasty.Providers import Result  #56 (line in Coconut source)
from prelude.Test.Tasty.Providers import TestName  #56 (line in Coconut source)
from prelude.Test.Tasty.Providers import TestTree  #56 (line in Coconut source)
from prelude.Test.Tasty.Providers import singleTest  #56 (line in Coconut source)
from prelude.Test.Tasty.Providers import testFailed  #56 (line in Coconut source)
from prelude.Test.Tasty.Providers import testPassed  #56 (line in Coconut source)


@_coconut_tco  #61 (line in Coconut source)
def _number(tp: T.Any, text: str) -> Maybe[T.Any]:  #61 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(_coconut_base_compose(Just, (tp, 0, False)), safeRead(int, text.replace("_", "")))  #62 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_number)  #61 (line in Coconut source)


class HedgehogReplay(_coconut.NamedTuple("HedgehogReplay", [("replay", 'Maybe[(_coconut.typing.Tuple[Skip, Seed])]')]), IsOption):  #66 (line in Coconut source)
    """
    newtype HedgehogReplay = HedgehogReplay (Maybe (Skip, Seed))
    -- what a failure's report gives: "12:aB2 Seed 123 456"
    """  #70 (line in Coconut source)
    __slots__ = ()  #66 (line in Coconut source)
    _coconut_is_data = True  #66 (line in Coconut source)
    __match_args__ = ('replay',)  #66 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #66 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #66 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #66 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #66 (line in Coconut source)
    def __eq__(self, other):  #66 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #66 (line in Coconut source)
    def __hash__(self):  #66 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #66 (line in Coconut source)
    if not TYPE_CHECKING:  #66 (line in Coconut source)
        replay: Maybe[(_coconut.typing.Tuple[Skip, Seed])]  #66 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #66 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #66 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #66 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #66 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #66 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (replay,) = _coconut.data_field_getters(1)  #66 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #66 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #66 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #66 (line in Coconut source)
        __iter_getitem__ = None  #66 (line in Coconut source)
    __optionName__ = "hedgehog-replay"  #71 (line in Coconut source)
    __optionHelp__ = "Replay token to use for replaying a previous test run"  #72 (line in Coconut source)

    @staticmethod  #74 (line in Coconut source)
    def __defaultValue__() -> HedgehogReplay:  #75 (line in Coconut source)
        return HedgehogReplay(nothing)  #75 (line in Coconut source)


    @staticmethod  #77 (line in Coconut source)
    @_coconut_tco  #78 (line in Coconut source)
    def __parseValue__(text: str) -> Maybe[HedgehogReplay]:  #78 (line in Coconut source)
        _coconut_match_to_0 = text.split()  #79 (line in Coconut source)
        _coconut_match_check_0 = False  #79 (line in Coconut source)
        if TYPE_CHECKING:  #79 (line in Coconut source)
            _coconut.must_not_be_text(_coconut.matched_text((_coconut_match_to_0,)))  #79 (line in Coconut source)
            _coconut_match_set_name_skip = _coconut.unmatched  #79 (line in Coconut source)
            _coconut_match_set_name_value = _coconut.unmatched  #79 (line in Coconut source)
            _coconut_match_set_name_gamma = _coconut.unmatched  #79 (line in Coconut source)
            skip = _coconut.unmatched  #79 (line in Coconut source)
            value = _coconut.unmatched  #79 (line in Coconut source)
            gamma = _coconut.unmatched  #79 (line in Coconut source)
        if ((_coconut.isinstance(_coconut_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_match_to_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_to_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_to_0) == 4) and (_coconut_match_to_0[1] == "Seed"):  #79 (line in Coconut source)
            _coconut_match_set_name_skip = _coconut_match_to_0[0]  #79 (line in Coconut source)
            _coconut_match_set_name_value = _coconut_match_to_0[2]  #79 (line in Coconut source)
            _coconut_match_set_name_gamma = _coconut_match_to_0[3]  #79 (line in Coconut source)
            _coconut_match_check_0 = True  #79 (line in Coconut source)
        if _coconut_match_check_0:  #79 (line in Coconut source)
            skip = _coconut_match_set_name_skip  #79 (line in Coconut source)
            value = _coconut_match_set_name_value  #79 (line in Coconut source)
            gamma = _coconut_match_set_name_gamma  #79 (line in Coconut source)
        if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_match_to_0, _coconut.str_like_types)):  #79 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'match [skip, "Seed", value, gamma] in text.split():\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #79 (line in Coconut source)
        if _coconut_match_check_0:  #79 (line in Coconut source)
            if value.isdigit() and gamma.isdigit():  #80 (line in Coconut source)
                return _coconut_tail_call_of((fmap))(  #81 (line in Coconut source)
                    lambda found: HedgehogReplay(Just((found, Seed(int(value), int(gamma))))),  #82 (line in Coconut source)
                    skipDecompress(skip))  #81 (line in Coconut source)
        return nothing  #84 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('replay',))  #84 (line in Coconut source)

class HedgehogShowReplay(_coconut.NamedTuple("HedgehogShowReplay", [("isShowing", 'bool')]), IsOption):  #87 (line in Coconut source)
    """
    newtype HedgehogShowReplay = HedgehogShowReplay Bool
    """  #90 (line in Coconut source)
    __slots__ = ()  #87 (line in Coconut source)
    _coconut_is_data = True  #87 (line in Coconut source)
    __match_args__ = ('isShowing',)  #87 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #87 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #87 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #87 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #87 (line in Coconut source)
    def __eq__(self, other):  #87 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #87 (line in Coconut source)
    def __hash__(self):  #87 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #87 (line in Coconut source)
    if not TYPE_CHECKING:  #87 (line in Coconut source)
        isShowing: bool  #87 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #87 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #87 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #87 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #87 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #87 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (isShowing,) = _coconut.data_field_getters(1)  #87 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #87 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #87 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #87 (line in Coconut source)
        __iter_getitem__ = None  #87 (line in Coconut source)
    __optionName__ = "hedgehog-show-replay"  #91 (line in Coconut source)
    __optionHelp__ = "Show a replay token for replaying tests"  #92 (line in Coconut source)

    @staticmethod  #94 (line in Coconut source)
    def __defaultValue__() -> HedgehogShowReplay:  #95 (line in Coconut source)
        return HedgehogShowReplay(True)  #95 (line in Coconut source)


    @staticmethod  #97 (line in Coconut source)
    @_coconut_tco  #98 (line in Coconut source)
    def __parseValue__(text: str) -> Maybe[HedgehogShowReplay]:  #98 (line in Coconut source)
        return _coconut_tail_call_of((fmap))(HedgehogShowReplay, safeReadBool(text))  #99 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('isShowing',))  #98 (line in Coconut source)

class HedgehogTestLimit(_coconut.NamedTuple("HedgehogTestLimit", [("limit", 'Maybe[int]')]), IsOption):  #103 (line in Coconut source)
    """
    newtype HedgehogTestLimit = HedgehogTestLimit (Maybe TestLimit)
    """  #106 (line in Coconut source)
    __slots__ = ()  #103 (line in Coconut source)
    _coconut_is_data = True  #103 (line in Coconut source)
    __match_args__ = ('limit',)  #103 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #103 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #103 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #103 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #103 (line in Coconut source)
    def __eq__(self, other):  #103 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #103 (line in Coconut source)
    def __hash__(self):  #103 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #103 (line in Coconut source)
    if not TYPE_CHECKING:  #103 (line in Coconut source)
        limit: Maybe[int]  #103 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #103 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #103 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #103 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #103 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #103 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (limit,) = _coconut.data_field_getters(1)  #103 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #103 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #103 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #103 (line in Coconut source)
        __iter_getitem__ = None  #103 (line in Coconut source)
    __optionName__ = "hedgehog-tests"  #107 (line in Coconut source)
    __optionHelp__ = (  #108 (line in Coconut source)
        "Number of successful test cases required before Hedgehog will pass a test")  #109 (line in Coconut source)

    @staticmethod  #112 (line in Coconut source)
    def __defaultValue__() -> HedgehogTestLimit:  #113 (line in Coconut source)
        return HedgehogTestLimit(nothing)  #113 (line in Coconut source)


    @staticmethod  #115 (line in Coconut source)
    @_coconut_tco  #116 (line in Coconut source)
    def __parseValue__(text: str) -> Maybe[HedgehogTestLimit]:  #116 (line in Coconut source)
        return _coconut_tail_call_of(_number)(  #116 (line in Coconut source)
            HedgehogTestLimit, text)  #117 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('limit',))  #116 (line in Coconut source)

class HedgehogDiscardLimit(_coconut.NamedTuple("HedgehogDiscardLimit", [("limit", 'Maybe[int]')]), IsOption):  #121 (line in Coconut source)
    """
    newtype HedgehogDiscardLimit = HedgehogDiscardLimit (Maybe DiscardLimit)
    """  #124 (line in Coconut source)
    __slots__ = ()  #121 (line in Coconut source)
    _coconut_is_data = True  #121 (line in Coconut source)
    __match_args__ = ('limit',)  #121 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #121 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #121 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #121 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #121 (line in Coconut source)
    def __eq__(self, other):  #121 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #121 (line in Coconut source)
    def __hash__(self):  #121 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #121 (line in Coconut source)
    if not TYPE_CHECKING:  #121 (line in Coconut source)
        limit: Maybe[int]  #121 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #121 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #121 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #121 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #121 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #121 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (limit,) = _coconut.data_field_getters(1)  #121 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #121 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #121 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #121 (line in Coconut source)
        __iter_getitem__ = None  #121 (line in Coconut source)
    __optionName__ = "hedgehog-discards"  #125 (line in Coconut source)
    __optionHelp__ = "Number of discarded cases allowed before Hedgehog will fail a test"  #126 (line in Coconut source)

    @staticmethod  #128 (line in Coconut source)
    def __defaultValue__() -> HedgehogDiscardLimit:  #129 (line in Coconut source)
        return HedgehogDiscardLimit(nothing)  #129 (line in Coconut source)


    @staticmethod  #131 (line in Coconut source)
    @_coconut_tco  #132 (line in Coconut source)
    def __parseValue__(text: str) -> Maybe[HedgehogDiscardLimit]:  #132 (line in Coconut source)
        return _coconut_tail_call_of(_number)(  #132 (line in Coconut source)
            HedgehogDiscardLimit, text)  #133 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('limit',))  #132 (line in Coconut source)

class HedgehogShrinkLimit(_coconut.NamedTuple("HedgehogShrinkLimit", [("limit", 'Maybe[int]')]), IsOption):  #137 (line in Coconut source)
    """
    newtype HedgehogShrinkLimit = HedgehogShrinkLimit (Maybe ShrinkLimit)
    """  #140 (line in Coconut source)
    __slots__ = ()  #137 (line in Coconut source)
    _coconut_is_data = True  #137 (line in Coconut source)
    __match_args__ = ('limit',)  #137 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #137 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #137 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #137 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #137 (line in Coconut source)
    def __eq__(self, other):  #137 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #137 (line in Coconut source)
    def __hash__(self):  #137 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #137 (line in Coconut source)
    if not TYPE_CHECKING:  #137 (line in Coconut source)
        limit: Maybe[int]  #137 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #137 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #137 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #137 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #137 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #137 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (limit,) = _coconut.data_field_getters(1)  #137 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #137 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #137 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #137 (line in Coconut source)
        __iter_getitem__ = None  #137 (line in Coconut source)
    __optionName__ = "hedgehog-shrinks"  #141 (line in Coconut source)
    __optionHelp__ = "Number of shrinks allowed before Hedgehog will fail a test"  #142 (line in Coconut source)

    @staticmethod  #144 (line in Coconut source)
    def __defaultValue__() -> HedgehogShrinkLimit:  #145 (line in Coconut source)
        return HedgehogShrinkLimit(nothing)  #145 (line in Coconut source)


    @staticmethod  #147 (line in Coconut source)
    @_coconut_tco  #148 (line in Coconut source)
    def __parseValue__(text: str) -> Maybe[HedgehogShrinkLimit]:  #148 (line in Coconut source)
        return _coconut_tail_call_of(_number)(  #148 (line in Coconut source)
            HedgehogShrinkLimit, text)  #149 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('limit',))  #148 (line in Coconut source)

class HedgehogShrinkRetries(_coconut.NamedTuple("HedgehogShrinkRetries", [("limit", 'Maybe[int]')]), IsOption):  #153 (line in Coconut source)
    """
    newtype HedgehogShrinkRetries = HedgehogShrinkRetries (Maybe ShrinkRetries)
    """  #156 (line in Coconut source)
    __slots__ = ()  #153 (line in Coconut source)
    _coconut_is_data = True  #153 (line in Coconut source)
    __match_args__ = ('limit',)  #153 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #153 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #153 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #153 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #153 (line in Coconut source)
    def __eq__(self, other):  #153 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #153 (line in Coconut source)
    def __hash__(self):  #153 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #153 (line in Coconut source)
    if not TYPE_CHECKING:  #153 (line in Coconut source)
        limit: Maybe[int]  #153 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #153 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #153 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #153 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #153 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #153 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (limit,) = _coconut.data_field_getters(1)  #153 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #153 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #153 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #153 (line in Coconut source)
        __iter_getitem__ = None  #153 (line in Coconut source)
    __optionName__ = "hedgehog-retries"  #157 (line in Coconut source)
    __optionHelp__ = "Number of times to re-run a test during shrinking"  #158 (line in Coconut source)

    @staticmethod  #160 (line in Coconut source)
    def __defaultValue__() -> HedgehogShrinkRetries:  #161 (line in Coconut source)
        return HedgehogShrinkRetries(nothing)  #161 (line in Coconut source)


    @staticmethod  #163 (line in Coconut source)
    @_coconut_tco  #164 (line in Coconut source)
    def __parseValue__(text: str) -> Maybe[HedgehogShrinkRetries]:  #164 (line in Coconut source)
        return _coconut_tail_call_of(_number)(  #164 (line in Coconut source)
            HedgehogShrinkRetries, text)  #165 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('limit',))  #164 (line in Coconut source)

_limits = (  #169 (line in Coconut source)
    (withTests, HedgehogTestLimit),  #170 (line in Coconut source)
    (withDiscards, HedgehogDiscardLimit),  #171 (line in Coconut source)
    (withShrinks, HedgehogShrinkLimit),  #172 (line in Coconut source)
    (withRetries, HedgehogShrinkRetries))  #173 (line in Coconut source)


def _configured(options: OptionSet, prop: Property) -> Property:  #177 (line in Coconut source)
    if TYPE_CHECKING:  #178 (line in Coconut source)
        _coconut_lambda_0 = (lambda acc, _coconut_lambda_arg_1: ([(maybe(  #180 (line in Coconut source)
                    acc, _coconut_complex_partial(with_limit, {1: acc}, 2, ()), lookupOption(option, options).limit)) for  #181 (line in Coconut source)
                [with_limit, option] in ((_coconut_lambda_arg_1,) if _coconut.isinstance(_coconut_lambda_arg_1, _coconut.abc.Iterable) else ())][0]))  #180 (line in Coconut source)
    else:  #178 (line in Coconut source)
        @_coconut_tco  #178 (line in Coconut source)
        @_coconut_match_params('2 acc, _coconut_match_arg_1')  #178 (line in Coconut source)
        def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #178 (line in Coconut source)
            if TYPE_CHECKING:  #178 (line in Coconut source)
                _coconut_match_set_name_acc = _coconut.unmatched  #178 (line in Coconut source)
                _coconut_match_set_name_with_limit = _coconut.unmatched  #178 (line in Coconut source)
                _coconut_match_set_name_option = _coconut.unmatched  #178 (line in Coconut source)
                acc = _coconut.unmatched  #178 (line in Coconut source)
                with_limit = _coconut.unmatched  #178 (line in Coconut source)
                option = _coconut.unmatched  #178 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #178 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #178 (line in Coconut source)
            if not (_coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("acc" not in _coconut_match_kwargs)):  #178 (line in Coconut source)
                raise _coconut_FunctionMatchError('def (acc, (with_limit, option))', _coconut_match_args, _coconut_match_kwargs)  #178 (line in Coconut source)
            _coconut_match_set_name_acc = _coconut_match_args[0]  #178 (line in Coconut source)
            _coconut_match_temp_0 = _coconut_match_args[1]  #178 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list) or _coconut.isinstance(_coconut_match_temp_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_0) == 2)):  #178 (line in Coconut source)
                raise _coconut_FunctionMatchError('def (acc, (with_limit, option))', _coconut_match_args, _coconut_match_kwargs)  #178 (line in Coconut source)
            _coconut_match_set_name_with_limit = _coconut_match_temp_0[0]  #178 (line in Coconut source)
            _coconut_match_set_name_option = _coconut_match_temp_0[1]  #178 (line in Coconut source)
            if _coconut_match_kwargs:  #178 (line in Coconut source)
                raise _coconut_FunctionMatchError('def (acc, (with_limit, option))', _coconut_match_args, _coconut_match_kwargs)  #178 (line in Coconut source)
            acc = _coconut_match_set_name_acc  #178 (line in Coconut source)
            with_limit = _coconut_match_set_name_with_limit  #178 (line in Coconut source)
            option = _coconut_match_set_name_option  #178 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_0, _coconut.str_like_types)):  #178 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def (acc, (with_limit, option))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #178 (line in Coconut source)
            return _coconut_tail_call_of(maybe)(acc, _coconut_complex_partial(with_limit, {1:  #180 (line in Coconut source)
                        acc}, 2, ()), lookupOption(option, options).limit)  #181 (line in Coconut source)

    return reduce((  #178 (line in Coconut source)
            ((lambda acc, _coconut_lambda_arg_1: ([(maybe(  #180 (line in Coconut source)
                acc, _coconut_complex_partial(with_limit, {1: acc}, 2, ()), lookupOption(option, options).limit)) for  #181 (line in Coconut source)
            [with_limit, option] in ((_coconut_lambda_arg_1,) if _coconut.isinstance(_coconut_lambda_arg_1, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_0)),  #180 (line in Coconut source)
        _limits,  #184 (line in Coconut source)
        prop)  #185 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_configured)  #177 (line in Coconut source)


if TYPE_CHECKING:  #189 (line in Coconut source)
    @_coconut_tco  #189 (line in Coconut source)
    def _outcome(name: TestName, show_replay: bool, report: Report[HedgehogResult], result: HedgehogResult) -> Result:  #189 (line in Coconut source)
        """A test's result, from Hedgehog's."""  #189 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #189 (line in Coconut source)
            if _coconut.isinstance(result, _coconut.unhandled_data_type(OK, 0)[0] or OK) or _coconut.isinstance(result, _coconut.unhandled_data_type(GaveUp, 0)[0] or GaveUp) or _coconut.isinstance(result, _coconut.unhandled_data_type(Failed, 1)[0] or Failed):  #189 (line in Coconut source)
                pass  #189 (line in Coconut source)
            else:  #189 (line in Coconut source)
                _coconut.match_must_be_total(result)  #189 (line in Coconut source)
        _coconut_case_fields_0 = _coconut_match_fields(None, OK, 'OK', 0)  # type: _coconut_matched_fields  #197 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, GaveUp, 'GaveUp', 0)  # type: _coconut_matched_fields  #198 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, Failed, 'Failed', 1)  # type: _coconut_matched_fields  #201 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(OK, _coconut.typing.cast(OK, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #197 (line in Coconut source)
        if _coconut.is_instance(result, _coconut_case_instance_0):  #197 (line in Coconut source)
            return testPassed(_without_icon(report))  #197 (line in Coconut source)
        _coconut_case_instance_1 = _coconut.instance_of(GaveUp, _coconut.typing.cast(GaveUp, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #198 (line in Coconut source)
        if _coconut.is_instance(result, _coconut_case_instance_1):  #198 (line in Coconut source)
            return testFailed(  #198 (line in Coconut source)
                renderResult(paintNothing, name, report))  #199 (line in Coconut source)
        if _coconut.isinstance(result, Failed):  #201 (line in Coconut source)
            failed = _coconut.data_fields_tuple(_coconut.fields_of(Failed)(result))[0]  #201 (line in Coconut source)
            _coconut_where_skip_0 = skipCompress(  #204 (line in Coconut source)
                SkipToShrink(  #205 (line in Coconut source)
                    report.reportTests, report.reportDiscards, failed.failureShrinkPath))  #206 (line in Coconut source)
            _coconut_where_seed_0 = f"Seed {report.reportSeed.seedValue} {report.reportSeed.seedGamma}"  #209 (line in Coconut source)
            _coconut_where_replay_0 = (  #210 (line in Coconut source)
                f"\nUse '--pattern \"{name}\" --hedgehog-replay \"{_coconut_where_skip_0} {_coconut_where_seed_0}\"' to reproduce from the command-line.")  #211 (line in Coconut source)


            return testFailed(  #201 (line in Coconut source)
                renderResult(paintNothing, name, report) + (_coconut_where_replay_0 if show_replay else ""))  #202 (line in Coconut source)

        raise _coconut.NotImplementedError  #189 (line in Coconut source)
else:  #189 (line in Coconut source)
    @_coconut_tco  #189 (line in Coconut source)
    @_coconut_match_params('4 name, show_replay, report, result', {"name": 'TestName', "show_replay": 'bool', "report": 'Report[HedgehogResult]', "result": 'HedgehogResult', "return": 'Result'})  #189 (line in Coconut source)
    def _outcome(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #189 (line in Coconut source)
        """A test's result, from Hedgehog's."""  #189 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #189 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #189 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #189 (line in Coconut source)
        if not _coconut_match_check_1:  #197 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("report" not in _coconut_match_kwargs):  #197 (line in Coconut source)
                _coconut_match_set_name_report = _coconut_match_args[2]  #197 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[3]  #197 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_1, OK if TYPE_CHECKING or _coconut_type(OK) is _coconut_type else _coconut_checkable(OK)):  #197 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_fields(_coconut_match_temp_1, OK, 'OK', 0)  # type: _coconut_matched_fields  #197 (line in Coconut source)
                    if _coconut_match_temp_2 is not None:  #197 (line in Coconut source)
                        if not _coconut_match_kwargs:  #197 (line in Coconut source)
                            _coconut_match_check_1 = True  #197 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_2 is None:  #197 (line in Coconut source)
                        _coconut_match_check_1 = None  #197 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_1, OK, 'OK', 0, ())  #197 (line in Coconut source)
            if _coconut_match_check_1:  #197 (line in Coconut source)
                report = _coconut_match_set_name_report  #197 (line in Coconut source)

                return _coconut_tail_call_of(testPassed)(_without_icon(report))  #197 (line in Coconut source)

        if not _coconut_match_check_1:  #198 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("name" not in _coconut_match_kwargs) and ("report" not in _coconut_match_kwargs):  #198 (line in Coconut source)
                _coconut_match_set_name_name = _coconut_match_args[0]  #198 (line in Coconut source)
                _coconut_match_set_name_report = _coconut_match_args[2]  #198 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[3]  #198 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_3, GaveUp if TYPE_CHECKING or _coconut_type(GaveUp) is _coconut_type else _coconut_checkable(GaveUp)):  #198 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_fields(_coconut_match_temp_3, GaveUp, 'GaveUp', 0)  # type: _coconut_matched_fields  #198 (line in Coconut source)
                    if _coconut_match_temp_4 is not None:  #198 (line in Coconut source)
                        if not _coconut_match_kwargs:  #198 (line in Coconut source)
                            _coconut_match_check_1 = True  #198 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_4 is None:  #198 (line in Coconut source)
                        _coconut_match_check_1 = None  #198 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_3, GaveUp, 'GaveUp', 0, ())  #198 (line in Coconut source)
            if _coconut_match_check_1:  #198 (line in Coconut source)
                name = _coconut_match_set_name_name  #198 (line in Coconut source)
                report = _coconut_match_set_name_report  #198 (line in Coconut source)

                return _coconut_tail_call_of(testFailed)(  #198 (line in Coconut source)
                    renderResult(paintNothing, name, report))  #199 (line in Coconut source)

        if not _coconut_match_check_1:  #201 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("name" not in _coconut_match_kwargs) and ("show_replay" not in _coconut_match_kwargs) and ("report" not in _coconut_match_kwargs):  #201 (line in Coconut source)
                _coconut_match_set_name_name = _coconut_match_args[0]  #201 (line in Coconut source)
                _coconut_match_set_name_show_replay = _coconut_match_args[1]  #201 (line in Coconut source)
                _coconut_match_set_name_report = _coconut_match_args[2]  #201 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[3]  #201 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_5, Failed if TYPE_CHECKING or _coconut_type(Failed) is _coconut_type else _coconut_checkable(Failed)):  #201 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_fields(_coconut_match_temp_5, Failed, 'Failed', 1)  # type: _coconut_matched_fields  #201 (line in Coconut source)
                    if _coconut_match_temp_6 is not None:  #201 (line in Coconut source)
                        _coconut_match_set_name_failed = _coconut_match_temp_6[0]  #201 (line in Coconut source)
                        if not _coconut_match_kwargs:  #201 (line in Coconut source)
                            _coconut_match_check_1 = True  #201 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_6 is None:  #201 (line in Coconut source)
                        _coconut_match_check_1 = None  #201 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_5, Failed, 'Failed', 1, ())  #201 (line in Coconut source)
            if _coconut_match_check_1:  #201 (line in Coconut source)
                name = _coconut_match_set_name_name  #201 (line in Coconut source)
                show_replay = _coconut_match_set_name_show_replay  #201 (line in Coconut source)
                report = _coconut_match_set_name_report  #201 (line in Coconut source)
                failed = _coconut_match_set_name_failed  #201 (line in Coconut source)

                _coconut_where_skip_0 = skipCompress(  #204 (line in Coconut source)
                    SkipToShrink(  #205 (line in Coconut source)
                        report.reportTests, report.reportDiscards, failed.failureShrinkPath))  #206 (line in Coconut source)
                _coconut_where_seed_0 = f"Seed {report.reportSeed.seedValue} {report.reportSeed.seedGamma}"  #209 (line in Coconut source)
                _coconut_where_replay_0 = (f"\nUse '--pattern \"{name}\" --hedgehog-replay \"{_coconut_where_skip_0} {_coconut_where_seed_0}\"' to reproduce from the command-line.")  #211 (line in Coconut source)


                return _coconut_tail_call_of(testFailed)(  #201 (line in Coconut source)
                    renderResult(paintNothing, name, report) + (_coconut_where_replay_0 if show_replay else ""))  #202 (line in Coconut source)


        if not _coconut_match_check_1:  #189 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _outcome', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_1 is None and _coconut_match_left_out_0)  #189 (line in Coconut source)




@_coconut_tco  #215 (line in Coconut source)
def _without_icon(report: Report[HedgehogResult]) -> str:  #215 (line in Coconut source)
    return _coconut_tail_call_of(renderResult(paintNothing, "", report).replace("✓ ", "", 1).strip)()  #216 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_without_icon)  #215 (line in Coconut source)


if TYPE_CHECKING:  #219 (line in Coconut source)
    @_coconut_tco  #219 (line in Coconut source)
    def _progress(limit: int, report: Report[HedgehogProgress], status: HedgehogProgress) -> Progress:  #219 (line in Coconut source)

        _coconut_case_fields_3 = _coconut_match_fields(None, Running, 'Running', 0)  # type: _coconut_matched_fields  #225 (line in Coconut source)
        _coconut_case_instance_2 = _coconut.instance_of(Running, _coconut.typing.cast(Running, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #225 (line in Coconut source)
        if _coconut.is_instance(status, _coconut_case_instance_2):  #225 (line in Coconut source)
            return Progress("", report.reportTests / max(limit, 1))  #225 (line in Coconut source)
        return Progress(f"Shrinking ({status.failure.failureShrinks})", 0.0)  #226 (line in Coconut source)


else:  #219 (line in Coconut source)
    @_coconut_tco  #219 (line in Coconut source)
    @_coconut_match_params('0 limit, report, status', {"limit": 'int', "report": 'Report[HedgehogProgress]', "status": 'HedgehogProgress', "return": 'Progress'})  #219 (line in Coconut source)
    def _progress(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #219 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #219 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #219 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #219 (line in Coconut source)
        if not _coconut_match_check_2:  #225 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("limit" not in _coconut_match_kwargs) and ("report" not in _coconut_match_kwargs):  #225 (line in Coconut source)
                _coconut_match_set_name_limit = _coconut_match_args[0]  #225 (line in Coconut source)
                _coconut_match_set_name_report = _coconut_match_args[1]  #225 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[2]  #225 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_7, Running if TYPE_CHECKING or _coconut_type(Running) is _coconut_type else _coconut_checkable(Running)):  #225 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_fields(_coconut_match_temp_7, Running, 'Running', 0)  # type: _coconut_matched_fields  #225 (line in Coconut source)
                    if _coconut_match_temp_8 is not None:  #225 (line in Coconut source)
                        if not _coconut_match_kwargs:  #225 (line in Coconut source)
                            _coconut_match_check_2 = True  #225 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_8 is None:  #225 (line in Coconut source)
                        _coconut_match_check_2 = None  #225 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_7, Running, 'Running', 0, ())  #225 (line in Coconut source)
            if _coconut_match_check_2:  #225 (line in Coconut source)
                limit = _coconut_match_set_name_limit  #225 (line in Coconut source)
                report = _coconut_match_set_name_report  #225 (line in Coconut source)

                return _coconut_tail_call_of(Progress)("", report.reportTests / max(limit, 1))  #225 (line in Coconut source)

        if not _coconut_match_check_2:  #226 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("status" in _coconut_match_kwargs)):  #226 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("status")  #226 (line in Coconut source)
                _coconut_match_set_name_status = _coconut_match_temp_9  #226 (line in Coconut source)
                if not _coconut_match_kwargs:  #226 (line in Coconut source)
                    _coconut_match_check_2 = True  #226 (line in Coconut source)
            if _coconut_match_check_2:  #226 (line in Coconut source)
                status = _coconut_match_set_name_status  #226 (line in Coconut source)

                return _coconut_tail_call_of(Progress)(f"Shrinking ({status.failure.failureShrinks})", 0.0)  #226 (line in Coconut source)



        if not _coconut_match_check_2:  #219 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _progress', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_2 is None and _coconut_match_left_out_1)  #219 (line in Coconut source)




class HP(_coconut.NamedTuple("HP", [("name", 'TestName'), ("prop", 'Property')]), IsTest):  #229 (line in Coconut source)
    """
    data HP = HP PropertyName Property
    """  #232 (line in Coconut source)
    __slots__ = ()  #229 (line in Coconut source)
    _coconut_is_data = True  #229 (line in Coconut source)
    __match_args__ = ('name', 'prop')  #229 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #229 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #229 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #229 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #229 (line in Coconut source)
    def __eq__(self, other):  #229 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #229 (line in Coconut source)
    def __hash__(self):  #229 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #229 (line in Coconut source)
    if not TYPE_CHECKING:  #229 (line in Coconut source)
        name: TestName  #229 (line in Coconut source)
        prop: Property  #229 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #229 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #229 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #229 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #229 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #229 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (name, prop,) = _coconut.data_field_getters(2)  #229 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #229 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #229 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #229 (line in Coconut source)
        __iter_getitem__ = None  #229 (line in Coconut source)
    __testOptions__ = [  #233 (line in Coconut source)
        Option(HedgehogReplay),  #234 (line in Coconut source)
        Option(HedgehogShowReplay),  #235 (line in Coconut source)
        Option(HedgehogTestLimit),  #236 (line in Coconut source)
        Option(HedgehogDiscardLimit),  #237 (line in Coconut source)
        Option(HedgehogShrinkLimit),  #238 (line in Coconut source)
        Option(HedgehogShrinkRetries)]  #239 (line in Coconut source)

    @_coconut_tco  #242 (line in Coconut source)
    def __run__(self, options: OptionSet, report: _coconut.typing.Callable[[Progress], IO[T.Any]]) -> IO[Result]:  #242 (line in Coconut source)
        prop = _configured(options, self.prop)  #243 (line in Coconut source)
        limit = prop.propertyConfig.propertyTerminationCriteria.tests  #244 (line in Coconut source)
        replay = lookupOption(HedgehogReplay, options).replay  #245 (line in Coconut source)
        replayed = maybe(prop, (lambda found: withSkip(found[0], prop)), replay)  #246 (line in Coconut source)
        return _coconut_tail_call_of(maybe(random, (lambda found: IO.__pure__(found[1])), replay).__bind__(lambda seed: checkReport(  #247 (line in Coconut source)
            replayed.propertyConfig, 0, seed, replayed.propertyTest,  #248 (line in Coconut source)
            lambda progress:  #249 (line in Coconut source)
            (const(None))(  #251 (line in Coconut source)
            unIO(  #249 (line in Coconut source)
                report(_progress(limit, progress, progress.reportStatus))))  #250 (line in Coconut source)
            )).__fmap__)(  #252 (line in Coconut source)
            lambda found: _outcome(  #253 (line in Coconut source)
                self.name,  #254 (line in Coconut source)
                lookupOption(HedgehogShowReplay, options).isShowing,  #255 (line in Coconut source)
                found,  #256 (line in Coconut source)
                found.reportStatus))  #257 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('name', 'prop'))  #247 (line in Coconut source)

@_coconut_tco  #262 (line in Coconut source)
def testProperty(name: TestName, prop: Property) -> TestTree:  #262 (line in Coconut source)
    """
    testProperty :: TestName -> Property -> TestTree
    """  #265 (line in Coconut source)
    return _coconut_tail_call_of(singleTest)(name, HP(name, prop))  #266 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(testProperty)  #262 (line in Coconut source)


@_coconut_tco  #269 (line in Coconut source)
def testPropertyNamed(  #269 (line in Coconut source)
    name: TestName,  #270 (line in Coconut source)
    prop_name: PropertyName,  #271 (line in Coconut source)
    prop: Property  #272 (line in Coconut source)
    ) -> TestTree:  #273 (line in Coconut source)
    """
    testPropertyNamed :: TestName -> PropertyName -> Property -> TestTree
    -- prop_name is what the property is called in the program, which a
    --  failure's report gives as how to run it again
    """  #278 (line in Coconut source)
    return _coconut_tail_call_of(singleTest)(name, HP(prop_name, prop))  #279 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(testPropertyNamed)  #269 (line in Coconut source)


@_coconut_tco  #282 (line in Coconut source)
def fromGroup(group: Group) -> TestTree:  #282 (line in Coconut source)
    """
    fromGroup :: Group -> TestTree
    -- fromGroup(discover()), for example
    """  #286 (line in Coconut source)
    return _coconut_tail_call_of(testGroup)(  #287 (line in Coconut source)
        group.groupName,  #288 (line in Coconut source)
        [testProperty(name, prop) for name, prop in group.groupProperties])  #289 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromGroup)  #282 (line in Coconut source)


__all__ = [  #293 (line in Coconut source)
    "testProperty",  #294 (line in Coconut source)
    "testPropertyNamed",  #295 (line in Coconut source)
    "fromGroup",  #296 (line in Coconut source)
    "HedgehogReplay",  #297 (line in Coconut source)
    "HedgehogShowReplay",  #298 (line in Coconut source)
    "HedgehogTestLimit",  #299 (line in Coconut source)
    "HedgehogDiscardLimit",  #300 (line in Coconut source)
    "HedgehogShrinkLimit",  #301 (line in Coconut source)
    "HedgehogShrinkRetries",  #302 (line in Coconut source)
    "HP"]  #303 (line in Coconut source)
