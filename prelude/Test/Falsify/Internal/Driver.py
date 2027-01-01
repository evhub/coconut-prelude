#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x7f63637b

# Compiled with Coconut version 3.4.0-post_dev142
# This file was compiled from ../../../../prelude-source/Test/Falsify/Internal/Driver.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Test.Falsify.Internal.Driver: runs falsify's properties, and says how it went.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev142', '39', True)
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
from __coconut__ import *  # pyright: ignore[reportAssignmentType, reportWildcardImportFromLibrary]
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

from prelude.base.io import IO  #7 (line in Coconut source)
from prelude.base.types import Either  #8 (line in Coconut source)
from prelude.base.types import Just  #8 (line in Coconut source)
from prelude.base.types import Left  #8 (line in Coconut source)
from prelude.base.types import Maybe  #8 (line in Coconut source)
from prelude.base.types import Nothing  #8 (line in Coconut source)
from prelude.base.types import Right  #8 (line in Coconut source)
from prelude.base.types import maybe  #8 (line in Coconut source)
from prelude.base.types import nothing  #8 (line in Coconut source)
from prelude.base.show import show  #9 (line in Coconut source)
from prelude.GHC.Stack import prettySrcLoc  #10 (line in Coconut source)
from prelude.Hedgehog.Internal.Seed import Seed  #11 (line in Coconut source)
from prelude.Hedgehog.Internal.Seed import random as _random  #11 (line in Coconut source)
from prelude.Hedgehog.Internal.Seed import split as _split  #11 (line in Coconut source)
from prelude.Test.Falsify.Context import Context  #12 (line in Coconut source)
from prelude.Test.Falsify.Context import Execution  #12 (line in Coconut source)
from prelude.Test.Falsify.Context import Final  #12 (line in Coconut source)
from prelude.Test.Falsify.Context import Initial  #12 (line in Coconut source)
from prelude.Test.Falsify.Context import Iteration  #12 (line in Coconut source)
from prelude.Test.Falsify.Context import Shrinking  #12 (line in Coconut source)
from prelude.Test.Falsify.Context import Static  #12 (line in Coconut source)
from prelude.Test.Falsify.Internal.Generator import runGen  #15 (line in Coconut source)
from prelude.Test.Falsify.Internal.Property import Counterexample  #16 (line in Coconut source)
from prelude.Test.Falsify.Internal.Property import Generated  #16 (line in Coconut source)
from prelude.Test.Falsify.Internal.Property import Info  #16 (line in Coconut source)
from prelude.Test.Falsify.Internal.Property import Log  #16 (line in Coconut source)
from prelude.Test.Falsify.Internal.Property import LogEntry  #16 (line in Coconut source)
from prelude.Test.Falsify.Internal.Property import Property  #16 (line in Coconut source)
from prelude.Test.Falsify.Internal.Property import TestDiscarded  #16 (line in Coconut source)
from prelude.Test.Falsify.Internal.Property import TestFailed  #16 (line in Coconut source)
from prelude.Test.Falsify.Internal.Property import TestPassed  #16 (line in Coconut source)
from prelude.Test.Falsify.Internal.Property import TestRun  #16 (line in Coconut source)
from prelude.Test.Falsify.Internal.Property import explain  #16 (line in Coconut source)
from prelude.Test.Falsify.Internal.Property import runProperty  #16 (line in Coconut source)
from prelude.Test.Falsify.Internal.Shrinking import ShrinkExplanation  #30 (line in Coconut source)
from prelude.Test.Falsify.Internal.Shrinking import shrinkHistory  #30 (line in Coconut source)
from prelude.Test.Falsify.SampleTree import fromPRNG  #31 (line in Coconut source)


# Seeds:


class ReplaySeed(_coconut.NamedTuple("ReplaySeed", [("replaySeed", 'int'), ("replayGamma", 'int')])):  #37 (line in Coconut source)
    """
    data ReplaySeed = ReplaySeed {replaySeed :: Word64, replayGamma :: Word64}
    -- what a test started from, to run the same one again. It's shown (and
    --  parsed) as 34 hexadecimal digits.
    """  #42 (line in Coconut source)
    __slots__ = ()  #37 (line in Coconut source)
    _coconut_is_data = True  #37 (line in Coconut source)
    __match_args__ = ('replaySeed', 'replayGamma')  #37 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #37 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #37 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #37 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #37 (line in Coconut source)
    def __eq__(self, other):  #37 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #37 (line in Coconut source)
    def __hash__(self):  #37 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #37 (line in Coconut source)
    if not TYPE_CHECKING:  #37 (line in Coconut source)
        replaySeed: int  #37 (line in Coconut source)
        replayGamma: int  #37 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #37 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #37 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #37 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #37 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #37 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (replaySeed, replayGamma,) = _coconut.data_field_getters(2)  #37 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #37 (line in Coconut source)

    def __show__(self) -> str:  #43 (line in Coconut source)
        return f"01{self.replaySeed:016x}{self.replayGamma:016x}"  #43 (line in Coconut source)


    @_coconut_tco  #45 (line in Coconut source)
    def __str__(self) -> str:  #45 (line in Coconut source)
        return _coconut_tail_call_of(self.__show__)()  #45 (line in Coconut source)


    @staticmethod  #47 (line in Coconut source)
    def __fromString__(s: str) -> ReplaySeed:  #48 (line in Coconut source)
        _coconut_case_match_to_0 = parseReplaySeed(s)  #49 (line in Coconut source)
        _coconut_case_match_check_0 = False  # type: _coconut.bool  #50 (line in Coconut source)
        if TYPE_CHECKING:  #50 (line in Coconut source)
            _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #50 (line in Coconut source)
            _coconut_match_set_name_seed = _coconut.unmatched  #50 (line in Coconut source)
            seed = _coconut.unmatched  #50 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right)):  #50 (line in Coconut source)
            _coconut_match_temp_0 = _coconut_match_fields(_coconut_case_match_to_0, Right, 'Right', 1)  # type: _coconut_matched_fields  #50 (line in Coconut source)
            if _coconut_match_temp_0 is not None:  #50 (line in Coconut source)
                _coconut_match_set_name_seed = _coconut_match_temp_0[0]  #50 (line in Coconut source)
                _coconut_case_match_check_0 = True  #50 (line in Coconut source)
        if _coconut_case_match_check_0:  #50 (line in Coconut source)
            seed = _coconut_match_set_name_seed  #50 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #50 (line in Coconut source)
            return seed  #51 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #52 (line in Coconut source)
            if TYPE_CHECKING:  #52 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #52 (line in Coconut source)
                _coconut_match_set_name_err = _coconut.unmatched  #52 (line in Coconut source)
                err = _coconut.unmatched  #52 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, Left if TYPE_CHECKING or _coconut_type(Left) is _coconut_type else _coconut_checkable(Left)):  #52 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_fields(_coconut_case_match_to_0, Left, 'Left', 1)  # type: _coconut_matched_fields  #52 (line in Coconut source)
                if _coconut_match_temp_1 is not None:  #52 (line in Coconut source)
                    _coconut_match_set_name_err = _coconut_match_temp_1[0]  #52 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #52 (line in Coconut source)
            if _coconut_case_match_check_0:  #52 (line in Coconut source)
                err = _coconut_match_set_name_err  #52 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #52 (line in Coconut source)
                raise ValueError("ReplaySeed: invalid seed: " + err)  #53 (line in Coconut source)


        if _coconut_case_match_check_0 is False:  #49 (line in Coconut source)
            if TYPE_CHECKING:  #49 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #49 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Right, 1)[0] or Right) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Left, 1)[0] or Left):  #49 (line in Coconut source)
                    _coconut.match_already_handled()  #49 (line in Coconut source)
                else:  #49 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_case_match_to_0)  #49 (line in Coconut source)
                    _coconut.match_unhandled(_coconut_case_match_to_0)  #49 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('replaySeed', 'replayGamma'))  #53 (line in Coconut source)

@_coconut_tco  #56 (line in Coconut source)
def parseReplaySeed(s: str) -> Either[str, ReplaySeed]:  #56 (line in Coconut source)
    """
    parseReplaySeed :: String -> Either String ReplaySeed
    """  #59 (line in Coconut source)
    try:  #60 (line in Coconut source)
        raw = bytes.fromhex(s)  #61 (line in Coconut source)
    except ValueError:  #62 (line in Coconut source)
        return _coconut_tail_call_of(Left)("not a hexadecimal number")  #63 (line in Coconut source)
    if len(raw) != 17 or raw[0] != 1:  #64 (line in Coconut source)
        return _coconut_tail_call_of(Left)("not a seed")  #65 (line in Coconut source)
    gamma = int.from_bytes(raw[9:], "big")  #66 (line in Coconut source)
    if gamma % 2 == 1:  #68 (line in Coconut source)
        return _coconut_tail_call_of(Right)(ReplaySeed(int.from_bytes(raw[1:9], "big"), gamma))  #68 (line in Coconut source)
    return _coconut_tail_call_of(Left)("ReplaySeed: expected odd gamma for splitmix")  #69 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseReplaySeed)  #56 (line in Coconut source)


def _seed_of(seed: Seed) -> ReplaySeed:  #73 (line in Coconut source)
    return ReplaySeed(seed.seedValue, seed.seedGamma)  #73 (line in Coconut source)


# Running properties:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_seed_of)  #73 (line in Coconut source)


class Options(_coconut.NamedTuple("Options", [("tests", 'int'), ("maxShrinks", 'Maybe[int]'), ("replay", 'Maybe[ReplaySeed]'), ("maxRatio", 'int')])):  #79 (line in Coconut source)
    """
    data Options = Options {tests :: Word, maxShrinks :: Maybe Word, replay :: Maybe ReplaySeed, maxRatio :: Word}
    -- how many tests to run, how many times one that fails can shrink, which
    --  one to run again, and how many can be discarded for each that succeeds
    """  #89 (line in Coconut source)
    __slots__ = ()  #79 (line in Coconut source)
    _coconut_is_data = True  #79 (line in Coconut source)
    __match_args__ = ('tests', 'maxShrinks', 'replay', 'maxRatio')  #79 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #79 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #79 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #79 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #79 (line in Coconut source)
    def __eq__(self, other):  #79 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #79 (line in Coconut source)
    def __hash__(self):  #79 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #79 (line in Coconut source)
    if not TYPE_CHECKING:  #79 (line in Coconut source)
        tests: int  #79 (line in Coconut source)
        maxShrinks: Maybe[int]  #79 (line in Coconut source)
        replay: Maybe[ReplaySeed]  #79 (line in Coconut source)
        maxRatio: int  #79 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #79 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #79 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #79 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #79 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #79 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (tests, maxShrinks, replay, maxRatio,) = _coconut.data_field_getters(4)  #79 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #79 (line in Coconut source)
    def __new__(cls,  #79 (line in Coconut source)
        tests: int=100,  #80 (line in Coconut source)
        maxShrinks: Maybe[int]=nothing,  #81 (line in Coconut source)
        replay: Maybe[ReplaySeed]=nothing,  #82 (line in Coconut source)
        maxRatio: int=100):  #83 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (tests, maxShrinks, replay, maxRatio))  #79 (line in Coconut source)
    if not TYPE_CHECKING:  #79 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1], 2: __new__.__defaults__[2], 3: __new__.__defaults__[3]}  #79 (line in Coconut source)
        _field_defaults = {"tests": __new__.__defaults__[0], "maxShrinks": __new__.__defaults__[1], "replay": __new__.__defaults__[2], "maxRatio": __new__.__defaults__[3]}  #79 (line in Coconut source)

    @staticmethod  #90 (line in Coconut source)
    def __def__() -> Options:  #91 (line in Coconut source)
        return Options()  #91 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('tests', 'maxShrinks', 'replay', 'maxRatio'))  #91 (line in Coconut source)

_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #94 (line in Coconut source)
if TYPE_CHECKING:  #94 (line in Coconut source)
    class _coconut_data_fields_Success(_coconut.typing.Tuple['Iteration', '_coconut_typevar_A_0', 'ReplaySeed', 'TestRun'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #94 (line in Coconut source)
        __match_args__ = ('successIteration', 'successResult', 'successSeed', 'successRun')  #94 (line in Coconut source)
        def __new__(cls,  #94 (line in Coconut source)
            successIteration: 'Iteration',  #95 (line in Coconut source)
            successResult: '_coconut_typevar_A_0',  #96 (line in Coconut source)
            successSeed: 'ReplaySeed',  #97 (line in Coconut source)
            successRun: 'TestRun'):  #98 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #94 (line in Coconut source)
        @_coconut.property  #94 (line in Coconut source)
        def successIteration(self) -> 'Iteration':  #94 (line in Coconut source)
            raise _coconut.NotImplementedError()  #94 (line in Coconut source)
        @_coconut.property  #94 (line in Coconut source)
        def successResult(self) -> '_coconut_typevar_A_0':  #94 (line in Coconut source)
            raise _coconut.NotImplementedError()  #94 (line in Coconut source)
        @_coconut.property  #94 (line in Coconut source)
        def successSeed(self) -> 'ReplaySeed':  #94 (line in Coconut source)
            raise _coconut.NotImplementedError()  #94 (line in Coconut source)
        @_coconut.property  #94 (line in Coconut source)
        def successRun(self) -> 'TestRun':  #94 (line in Coconut source)
            raise _coconut.NotImplementedError()  #94 (line in Coconut source)
else:  #94 (line in Coconut source)
    class _coconut_data_fields_Success(_coconut.NamedTuple("Success", [("successIteration", 'Iteration'), ("successResult", '_coconut_typevar_A_0'), ("successSeed", 'ReplaySeed'), ("successRun", 'TestRun')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #94 (line in Coconut source)
        __slots__ = ()  #94 (line in Coconut source)
class Success(_coconut_data_fields_Success[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_A_0]):  #94 (line in Coconut source)
    """
    data Success a
    """  #102 (line in Coconut source)


    __slots__ = ()  #94 (line in Coconut source)
    _coconut_is_data = True  #94 (line in Coconut source)
    __match_args__ = ('successIteration', 'successResult', 'successSeed', 'successRun')  #94 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #94 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #94 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #94 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #94 (line in Coconut source)
    def __eq__(self, other):  #94 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #94 (line in Coconut source)
    def __hash__(self):  #94 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #94 (line in Coconut source)
    if not TYPE_CHECKING:  #94 (line in Coconut source)
        successIteration: Iteration  #94 (line in Coconut source)
        successResult: _coconut_typevar_A_0  #94 (line in Coconut source)
        successSeed: ReplaySeed  #94 (line in Coconut source)
        successRun: TestRun  #94 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #94 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #94 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #94 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #94 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #94 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #94 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (successIteration, successResult, successSeed, successRun,) = _coconut.data_field_getters(4)  #94 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #94 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('successIteration', 'successResult', 'successSeed', 'successRun'))  #94 (line in Coconut source)

class Failure(_coconut.NamedTuple("Failure", [("failureSeed", 'ReplaySeed'), ("failureRun", 'ShrinkExplanation[Counterexample, T.Any]')])):  #105 (line in Coconut source)
    """
    data Failure e
    """  #111 (line in Coconut source)


    __slots__ = ()  #105 (line in Coconut source)
    _coconut_is_data = True  #105 (line in Coconut source)
    __match_args__ = ('failureSeed', 'failureRun')  #105 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #105 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #105 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #105 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #105 (line in Coconut source)
    def __eq__(self, other):  #105 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #105 (line in Coconut source)
    def __hash__(self):  #105 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #105 (line in Coconut source)
    if not TYPE_CHECKING:  #105 (line in Coconut source)
        failureSeed: ReplaySeed  #105 (line in Coconut source)
        failureRun: ShrinkExplanation[Counterexample, T.Any]  #105 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #105 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #105 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #105 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #105 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #105 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (failureSeed, failureRun,) = _coconut.data_field_getters(2)  #105 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #105 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('failureSeed', 'failureRun'))  #105 (line in Coconut source)

_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #114 (line in Coconut source)
if TYPE_CHECKING:  #114 (line in Coconut source)
    class _coconut_data_fields_TestOutcome(_coconut.typing.Tuple['ReplaySeed', '_coconut.typing.Sequence[Success[_coconut_typevar_A_1]]', 'int', 'Maybe[Failure]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_1]):  #114 (line in Coconut source)
        __match_args__ = ('testReplaySeed', 'testSuccesses', 'testDiscarded', 'testFailure')  #114 (line in Coconut source)
        def __new__(cls,  #114 (line in Coconut source)
            testReplaySeed: 'ReplaySeed',  #115 (line in Coconut source)
            testSuccesses: '_coconut.typing.Sequence[Success[_coconut_typevar_A_1]]',  #116 (line in Coconut source)
            testDiscarded: 'int',  #117 (line in Coconut source)
            testFailure: 'Maybe[Failure]'):  #118 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #114 (line in Coconut source)
        @_coconut.property  #114 (line in Coconut source)
        def testReplaySeed(self) -> 'ReplaySeed':  #114 (line in Coconut source)
            raise _coconut.NotImplementedError()  #114 (line in Coconut source)
        @_coconut.property  #114 (line in Coconut source)
        def testSuccesses(self) -> '_coconut.typing.Sequence[Success[_coconut_typevar_A_1]]':  #114 (line in Coconut source)
            raise _coconut.NotImplementedError()  #114 (line in Coconut source)
        @_coconut.property  #114 (line in Coconut source)
        def testDiscarded(self) -> 'int':  #114 (line in Coconut source)
            raise _coconut.NotImplementedError()  #114 (line in Coconut source)
        @_coconut.property  #114 (line in Coconut source)
        def testFailure(self) -> 'Maybe[Failure]':  #114 (line in Coconut source)
            raise _coconut.NotImplementedError()  #114 (line in Coconut source)
else:  #114 (line in Coconut source)
    class _coconut_data_fields_TestOutcome(_coconut.NamedTuple("TestOutcome", [("testReplaySeed", 'ReplaySeed'), ("testSuccesses", '_coconut.typing.Sequence[Success[_coconut_typevar_A_1]]'), ("testDiscarded", 'int'), ("testFailure", 'Maybe[Failure]')]), _coconut.typing.Generic[_coconut_typevar_A_1]):  #114 (line in Coconut source)
        __slots__ = ()  #114 (line in Coconut source)
class TestOutcome(_coconut_data_fields_TestOutcome[_coconut_typevar_A_1], _coconut.typing.Generic[_coconut_typevar_A_1]):  #114 (line in Coconut source)
    """
    data TestOutcome' e a
    type TestOutcome = TestOutcome' String
    -- the seed it all started from, the tests that succeeded, how many were
    --  discarded, and the one that failed, if there was one
    """  #125 (line in Coconut source)


    __slots__ = ()  #114 (line in Coconut source)
    _coconut_is_data = True  #114 (line in Coconut source)
    __match_args__ = ('testReplaySeed', 'testSuccesses', 'testDiscarded', 'testFailure')  #114 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #114 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #114 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #114 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #114 (line in Coconut source)
    def __eq__(self, other):  #114 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #114 (line in Coconut source)
    def __hash__(self):  #114 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #114 (line in Coconut source)
    if not TYPE_CHECKING:  #114 (line in Coconut source)
        testReplaySeed: ReplaySeed  #114 (line in Coconut source)
        testSuccesses: _coconut.typing.Sequence[Success[_coconut_typevar_A_1]]  #114 (line in Coconut source)
        testDiscarded: int  #114 (line in Coconut source)
        testFailure: Maybe[Failure]  #114 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #114 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #114 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #114 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #114 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #114 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #114 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (testReplaySeed, testSuccesses, testDiscarded, testFailure,) = _coconut.data_field_getters(4)  #114 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #114 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('testReplaySeed', 'testSuccesses', 'testDiscarded', 'testFailure'))  #114 (line in Coconut source)

class _State(_coconut.NamedTuple("_State", [("prng", 'Seed'), ("successes", 'T.Tuple[Success[T.Any], ...]'), ("discardedForTest", 'int'), ("discardedTotal", 'int')])):  #128 (line in Coconut source)
    """What the driver has done so far."""  #134 (line in Coconut source)


    __slots__ = ()  #128 (line in Coconut source)
    _coconut_is_data = True  #128 (line in Coconut source)
    __match_args__ = ('prng', 'successes', 'discardedForTest', 'discardedTotal')  #128 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #128 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #128 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #128 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #128 (line in Coconut source)
    def __eq__(self, other):  #128 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #128 (line in Coconut source)
    def __hash__(self):  #128 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #128 (line in Coconut source)
    if not TYPE_CHECKING:  #128 (line in Coconut source)
        prng: Seed  #128 (line in Coconut source)
        successes: T.Tuple[Success[T.Any], ...]  #128 (line in Coconut source)
        discardedForTest: int  #128 (line in Coconut source)
        discardedTotal: int  #128 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #128 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #128 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #128 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #128 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #128 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (prng, successes, discardedForTest, discardedTotal,) = _coconut.data_field_getters(4)  #128 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #128 (line in Coconut source)
    def __new__(cls,  #128 (line in Coconut source)
        prng: Seed,  #129 (line in Coconut source)
        successes: T.Tuple[Success[T.Any], ...]=(),  #130 (line in Coconut source)
        discardedForTest: int=0,  #131 (line in Coconut source)
        discardedTotal: int=0):  #132 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (prng, successes, discardedForTest, discardedTotal))  #128 (line in Coconut source)
    if not TYPE_CHECKING:  #128 (line in Coconut source)
        _coconut_data_defaults = {1: __new__.__defaults__[0], 2: __new__.__defaults__[1], 3: __new__.__defaults__[2]}  #128 (line in Coconut source)
        _field_defaults = {"successes": __new__.__defaults__[0], "discardedForTest": __new__.__defaults__[1], "discardedTotal": __new__.__defaults__[2]}  #128 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('prng', 'successes', 'discardedForTest', 'discardedTotal'))  #128 (line in Coconut source)

_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #137 (line in Coconut source)

@_coconut_tco  #141 (line in Coconut source)
def falsify(opts: Options, prop: Property[_coconut_typevar_A_2]) -> IO[TestOutcome[_coconut_typevar_A_2]]:  #137 (line in Coconut source)
    """
    falsify :: Options -> Property' e a -> IO (TestOutcome' e a)
    -- looks for values that a property fails for
    """  #141 (line in Coconut source)
    @_coconut_tco  #142 (line in Coconut source)
    @_coconut_match_params('1 _coconut_match_arg_0')  #142 (line in Coconut source)
    def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #142 (line in Coconut source)
        if TYPE_CHECKING:  #142 (line in Coconut source)
            _coconut_match_set_name_seed = _coconut.unmatched  #142 (line in Coconut source)
            _coconut_match_set_name_gamma = _coconut.unmatched  #142 (line in Coconut source)
            seed = _coconut.unmatched  #144 (line in Coconut source)
            gamma = _coconut.unmatched  #144 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #144 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #142 (line in Coconut source)
        if not (_coconut_match_args_len == 1):  #142 (line in Coconut source)
            raise _coconut_FunctionMatchError('def (ReplaySeed(seed, gamma))', _coconut_match_args, _coconut_match_kwargs)  #142 (line in Coconut source)
        _coconut_match_temp_2 = _coconut_match_args[0]  #142 (line in Coconut source)
        if not (  #142 (line in Coconut source)
            _coconut.isinstance(_coconut_match_temp_2, ReplaySeed)):  #144 (line in Coconut source)
            raise _coconut_FunctionMatchError('def (ReplaySeed(seed, gamma))', _coconut_match_args, _coconut_match_kwargs)  #142 (line in Coconut source)
        _coconut_match_temp_3 = _coconut_match_temp_2 if _coconut_type(_coconut_match_temp_2) is ReplaySeed and _coconut.len(_coconut_match_temp_2) == 2 else _coconut_match_data_fields(_coconut_match_temp_2, ReplaySeed, 'ReplaySeed', 2)  #142 (line in Coconut source)
        if _coconut_match_temp_3 is None:  #142 (line in Coconut source)
            raise _coconut_FunctionMatchError('def (ReplaySeed(seed, gamma))', _coconut_match_args, _coconut_match_kwargs)  #142 (line in Coconut source)
        _coconut_match_set_name_seed = _coconut_match_temp_3[0]  #142 (line in Coconut source)
        _coconut_match_set_name_gamma = _coconut_match_temp_3[1]  #142 (line in Coconut source)
        if _coconut_match_kwargs:  #142 (line in Coconut source)
            raise _coconut_FunctionMatchError('def (ReplaySeed(seed, gamma))', _coconut_match_args, _coconut_match_kwargs)  #142 (line in Coconut source)
        seed = _coconut_match_set_name_seed  #142 (line in Coconut source)
        gamma = _coconut_match_set_name_gamma  #142 (line in Coconut source)
        return _coconut_tail_call_of(IO.__pure__)(Seed(seed, gamma))  #144 (line in Coconut source)

    return _coconut_tail_call_of(maybe(  #142 (line in Coconut source)
        _random,  #143 (line in Coconut source)
        (_coconut_lambda_0),  #144 (line in Coconut source)
        opts.replay  #145 (line in Coconut source)
        ).__fmap__)(  #146 (line in Coconut source)
        lambda seed: _run(  #147 (line in Coconut source)
            prop, Static(opts.tests, opts.maxShrinks, opts.maxRatio), seed, _State(seed)))  #148 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(falsify)  #137 (line in Coconut source)


@_coconut_tco  #153 (line in Coconut source)
def _run(  #153 (line in Coconut source)
    prop: Property[T.Any],  #154 (line in Coconut source)
    static: Static,  #155 (line in Coconut source)
    seed: Seed,  #156 (line in Coconut source)
    state: _State  #157 (line in Coconut source)
    ) -> TestOutcome[T.Any]:  #158 (line in Coconut source)
    while True:  #153 (line in Coconut source)
        outcome = _coconut_partial(TestOutcome, _seed_of(seed), state.successes, state.discardedTotal)  #159 (line in Coconut source)
        if len(state.successes) >= static.tests:  #160 (line in Coconut source)
            return _coconut_tail_call_of(outcome)(nothing)  #161 (line in Coconut source)
        iteration = Iteration(len(state.successes) + 1)  #162 (line in Coconut source)
        now, later = _split(state.prng)  #163 (line in Coconut source)
        tree = fromPRNG(now)  #164 (line in Coconut source)
        (result, run), smaller = runGen(  #165 (line in Coconut source)
            runProperty(prop, Context(static, iteration, Initial())), tree)  #166 (line in Coconut source)
        _coconut_case_match_to_1 = result  #168 (line in Coconut source)
        _coconut_case_match_check_1 = False  # type: _coconut.bool  #169 (line in Coconut source)
        if TYPE_CHECKING:  #169 (line in Coconut source)
            _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #169 (line in Coconut source)
            _coconut_match_set_name_x = _coconut.unmatched  #169 (line in Coconut source)
            x = _coconut.unmatched  #169 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, TestPassed if TYPE_CHECKING or _coconut_type(TestPassed) is _coconut_type else _coconut_checkable(TestPassed)):  #169 (line in Coconut source)
            _coconut_match_temp_4 = _coconut_match_fields(_coconut_case_match_to_1, TestPassed, 'TestPassed', 1)  # type: _coconut_matched_fields  #169 (line in Coconut source)
            if _coconut_match_temp_4 is not None:  #169 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_4[0]  #169 (line in Coconut source)
                _coconut_case_match_check_1 = True  #169 (line in Coconut source)
        if _coconut_case_match_check_1:  #169 (line in Coconut source)
            x = _coconut_match_set_name_x  #169 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #169 (line in Coconut source)
            successes = (*state.successes, Success(iteration, x, _seed_of(now), run))  #170 (line in Coconut source)
            if run.runDeterministic:  #171 (line in Coconut source)
                return _coconut_tail_call_of(outcome(nothing)._replace)(testSuccesses=successes)  #172 (line in Coconut source)
            try:  #173 (line in Coconut source)
                _coconut_tre_check_0 = _run is _coconut_recursive_func_0  #173 (line in Coconut source)
            except _coconut.NameError:  #173 (line in Coconut source)
                _coconut_tre_check_0 = False  #173 (line in Coconut source)
            if not TYPE_CHECKING and _coconut_tre_check_0:  #173 (line in Coconut source)
                (prop, static, seed, state,) = (  #173 (line in Coconut source)
                    prop, static, seed, _State(later, successes, 0, state.discardedTotal),)  #174 (line in Coconut source)
                continue  #173 (line in Coconut source)
            else:  #173 (line in Coconut source)
                return _coconut_tail_call_of(_run)(  #173 (line in Coconut source)
                    prop, static, seed, _State(later, successes, 0, state.discardedTotal))  #174 (line in Coconut source)

        if _coconut_case_match_check_1 is False:  #176 (line in Coconut source)
            if TYPE_CHECKING:  #176 (line in Coconut source)
                _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #176 (line in Coconut source)
                _coconut_match_set_name_e = _coconut.unmatched  #176 (line in Coconut source)
                e = _coconut.unmatched  #176 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_1, TestFailed if TYPE_CHECKING or _coconut_type(TestFailed) is _coconut_type else _coconut_checkable(TestFailed)):  #176 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_fields(_coconut_case_match_to_1, TestFailed, 'TestFailed', 1)  # type: _coconut_matched_fields  #176 (line in Coconut source)
                if _coconut_match_temp_5 is not None:  #176 (line in Coconut source)
                    _coconut_match_set_name_e = _coconut_match_temp_5[0]  #176 (line in Coconut source)
                    _coconut_case_match_check_1 = True  #176 (line in Coconut source)
            if _coconut_case_match_check_1:  #176 (line in Coconut source)
                e = _coconut_match_set_name_e  #176 (line in Coconut source)
            if _coconut_case_match_check_1 is True:  #176 (line in Coconut source)
                # (the seed is the one from before it was split, since it'll be split again)
                return _coconut_tail_call_of(outcome)(Just(Failure(_seed_of(state.prng), explain(  #178 (line in Coconut source)
                    static,  #179 (line in Coconut source)
                    iteration,  #180 (line in Coconut source)
                    prop,  #181 (line in Coconut source)
                    tree,  #182 (line in Coconut source)
                    (Counterexample(Initial(), e, run), smaller)))))  #183 (line in Coconut source)
        if _coconut_case_match_check_1 is False:  #185 (line in Coconut source)
            if TYPE_CHECKING:  #185 (line in Coconut source)
                _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #185 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_1, TestDiscarded if TYPE_CHECKING or _coconut_type(TestDiscarded) is _coconut_type else _coconut_checkable(TestDiscarded)):  #185 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_fields(_coconut_case_match_to_1, TestDiscarded, 'TestDiscarded', 0)  # type: _coconut_matched_fields  #185 (line in Coconut source)
                if _coconut_match_temp_6 is not None:  #185 (line in Coconut source)
                    _coconut_case_match_check_1 = True  #185 (line in Coconut source)
            if _coconut_case_match_check_1 is True:  #185 (line in Coconut source)
                if state.discardedForTest == static.maxRatio:  #186 (line in Coconut source)
                    return _coconut_tail_call_of(outcome)(nothing)  #187 (line in Coconut source)
                try:  #188 (line in Coconut source)
                    _coconut_tre_check_0 = _run is _coconut_recursive_func_0  #188 (line in Coconut source)
                except _coconut.NameError:  #188 (line in Coconut source)
                    _coconut_tre_check_0 = False  #188 (line in Coconut source)
                if not TYPE_CHECKING and _coconut_tre_check_0:  #188 (line in Coconut source)
                    (prop, static, seed, state,) = (prop, static, seed, _State(  #188 (line in Coconut source)
                        later,  #189 (line in Coconut source)
                        state.successes,  #190 (line in Coconut source)
                        state.discardedForTest + 1,  #191 (line in Coconut source)
                        state.discardedTotal + 1),)  #192 (line in Coconut source)
                    continue  #188 (line in Coconut source)
                else:  #188 (line in Coconut source)
                    return _coconut_tail_call_of(_run)(prop, static, seed, _State(  #188 (line in Coconut source)
                        later,  #189 (line in Coconut source)
                        state.successes,  #190 (line in Coconut source)
                        state.discardedForTest + 1,  #191 (line in Coconut source)
                        state.discardedTotal + 1))  #192 (line in Coconut source)



        # Results:


        if _coconut_case_match_check_1 is False:  #168 (line in Coconut source)
            if TYPE_CHECKING:  #168 (line in Coconut source)
                _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #168 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_1, _coconut.unhandled_data_type(TestPassed, 1)[0] or TestPassed) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.unhandled_data_type(TestFailed, 1)[0] or TestFailed) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.unhandled_data_type(TestDiscarded, 0)[0] or TestDiscarded):  #168 (line in Coconut source)
                    _coconut.match_already_handled()  #168 (line in Coconut source)
                else:  #168 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_case_match_to_1)  #168 (line in Coconut source)
                    _coconut.match_unhandled(_coconut_case_match_to_1)  #168 (line in Coconut source)
                assert not _coconut.isinstance(result, (_coconut.unhandled_data_type(TestPassed, 1)[0] or TestPassed, _coconut.unhandled_data_type(TestFailed, 1)[0] or TestFailed, _coconut.unhandled_data_type(TestDiscarded, 0)[0] or TestDiscarded))  #168 (line in Coconut source)
        return None  #153 (line in Coconut source)
_coconut_recursive_func_0 = _run  #153 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_run)  #153 (line in Coconut source)


class RenderedTestOutcome(_coconut.NamedTuple("RenderedTestOutcome", [("testPassed", 'bool'), ("testOutput", 'str')])):  #199 (line in Coconut source)
    """
    data RenderedTestOutcome = RenderedTestOutcome {testPassed :: Bool, testOutput :: String}
    """  #202 (line in Coconut source)


    __slots__ = ()  #199 (line in Coconut source)
    _coconut_is_data = True  #199 (line in Coconut source)
    __match_args__ = ('testPassed', 'testOutput')  #199 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #199 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #199 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #199 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #199 (line in Coconut source)
    def __eq__(self, other):  #199 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #199 (line in Coconut source)
    def __hash__(self):  #199 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #199 (line in Coconut source)
    if not TYPE_CHECKING:  #199 (line in Coconut source)
        testPassed: bool  #199 (line in Coconut source)
        testOutput: str  #199 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #199 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #199 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #199 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #199 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #199 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (testPassed, testOutput,) = _coconut.data_field_getters(2)  #199 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #199 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('testPassed', 'testOutput'))  #199 (line in Coconut source)

@_coconut_tco  #205 (line in Coconut source)
def renderTestOutcome(  #205 (line in Coconut source)
    verbose: bool,  #206 (line in Coconut source)
    expectFailure: bool,  #207 (line in Coconut source)
    outcome: TestOutcome[T.Any]  #208 (line in Coconut source)
    ) -> RenderedTestOutcome:  #209 (line in Coconut source)
    """
    renderTestOutcome :: Verbose -> ExpectFailure -> TestOutcome () -> RenderedTestOutcome
    -- whether a property did what it should have, and a description, with the
    --  logs of the tests that succeeded if verbose. (Haskell's types Verbose
    --  and ExpectFailure are bools here.)
    """  #215 (line in Coconut source)
    successes = outcome.testSuccesses  #216 (line in Coconut source)
    _coconut_case_match_to_2 = outcome.testFailure  #217 (line in Coconut source)
    _coconut_case_match_check_2 = False  # type: _coconut.bool  #218 (line in Coconut source)
    if TYPE_CHECKING:  #218 (line in Coconut source)
        _coconut_case_match_to_2_orig = _coconut_case_match_to_2  #218 (line in Coconut source)
        _coconut_match_set_name_failure = _coconut.unmatched  #218 (line in Coconut source)
        failure = _coconut.unmatched  #218 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_2, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #218 (line in Coconut source)
        _coconut_match_temp_7 = _coconut_match_fields(_coconut_case_match_to_2, Just, 'Just', 1)  # type: _coconut_matched_fields  #218 (line in Coconut source)
        if _coconut_match_temp_7 is not None:  #218 (line in Coconut source)
            _coconut_match_set_name_failure = _coconut_match_temp_7[0]  #218 (line in Coconut source)
            _coconut_case_match_check_2 = True  #218 (line in Coconut source)
    if _coconut_case_match_check_2:  #218 (line in Coconut source)
        failure = _coconut_match_set_name_failure  #218 (line in Coconut source)
    if _coconut_case_match_check_2 is True:  #218 (line in Coconut source)
        return _coconut_tail_call_of(_rendered)(expectFailure, (  #219 (line in Coconut source)
            _failed_as_expected if expectFailure else _failed  #220 (line in Coconut source)
            )(verbose, outcome, failure, shrinkHistory(failure.failureRun)))  #221 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #222 (line in Coconut source)
        if TYPE_CHECKING:  #222 (line in Coconut source)
            _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #222 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_2, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #222 (line in Coconut source)
            _coconut_match_temp_8 = _coconut_match_fields(_coconut_case_match_to_2, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #222 (line in Coconut source)
            if _coconut_match_temp_8 is not None:  #222 (line in Coconut source)
                _coconut_case_match_check_2 = True  #222 (line in Coconut source)
        if _coconut_case_match_check_2 is True:  #222 (line in Coconut source)
            if expectFailure:  #223 (line in Coconut source)
                every = (  #224 (line in Coconut source)
                    "the test" if len(successes) == 1 else f"all {len(successes)} tests")  #225 (line in Coconut source)
                return _coconut_tail_call_of(_rendered)(False, [  #227 (line in Coconut source)
                    f"Expected failure, but {every} passed",  #228 (line in Coconut source)
                    *(_logs_of(successes) if verbose else []),  #229 (line in Coconut source)
                    _how_to_replay(outcome.testReplaySeed)])  #230 (line in Coconut source)
            if not successes:  #232 (line in Coconut source)
                return _coconut_tail_call_of(_rendered)(  #233 (line in Coconut source)
                    False, ["All tests discarded" + _and_discarded(outcome),])  #234 (line in Coconut source)
            return _coconut_tail_call_of(_rendered)(True, [  #236 (line in Coconut source)
                _how_many(successes) + _and_discarded(outcome),  #237 (line in Coconut source)
                *(_logs_of(successes) if verbose else _label_lines(successes))])  #238 (line in Coconut source)


    if _coconut_case_match_check_2 is False:  #217 (line in Coconut source)
        if TYPE_CHECKING:  #217 (line in Coconut source)
            _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #217 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_2, _coconut.unhandled_data_type(Just, 1)[0] or Just) or _coconut.isinstance(_coconut_case_match_to_2, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #217 (line in Coconut source)
                _coconut.match_already_handled()  #217 (line in Coconut source)
            else:  #217 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_2)  #217 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_2)  #217 (line in Coconut source)
            assert not _coconut.isinstance(outcome.testFailure, (_coconut.unhandled_data_type(Just, 1)[0] or Just, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing))  #217 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(renderTestOutcome)  #205 (line in Coconut source)


def _rendered(passed: bool, lines: T.List[str]) -> RenderedTestOutcome:  #242 (line in Coconut source)
    return RenderedTestOutcome(passed, "\n".join(lines) + "\n")  #243 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_rendered)  #242 (line in Coconut source)


def _failed_as_expected(  #246 (line in Coconut source)
    verbose: bool,  #247 (line in Coconut source)
    outcome: TestOutcome[T.Any],  #248 (line in Coconut source)
    _: Failure,  #249 (line in Coconut source)
    history: _coconut.typing.Sequence[Counterexample]  #250 (line in Coconut source)
    ) -> T.List[str]:  #251 (line in Coconut source)
    return ["expected failure after " + _steps(outcome, history[-1]) + _and_discarded(outcome),  #252 (line in Coconut source)
        str(history[-1].counterexampleError),  #253 (line in Coconut source)
        *(["Logs for failed test run:", _shown_log(history[-1])] if verbose else [])]  #254 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_failed_as_expected)  #246 (line in Coconut source)


def _failed(  #258 (line in Coconut source)
    verbose: bool,  #259 (line in Coconut source)
    outcome: TestOutcome[T.Any],  #260 (line in Coconut source)
    failure: Failure,  #261 (line in Coconut source)
    history: _coconut.typing.Sequence[Counterexample]  #262 (line in Coconut source)
    ) -> T.List[str]:  #263 (line in Coconut source)
    return ["failed after " + _steps(outcome, history[-1]),  #264 (line in Coconut source)
        str(history[-1].counterexampleError), *([  #265 (line in Coconut source)
            "",  #267 (line in Coconut source)
            "Logs for complete shrink history:",  #268 (line in Coconut source)
            "",  #269 (line in Coconut source)
            "\n".join(  #270 (line in Coconut source)
                [_step(x.counterexampleContext) + "\n" + _shown_log(x) for x in history])  #271 (line in Coconut source)
        ] if verbose else ["Logs for failed test run:", _shown_log(history[-1])]),  #273 (line in Coconut source)
        _how_to_replay(failure.failureSeed)]  #274 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_failed)  #258 (line in Coconut source)


def _how_many(successes: _coconut.typing.Sequence[Success[T.Any]]) -> str:  #278 (line in Coconut source)
    return "1 successful test" if len(successes) == 1 else f"{len(successes)} successful tests"  #279 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_how_many)  #278 (line in Coconut source)


def _and_discarded(outcome: TestOutcome[T.Any]) -> str:  #282 (line in Coconut source)
    return f" (discarded {outcome.testDiscarded})" if outcome.testDiscarded else ""  #283 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_and_discarded)  #282 (line in Coconut source)


def _steps(outcome: TestOutcome[T.Any], last: Counterexample) -> str:  #286 (line in Coconut source)
    _coconut_where_n_0 = (  #290 (line in Coconut source)
        last.counterexampleContext.steps  #291 (line in Coconut source)
        if (isinstance)(last.counterexampleContext, Final)  #292 (line in Coconut source)
        else 0)  #293 (line in Coconut source)


    return (  #287 (line in Coconut source)
        f"{_how_many(outcome.testSuccesses)} and " if outcome.testSuccesses else ""  #288 (line in Coconut source)
        ) + ("1 shrink" if _coconut_where_n_0 == 1 else f"{_coconut_where_n_0} shrinks")  #289 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_steps)  #286 (line in Coconut source)


def _how_to_replay(seed: ReplaySeed) -> str:  #297 (line in Coconut source)
    return (f"Use --falsify-replay={show(seed)} to replay.")  #298 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_how_to_replay)  #297 (line in Coconut source)


if TYPE_CHECKING:  #302 (line in Coconut source)
    def _step(execution: Execution) -> str:  #302 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #302 (line in Coconut source)
            if _coconut.isinstance(execution, _coconut.unhandled_data_type(Initial, 0)[0] or Initial) or _coconut.isinstance(execution, _coconut.unhandled_data_type(Shrinking, 1)[0] or Shrinking) or _coconut.isinstance(execution, _coconut.unhandled_data_type(Final, 1)[0] or Final):  #302 (line in Coconut source)
                pass  #302 (line in Coconut source)
            else:  #302 (line in Coconut source)
                _coconut.match_must_be_total(execution)  #302 (line in Coconut source)
        _coconut_case_fields_0 = _coconut_match_fields(None, Initial, 'Initial', 0)  # type: _coconut_matched_fields  #304 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, Shrinking, 'Shrinking', 1)  # type: _coconut_matched_fields  #305 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, Final, 'Final', 1)  # type: _coconut_matched_fields  #306 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(Initial, _coconut.typing.cast(Initial, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #304 (line in Coconut source)
        if _coconut.is_instance(execution, _coconut_case_instance_0):  #304 (line in Coconut source)
            return "Initial counter-example"  #304 (line in Coconut source)
        if _coconut.isinstance(execution, Shrinking):  #305 (line in Coconut source)
            i = _coconut.data_fields_tuple(_coconut.fields_of(Shrinking)(execution))[0]  #305 (line in Coconut source)
            return f"Shrinking step {i}"  #305 (line in Coconut source)
        if _coconut.isinstance(execution, Final):  #306 (line in Coconut source)
            n = _coconut.data_fields_tuple(_coconut.fields_of(Final)(execution))[0]  #306 (line in Coconut source)
            return f"Final counter-example after {n} shrink steps"  #306 (line in Coconut source)


        raise _coconut.NotImplementedError  #302 (line in Coconut source)
else:  #302 (line in Coconut source)
    @_coconut_match_params('1 execution', {"execution": 'Execution', "return": 'str'})  #302 (line in Coconut source)
    def _step(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #302 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #302 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #302 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #302 (line in Coconut source)
        if not _coconut_match_check_0:  #304 (line in Coconut source)
            if _coconut_match_args_len == 1:  #304 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[0]  #304 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_9, Initial if TYPE_CHECKING or _coconut_type(Initial) is _coconut_type else _coconut_checkable(Initial)):  #304 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_fields(_coconut_match_temp_9, Initial, 'Initial', 0)  # type: _coconut_matched_fields  #304 (line in Coconut source)
                    if _coconut_match_temp_10 is not None:  #304 (line in Coconut source)
                        if not _coconut_match_kwargs:  #304 (line in Coconut source)
                            _coconut_match_check_0 = True  #304 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_10 is None:  #304 (line in Coconut source)
                        _coconut_match_check_0 = None  #304 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_9, Initial, 'Initial', 0, ())  #304 (line in Coconut source)
            if _coconut_match_check_0:  #304 (line in Coconut source)

                return "Initial counter-example"  #304 (line in Coconut source)

        if not _coconut_match_check_0:  #305 (line in Coconut source)
            if _coconut_match_args_len == 1:  #305 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[0]  #305 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_11, Shrinking if TYPE_CHECKING or _coconut_type(Shrinking) is _coconut_type else _coconut_checkable(Shrinking)):  #305 (line in Coconut source)
                    _coconut_match_temp_12 = _coconut_match_fields(_coconut_match_temp_11, Shrinking, 'Shrinking', 1)  # type: _coconut_matched_fields  #305 (line in Coconut source)
                    if _coconut_match_temp_12 is not None:  #305 (line in Coconut source)
                        _coconut_match_set_name_i = _coconut_match_temp_12[0]  #305 (line in Coconut source)
                        if not _coconut_match_kwargs:  #305 (line in Coconut source)
                            _coconut_match_check_0 = True  #305 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_12 is None:  #305 (line in Coconut source)
                        _coconut_match_check_0 = None  #305 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_11, Shrinking, 'Shrinking', 1, ())  #305 (line in Coconut source)
            if _coconut_match_check_0:  #305 (line in Coconut source)
                i = _coconut_match_set_name_i  #305 (line in Coconut source)

                return f"Shrinking step {i}"  #305 (line in Coconut source)

        if not _coconut_match_check_0:  #306 (line in Coconut source)
            if _coconut_match_args_len == 1:  #306 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[0]  #306 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_13, Final if TYPE_CHECKING or _coconut_type(Final) is _coconut_type else _coconut_checkable(Final)):  #306 (line in Coconut source)
                    _coconut_match_temp_14 = _coconut_match_fields(_coconut_match_temp_13, Final, 'Final', 1)  # type: _coconut_matched_fields  #306 (line in Coconut source)
                    if _coconut_match_temp_14 is not None:  #306 (line in Coconut source)
                        _coconut_match_set_name_n = _coconut_match_temp_14[0]  #306 (line in Coconut source)
                        if not _coconut_match_kwargs:  #306 (line in Coconut source)
                            _coconut_match_check_0 = True  #306 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_14 is None:  #306 (line in Coconut source)
                        _coconut_match_check_0 = None  #306 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_13, Final, 'Final', 1, ())  #306 (line in Coconut source)
            if _coconut_match_check_0:  #306 (line in Coconut source)
                n = _coconut_match_set_name_n  #306 (line in Coconut source)

                return f"Final counter-example after {n} shrink steps"  #306 (line in Coconut source)



        if not _coconut_match_check_0:  #302 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _step', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #302 (line in Coconut source)




def _logs_of(successes: _coconut.typing.Sequence[Success[T.Any]]) -> T.List[str]:  #309 (line in Coconut source)
    return ["",  #310 (line in Coconut source)
        "Logs for each test run below.",  #311 (line in Coconut source)
        "", *(  #312 (line in Coconut source)
            f"Test {x.successIteration.thisTest}\n" + _render_log(x.successRun.runLog)  #314 (line in Coconut source)
            for x in successes)]  #315 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_logs_of)  #309 (line in Coconut source)


@_coconut_tco  #320 (line in Coconut source)
def _shown_log(example: Counterexample) -> str:  #320 (line in Coconut source)
    return _coconut_tail_call_of(_render_log)(example.counterexampleRun.runLog)  #321 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_shown_log)  #320 (line in Coconut source)


def _render_log(log: Log) -> str:  #324 (line in Coconut source)
    return "".join([_render_entry(x) + "\n" for x in log])  #324 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_render_log)  #324 (line in Coconut source)


if TYPE_CHECKING:  #327 (line in Coconut source)
    def _render_entry(entry: LogEntry) -> str:  #327 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_1() -> None:  #327 (line in Coconut source)
            if _coconut.isinstance(entry, _coconut.unhandled_data_type(Generated, 2)[0] or Generated) or _coconut.isinstance(entry, _coconut.unhandled_data_type(Info, 1)[0] or Info):  #327 (line in Coconut source)
                pass  #327 (line in Coconut source)
            else:  #327 (line in Coconut source)
                _coconut.match_must_be_total(entry)  #327 (line in Coconut source)
        _coconut_case_fields_3 = _coconut_match_fields(None, Generated, 'Generated', 2)  # type: _coconut_matched_fields  #329 (line in Coconut source)
        _coconut_case_fields_4 = _coconut_match_fields(None, Info, 'Info', 1)  # type: _coconut_matched_fields  #332 (line in Coconut source)
        if _coconut.isinstance(entry, Generated):  #329 (line in Coconut source)
            loc = _coconut.data_fields_tuple(_coconut.fields_of(Generated)(entry))[0]  #329 (line in Coconut source)
            x = _coconut.data_fields_tuple(_coconut.fields_of(Generated)(entry))[1]  #329 (line in Coconut source)
            return ("generated " + x + maybe("", lambda loc: " at " + prettySrcLoc(loc), loc))  #330 (line in Coconut source)
        if _coconut.isinstance(entry, Info):  #332 (line in Coconut source)
            msg = _coconut.data_fields_tuple(_coconut.fields_of(Info)(entry))[0]  #332 (line in Coconut source)
            return msg  #332 (line in Coconut source)


        raise _coconut.NotImplementedError  #327 (line in Coconut source)
else:  #327 (line in Coconut source)
    @_coconut_match_params('1 entry', {"entry": 'LogEntry', "return": 'str'})  #327 (line in Coconut source)
    def _render_entry(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #327 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #327 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #327 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #327 (line in Coconut source)
        if not _coconut_match_check_1:  #329 (line in Coconut source)
            if _coconut_match_args_len == 1:  #329 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_match_args[0]  #329 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_15, Generated if TYPE_CHECKING or _coconut_type(Generated) is _coconut_type else _coconut_checkable(Generated)):  #329 (line in Coconut source)
                    _coconut_match_temp_16 = _coconut_match_fields(_coconut_match_temp_15, Generated, 'Generated', 2)  # type: _coconut_matched_fields  #329 (line in Coconut source)
                    if _coconut_match_temp_16 is not None:  #329 (line in Coconut source)
                        _coconut_match_set_name_loc = _coconut_match_temp_16[0]  #329 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_16[1]  #329 (line in Coconut source)
                        if not _coconut_match_kwargs:  #329 (line in Coconut source)
                            _coconut_match_check_1 = True  #329 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_16 is None:  #329 (line in Coconut source)
                        _coconut_match_check_1 = None  #329 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_15, Generated, 'Generated', 2, ())  #329 (line in Coconut source)
            if _coconut_match_check_1:  #329 (line in Coconut source)
                loc = _coconut_match_set_name_loc  #329 (line in Coconut source)
                x = _coconut_match_set_name_x  #329 (line in Coconut source)

                return ("generated " + x + maybe("", lambda loc: " at " + prettySrcLoc(loc), loc))  #330 (line in Coconut source)

        if not _coconut_match_check_1:  #332 (line in Coconut source)
            if _coconut_match_args_len == 1:  #332 (line in Coconut source)
                _coconut_match_temp_17 = _coconut_match_args[0]  #332 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_17, Info if TYPE_CHECKING or _coconut_type(Info) is _coconut_type else _coconut_checkable(Info)):  #332 (line in Coconut source)
                    _coconut_match_temp_18 = _coconut_match_fields(_coconut_match_temp_17, Info, 'Info', 1)  # type: _coconut_matched_fields  #332 (line in Coconut source)
                    if _coconut_match_temp_18 is not None:  #332 (line in Coconut source)
                        _coconut_match_set_name_msg = _coconut_match_temp_18[0]  #332 (line in Coconut source)
                        if not _coconut_match_kwargs:  #332 (line in Coconut source)
                            _coconut_match_check_1 = True  #332 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_18 is None:  #332 (line in Coconut source)
                        _coconut_match_check_1 = None  #332 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_17, Info, 'Info', 1, ())  #332 (line in Coconut source)
            if _coconut_match_check_1:  #332 (line in Coconut source)
                msg = _coconut_match_set_name_msg  #332 (line in Coconut source)

                return msg  #332 (line in Coconut source)



        if not _coconut_match_check_1:  #327 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _render_entry', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_1 is None and _coconut_match_left_out_1)  #327 (line in Coconut source)




def _label_lines(successes: _coconut.typing.Sequence[Success[T.Any]]) -> T.List[str]:  #335 (line in Coconut source)
    """What percentage of the tests have each of the values of each label."""  #336 (line in Coconut source)
    _coconut_where_runs_0 = [x.successRun for x in successes]  #343 (line in Coconut source)


    return [  #337 (line in Coconut source)
        line for name in sorted({name for run in _coconut_where_runs_0 for name in run.runLabels})  #338 (line in Coconut source)
        for line in _label_percentages(name, [  #339 (line in Coconut source)
            run.runLabels.get(name, frozenset()) for run in _coconut_where_runs_0])]  #340 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_label_lines)  #335 (line in Coconut source)


def _label_percentages(name: str, values: _coconut.typing.Sequence[frozenset[str]]) -> T.List[str]:  #346 (line in Coconut source)
    return ["",  #347 (line in Coconut source)
        f"Label {show(name)}:", *(  #348 (line in Coconut source)
            f"  {100 * sum((x in xs for xs in values)) / len(values):8.4f}% {x}"  #350 (line in Coconut source)
            for x in sorted(frozenset().union(*values)))]  #351 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_label_percentages)  #346 (line in Coconut source)


__all__ = [  #356 (line in Coconut source)
    "ReplaySeed",  #357 (line in Coconut source)
    "parseReplaySeed",  #358 (line in Coconut source)
    "Options",  #359 (line in Coconut source)
    "Success",  #360 (line in Coconut source)
    "Failure",  #361 (line in Coconut source)
    "TestOutcome",  #362 (line in Coconut source)
    "falsify",  #363 (line in Coconut source)
    "RenderedTestOutcome",  #364 (line in Coconut source)
    "renderTestOutcome"]  #365 (line in Coconut source)
