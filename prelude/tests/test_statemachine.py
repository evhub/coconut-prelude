#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x6dcd4d7b

# Compiled with Coconut version 3.4.0-post_dev141
# This file was compiled from ../../prelude-source/tests/test_statemachine.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""Tests for Test.StateMachine, with the examples of Haskell's package."""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev141', '39', True)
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



import random  #3 (line in Coconut source)
import re  #4 (line in Coconut source)
import time  #5 (line in Coconut source)
if TYPE_CHECKING:  #6 (line in Coconut source)
    import typing as T  #6 (line in Coconut source)
else:  #6 (line in Coconut source)
    try:  #6 (line in Coconut source)
        T = _coconut.typing  #6 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #6 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #6 (line in Coconut source)

import pytest  #8 (line in Coconut source)

from prelude import IO  #10 (line in Coconut source)
from prelude import Just  #10 (line in Coconut source)
from prelude import nothing  #10 (line in Coconut source)
from prelude import pure  #10 (line in Coconut source)
from prelude import show  #10 (line in Coconut source)
from prelude import unIO  #10 (line in Coconut source)
from prelude.base.deriving import deriving  #13 (line in Coconut source)
from prelude.base.deriving import Read  #13 (line in Coconut source)
from prelude.Data.IORef import atomicModifyIORef  #14 (line in Coconut source)
from prelude.Data.IORef import IORef  #14 (line in Coconut source)
from prelude.Data.IORef import newIORef  #14 (line in Coconut source)
from prelude.Data.IORef import readIORef  #14 (line in Coconut source)
from prelude.Data.IORef import writeIORef  #14 (line in Coconut source)
from prelude.Test.QuickCheck import arbitrary  #15 (line in Coconut source)
from prelude.Test.QuickCheck import asGen  #15 (line in Coconut source)
from prelude.Test.QuickCheck import elements  #15 (line in Coconut source)
from prelude.Test.QuickCheck import frequency  #15 (line in Coconut source)
from prelude.Test.QuickCheck import Gen  #15 (line in Coconut source)
from prelude.Test.QuickCheck import isSuccess  #15 (line in Coconut source)
from prelude.Test.QuickCheck import quickCheckWithResult  #15 (line in Coconut source)
from prelude.Test.QuickCheck import stdArgs  #15 (line in Coconut source)
from prelude.Test.QuickCheck.Monadic import monadicIO  #18 (line in Coconut source)
_coconut_star_import_0 = _coconut_star_import(_coconut.globals(), "prelude.Test.StateMachine")  # NOQA (all of it is tested)  #19 (line in Coconut source)
from prelude.Test.StateMachine import *  # NOQA (all of it is tested)  #19 (line in Coconut source)
_coconut_star_import_0.finish()  # NOQA (all of it is tested)  #19 (line in Coconut source)
from prelude.Test.StateMachine import _coconut_op_U2e_U26_U26  #20 (line in Coconut source)
from prelude.Test.StateMachine import _coconut_op_U2e_U2f_U2f  #20 (line in Coconut source)
from prelude.Test.StateMachine import _coconut_op_U2e_U3c  #20 (line in Coconut source)
from prelude.Test.StateMachine import _coconut_op_U2e_U3d_U3d  #20 (line in Coconut source)
from prelude.Test.StateMachine import _coconut_op_U2e_U3d_U3e  #20 (line in Coconut source)
from prelude.Test.StateMachine import _coconut_op_U2e_U7c_U7c  #20 (line in Coconut source)
from prelude.Test.StateMachine import _coconut_op_U2e_U2f_U3d  #20 (line in Coconut source)
from prelude.Test.StateMachine.BoxDrawer import Close  #29 (line in Coconut source)
from prelude.Test.StateMachine.BoxDrawer import exec_  #29 (line in Coconut source)
from prelude.Test.StateMachine.BoxDrawer import Open  #29 (line in Coconut source)
from prelude.Test.StateMachine.Labelling import classify  #30 (line in Coconut source)
from prelude.Test.StateMachine.Labelling import execCmds  #30 (line in Coconut source)
from prelude.Test.StateMachine.Labelling import maximum  #30 (line in Coconut source)
from prelude.Test.StateMachine.Parallel import linearise  #31 (line in Coconut source)
from prelude.Test.StateMachine.Parallel import parallelSafe  #31 (line in Coconut source)
from prelude.Test.StateMachine.Parallel import shrinkParallelCommands  #31 (line in Coconut source)
from prelude.Test.StateMachine.Parallel import generateParallelCommands  #31 (line in Coconut source)
from prelude.Test.StateMachine.Sequential import cmdNames  #34 (line in Coconut source)
from prelude.Test.StateMachine.Sequential import shrinkCommands  #34 (line in Coconut source)
from prelude.Test.StateMachine.Sequential import showHistory  #34 (line in Coconut source)
from prelude.Test.StateMachine.Types import Command  #37 (line in Coconut source)
from prelude.Test.StateMachine.Types import getUsedVars  #37 (line in Coconut source)
from prelude.Test.StateMachine.Types import History  #37 (line in Coconut source)
from prelude.Test.StateMachine.Types import interleavings  #37 (line in Coconut source)
from prelude.Test.StateMachine.Types import Invocation  #37 (line in Coconut source)
from prelude.Test.StateMachine.Types import operationsPath  #37 (line in Coconut source)
from prelude.Test.StateMachine.Types import Pid  #37 (line in Coconut source)
from prelude.Test.StateMachine.Types import Response  #37 (line in Coconut source)
from prelude.Test.StateMachine.Types import Var  #37 (line in Coconut source)
from prelude.Test.StateMachine.Types.Rank2 import references  #48 (line in Coconut source)
from prelude.Test.StateMachine.Types.Rank2 import fmap as fmap_  #48 (line in Coconut source)
from prelude.tests.helpers import raised  #49 (line in Coconut source)


@_coconut_tco  #52 (line in Coconut source)
def check(prop: T.Any, tests: int=100, seed: int=1) -> T.Any:  #52 (line in Coconut source)
    return _coconut_tail_call_of(unIO)(quickCheckWithResult(  #53 (line in Coconut source)
        stdArgs._replace(chatty=False, maxSuccess=tests, seed=seed), prop))  #54 (line in Coconut source)


# Conditions:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(check)  #52 (line in Coconut source)


def test_logic():  #61 (line in Coconut source)
    assert boolean((_coconut_op_U2e_U26_U26)(((_coconut_op_U2e_U3d_U3d)(1, 1)), ((_coconut_op_U2e_U3c)(2, 3))))  #62 (line in Coconut source)
    assert not boolean((_coconut_op_U2e_U7c_U7c)(((_coconut_op_U2e_U3d_U3d)(1, 2)), False))  #63 (line in Coconut source)
    assert show(logic((_coconut_op_U2e_U2f_U2f)(((_coconut_op_U2e_U3d_U3d)(2, 3)), "two"))) == (  #64 (line in Coconut source)
        'VFalse (AnnotateC "two" (PredicateC (2 :/= 3)))')  #65 (line in Coconut source)
    assert show(logic(member(3, []))) == "VFalse (PredicateC (NotMember 3 []))"  #67 (line in Coconut source)
    assert logic((_coconut_op_U2e_U3d_U3e)(((_coconut_op_U2e_U3d_U3d)(1, 2)), False)) == VTrue()  #68 (line in Coconut source)
    assert (  #69 (line in Coconut source)
        show(logic(forAll([1, 2], lambda x: (_coconut_op_U2e_U3c)(x, 2))))  #70 (line in Coconut source)
        == "VFalse (ForallC 2 (PredicateC (2 :>= 2)))")  #71 (line in Coconut source)
    assert boolean(exists([1, 2], lambda x: (_coconut_op_U2e_U3d_U3d)(x, 2)))  #73 (line in Coconut source)



@_coconut_tco  #76 (line in Coconut source)
def _conditions(n: int, r: T.Any) -> T.Any:  #76 (line in Coconut source)
    return _coconut_tail_call_of(r.choice([  #77 (line in Coconut source)
        lambda: r.random() < 0.5, lambda: (_coconut_op_U2e_U3d_U3d)(  #78 (line in Coconut source)
        r.randint(0, 2), r.randint(0, 2)),  #79 (line in Coconut source)
        lambda: Not(_conditions(n // 2, r)), lambda: (_coconut_op_U2e_U26_U26)(  #80 (line in Coconut source)
        _conditions(n // 2, r), _conditions(n // 2, r)), lambda: (_coconut_op_U2e_U7c_U7c)(  #81 (line in Coconut source)
        _conditions(n // 2, r), _conditions(n // 2, r)), lambda: (_coconut_op_U2e_U3d_U3e)(  #82 (line in Coconut source)
        _conditions(n // 2, r), _conditions(n // 2, r)),  #83 (line in Coconut source)
        lambda: _over(forAll, _conditions(n // 2, r)),  #84 (line in Coconut source)
        lambda: _over(exists, _conditions(n // 2, r))  #85 (line in Coconut source)
        ][:2 if n <= 0 else None]))()  #86 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_conditions)  #76 (line in Coconut source)


@_coconut_tco  #89 (line in Coconut source)
def _over(quantifier: T.Any, l: T.Any) -> T.Any:  #89 (line in Coconut source)
    return _coconut_tail_call_of(quantifier)(  #89 (line in Coconut source)
        [1, 2], lambda x: (_coconut_op_U2e_U26_U26)(l, ((_coconut_op_U2e_U2f_U3d)(x, 3))))  #90 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_over)  #89 (line in Coconut source)


def test_negation():  #94 (line in Coconut source)
    conditions = [_conditions(20, random.Random(seed)) for seed in range(200)]  #95 (line in Coconut source)
    assert all((boolean(strongNeg(l)) != boolean(l) for l in conditions))  #96 (line in Coconut source)



def test_annotations():  #99 (line in Coconut source)
    l = (_coconut_op_U2e_U26_U26)(((_coconut_op_U2e_U2f_U2f)(((_coconut_op_U2e_U3d_U3d)(1, 1)), "a")), ((_coconut_op_U2e_U7c_U7c)(((_coconut_op_U2e_U2f_U2f)(((_coconut_op_U2e_U3d_U3d)(1, 2)), "b")), ((_coconut_op_U2e_U2f_U2f)(((_coconut_op_U2e_U3d_U3d)(2, 2)), "c")))))  #100 (line in Coconut source)
    assert gatherAnnotations(l) == ["a", "c"]  #101 (line in Coconut source)
    assert gatherAnnotations((_coconut_op_U2e_U26_U26)(l, False)) == []  #102 (line in Coconut source)



@_coconut_tco  #105 (line in Coconut source)
def _deep(n: int) -> T.Any:  #105 (line in Coconut source)
    if n:  #105 (line in Coconut source)
        return _coconut_tail_call_of(exists)([n,], lambda m: (_coconut_op_U2e_U26_U26)(((_coconut_op_U2e_U3d_U3d)(m, m)), _deep(m - 1)))  #105 (line in Coconut source)
    return _coconut_tail_call_of(Top)()  #105 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_deep)  #105 (line in Coconut source)


def test_deep_conditions():  #108 (line in Coconut source)
    assert boolean(_deep(5000))  #109 (line in Coconut source)


# Measuring 4 liters with jugs of 3 and 5:



class _coconut_union_Pour(_coconut.union_base):  #115 (line in Coconut source)
    __slots__ = ()  #115 (line in Coconut source)
    if TYPE_CHECKING:  #115 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[FillBig], _coconut.typing.Type[FillSmall], _coconut.typing.Type[EmptyBig], _coconut.typing.Type[EmptySmall], _coconut.typing.Type[SmallIntoBig], _coconut.typing.Type[BigIntoSmall]], ...]]'  #115 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Pour]]'  #115 (line in Coconut source)
    else:  #115 (line in Coconut source)
        _coconut_union_variants = ('FillBig', 'FillSmall', 'EmptyBig', 'EmptySmall', 'SmallIntoBig', 'BigIntoSmall')  #115 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_Pour = _coconut.class_named(_coconut_py_str('Pour'))(_coconut_union_Pour)  #115 (line in Coconut source)
class FillBig(_coconut_union_Pour, _coconut.collections.namedtuple("FillBig", ()), _coconut.union_variant):  #116 (line in Coconut source)
    __slots__ = ()  #116 (line in Coconut source)
    _coconut_is_data = True  #116 (line in Coconut source)
    __match_args__ = ()  #116 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #116 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #116 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #116 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #116 (line in Coconut source)
    def __eq__(self, other):  #116 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #116 (line in Coconut source)
    def __hash__(self):  #116 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #116 (line in Coconut source)
    if not TYPE_CHECKING:  #116 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #116 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #116 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #116 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #116 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #116 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #116 (line in Coconut source)

class FillSmall(_coconut_union_Pour, _coconut.collections.namedtuple("FillSmall", ()), _coconut.union_variant):  #117 (line in Coconut source)
    __slots__ = ()  #117 (line in Coconut source)
    _coconut_is_data = True  #117 (line in Coconut source)
    __match_args__ = ()  #117 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #117 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #117 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #117 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #117 (line in Coconut source)
    def __eq__(self, other):  #117 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #117 (line in Coconut source)
    def __hash__(self):  #117 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #117 (line in Coconut source)
    if not TYPE_CHECKING:  #117 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #117 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #117 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #117 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #117 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #117 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #117 (line in Coconut source)

class EmptyBig(_coconut_union_Pour, _coconut.collections.namedtuple("EmptyBig", ()), _coconut.union_variant):  #118 (line in Coconut source)
    __slots__ = ()  #118 (line in Coconut source)
    _coconut_is_data = True  #118 (line in Coconut source)
    __match_args__ = ()  #118 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #118 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #118 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #118 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #118 (line in Coconut source)
    def __eq__(self, other):  #118 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #118 (line in Coconut source)
    def __hash__(self):  #118 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #118 (line in Coconut source)
    if not TYPE_CHECKING:  #118 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #118 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #118 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #118 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #118 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #118 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #118 (line in Coconut source)

class EmptySmall(_coconut_union_Pour, _coconut.collections.namedtuple("EmptySmall", ()), _coconut.union_variant):  #119 (line in Coconut source)
    __slots__ = ()  #119 (line in Coconut source)
    _coconut_is_data = True  #119 (line in Coconut source)
    __match_args__ = ()  #119 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #119 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #119 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #119 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #119 (line in Coconut source)
    def __eq__(self, other):  #119 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #119 (line in Coconut source)
    def __hash__(self):  #119 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #119 (line in Coconut source)
    if not TYPE_CHECKING:  #119 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #119 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #119 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #119 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #119 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #119 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #119 (line in Coconut source)

class SmallIntoBig(_coconut_union_Pour, _coconut.collections.namedtuple("SmallIntoBig", ()), _coconut.union_variant):  #120 (line in Coconut source)
    __slots__ = ()  #120 (line in Coconut source)
    _coconut_is_data = True  #120 (line in Coconut source)
    __match_args__ = ()  #120 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #120 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #120 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #120 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #120 (line in Coconut source)
    def __eq__(self, other):  #120 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #120 (line in Coconut source)
    def __hash__(self):  #120 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #120 (line in Coconut source)
    if not TYPE_CHECKING:  #120 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #120 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #120 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #120 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #120 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #120 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #120 (line in Coconut source)

class BigIntoSmall(_coconut_union_Pour, _coconut.collections.namedtuple("BigIntoSmall", ()), _coconut.union_variant):  #121 (line in Coconut source)
    __slots__ = ()  #121 (line in Coconut source)
    _coconut_is_data = True  #121 (line in Coconut source)
    __match_args__ = ()  #121 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #121 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #121 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #121 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #121 (line in Coconut source)
    def __eq__(self, other):  #121 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #121 (line in Coconut source)
    def __hash__(self):  #121 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #121 (line in Coconut source)
    if not TYPE_CHECKING:  #121 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #121 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #121 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #121 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #121 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #121 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #121 (line in Coconut source)



if TYPE_CHECKING:  #115 (line in Coconut source)
    Pour: _coconut.typing.TypeAlias = FillBig | FillSmall | EmptyBig | EmptySmall | SmallIntoBig | BigIntoSmall  #115 (line in Coconut source)
else:  #115 (line in Coconut source)
    _coconut_union_Pour.__union_variants__ = (FillBig, FillSmall, EmptyBig, EmptySmall, SmallIntoBig, BigIntoSmall)  #115 (line in Coconut source)
    _coconut_union_Pour.__union__ = _coconut_union_Pour  #115 (line in Coconut source)
    Pour = _coconut_union_Pour  #115 (line in Coconut source)

class Jugs(_coconut.NamedTuple("Jugs", [("big", 'int'), ("small", 'int')])):  #124 (line in Coconut source)
    __slots__ = ()  #124 (line in Coconut source)
    _coconut_is_data = True  #124 (line in Coconut source)
    __match_args__ = ('big', 'small')  #124 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #124 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #124 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #124 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #124 (line in Coconut source)
    def __eq__(self, other):  #124 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #124 (line in Coconut source)
    def __hash__(self):  #124 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #124 (line in Coconut source)
    if not TYPE_CHECKING:  #124 (line in Coconut source)
        big: int  #124 (line in Coconut source)
        small: int  #124 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #124 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #124 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #124 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #124 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #124 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (big, small,) = _coconut.data_field_getters(2)  #124 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #124 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('big', 'small'))  #124 (line in Coconut source)


if TYPE_CHECKING:  #127 (line in Coconut source)
    def poured(m: Jugs, cmd: Pour, resp: T.Any) -> Jugs:  #127 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #127 (line in Coconut source)
            if _coconut.isinstance(m, Jugs):  #127 (line in Coconut source)
                if _coconut.isinstance(cmd, FillBig) or _coconut.isinstance(cmd, FillSmall) or _coconut.isinstance(cmd, EmptyBig) or _coconut.isinstance(cmd, EmptySmall) or _coconut.isinstance(cmd, SmallIntoBig) or _coconut.isinstance(cmd, BigIntoSmall):  #127 (line in Coconut source)
                    pass  #127 (line in Coconut source)
                else:  #127 (line in Coconut source)
                    _coconut.match_must_be_total(cmd)  #127 (line in Coconut source)
            else:  #127 (line in Coconut source)
                _coconut.match_must_be_total(m)  #127 (line in Coconut source)
        if _coconut.isinstance(m, Jugs) and _coconut.isinstance(cmd, FillBig):  #129 (line in Coconut source)
            _coconut_case_small_0 = m.small  #129 (line in Coconut source)
            return Jugs(5, _coconut_case_small_0)  #129 (line in Coconut source)
        if _coconut.isinstance(m, Jugs) and _coconut.isinstance(cmd, FillSmall):  #130 (line in Coconut source)
            _coconut_case_big_0 = m.big  #130 (line in Coconut source)
            return Jugs(_coconut_case_big_0, 3)  #130 (line in Coconut source)
        if _coconut.isinstance(m, Jugs) and _coconut.isinstance(cmd, EmptyBig):  #131 (line in Coconut source)
            _coconut_case_small_1 = m.small  #131 (line in Coconut source)
            return Jugs(0, _coconut_case_small_1)  #131 (line in Coconut source)
        if _coconut.isinstance(m, Jugs) and _coconut.isinstance(cmd, EmptySmall):  #132 (line in Coconut source)
            _coconut_case_big_1 = m.big  #132 (line in Coconut source)
            return Jugs(_coconut_case_big_1, 0)  #132 (line in Coconut source)
        if _coconut.isinstance(m, Jugs) and _coconut.isinstance(cmd, SmallIntoBig):  #133 (line in Coconut source)
            _coconut_case_big_2 = m.big  #133 (line in Coconut source)
            _coconut_case_small_2 = m.small  #133 (line in Coconut source)
            _coconut_case_after_0 = min(5, _coconut_case_big_2 + _coconut_case_small_2)  #134 (line in Coconut source)
            return Jugs(_coconut_case_after_0, _coconut_case_small_2 - (_coconut_case_after_0 - _coconut_case_big_2))  #135 (line in Coconut source)
        if _coconut.isinstance(m, Jugs) and _coconut.isinstance(cmd, BigIntoSmall):  #136 (line in Coconut source)
            _coconut_case_big_3 = m.big  #136 (line in Coconut source)
            _coconut_case_small_3 = m.small  #136 (line in Coconut source)
            _coconut_case_after_1 = min(3, _coconut_case_big_3 + _coconut_case_small_3)  #137 (line in Coconut source)
            return Jugs(_coconut_case_big_3 - (_coconut_case_after_1 - _coconut_case_small_3), _coconut_case_after_1)  #138 (line in Coconut source)


        raise _coconut.NotImplementedError  #127 (line in Coconut source)
else:  #127 (line in Coconut source)
    @_coconut_match_params('3 m, cmd, resp', {"m": 'Jugs', "cmd": 'Pour', "resp": 'T.Any', "return": 'Jugs'})  #127 (line in Coconut source)
    def poured(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #127 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #127 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #127 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #127 (line in Coconut source)
        if not _coconut_match_check_0:  #129 (line in Coconut source)
            if not TYPE_CHECKING:  #129 (line in Coconut source)
                _coconut_case_fact_0 = (_coconut.isinstance(_coconut_match_args[0], Jugs if TYPE_CHECKING or _coconut_type(Jugs) is _coconut_type else _coconut_checkable(Jugs))) if _coconut_match_args_len == 3 else False  #129 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0:  #129 (line in Coconut source)
                if _coconut_match_args_len == 3:  #129 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_match_args[0]  #129 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_args[1]  #129 (line in Coconut source)
                    if ((not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_0, Jugs if TYPE_CHECKING or _coconut_type(Jugs) is _coconut_type else _coconut_checkable(Jugs)))) and (_coconut.isinstance(_coconut_match_temp_1, FillBig if TYPE_CHECKING or _coconut_type(FillBig) is _coconut_type else _coconut_checkable(FillBig))):  #129 (line in Coconut source)
                        _coconut_match_temp_2 = _coconut_match_temp_0 if _coconut_type(_coconut_match_temp_0) is Jugs and _coconut.len(_coconut_match_temp_0) == 2 else _coconut_match_data_fields(_coconut_match_temp_0, Jugs, 'Jugs', 2)  #129 (line in Coconut source)
                        _coconut_match_temp_3 = _coconut_match_temp_1 if _coconut_type(_coconut_match_temp_1) is FillBig and _coconut.len(_coconut_match_temp_1) == 0 else _coconut_match_data_fields(_coconut_match_temp_1, FillBig, 'FillBig', 0)  #129 (line in Coconut source)
                        if (_coconut_match_temp_2 is not None) and (_coconut_match_temp_3 is not None):  #129 (line in Coconut source)
                            _coconut_match_set_name_small = _coconut_match_temp_2[1]  #129 (line in Coconut source)
                            if not _coconut_match_kwargs:  #129 (line in Coconut source)
                                _coconut_match_check_0 = True  #129 (line in Coconut source)
                if _coconut_match_check_0:  #129 (line in Coconut source)
                    small = _coconut_match_set_name_small  #129 (line in Coconut source)

                    return Jugs(5, small)  #129 (line in Coconut source)

        if not _coconut_match_check_0:  #130 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0:  #130 (line in Coconut source)
                if _coconut_match_args_len == 3:  #130 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_args[0]  #130 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_args[1]  #130 (line in Coconut source)
                    if ((not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_4, Jugs if TYPE_CHECKING or _coconut_type(Jugs) is _coconut_type else _coconut_checkable(Jugs)))) and (_coconut.isinstance(_coconut_match_temp_5, FillSmall if TYPE_CHECKING or _coconut_type(FillSmall) is _coconut_type else _coconut_checkable(FillSmall))):  #130 (line in Coconut source)
                        _coconut_match_temp_6 = _coconut_match_temp_4 if _coconut_type(_coconut_match_temp_4) is Jugs and _coconut.len(_coconut_match_temp_4) == 2 else _coconut_match_data_fields(_coconut_match_temp_4, Jugs, 'Jugs', 2)  #130 (line in Coconut source)
                        _coconut_match_temp_7 = _coconut_match_temp_5 if _coconut_type(_coconut_match_temp_5) is FillSmall and _coconut.len(_coconut_match_temp_5) == 0 else _coconut_match_data_fields(_coconut_match_temp_5, FillSmall, 'FillSmall', 0)  #130 (line in Coconut source)
                        if (_coconut_match_temp_6 is not None) and (_coconut_match_temp_7 is not None):  #130 (line in Coconut source)
                            _coconut_match_set_name_big = _coconut_match_temp_6[0]  #130 (line in Coconut source)
                            if not _coconut_match_kwargs:  #130 (line in Coconut source)
                                _coconut_match_check_0 = True  #130 (line in Coconut source)
                if _coconut_match_check_0:  #130 (line in Coconut source)
                    big = _coconut_match_set_name_big  #130 (line in Coconut source)

                    return Jugs(big, 3)  #130 (line in Coconut source)

        if not _coconut_match_check_0:  #131 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0:  #131 (line in Coconut source)
                if _coconut_match_args_len == 3:  #131 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_args[0]  #131 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_args[1]  #131 (line in Coconut source)
                    if ((not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_8, Jugs if TYPE_CHECKING or _coconut_type(Jugs) is _coconut_type else _coconut_checkable(Jugs)))) and (_coconut.isinstance(_coconut_match_temp_9, EmptyBig if TYPE_CHECKING or _coconut_type(EmptyBig) is _coconut_type else _coconut_checkable(EmptyBig))):  #131 (line in Coconut source)
                        _coconut_match_temp_10 = _coconut_match_temp_8 if _coconut_type(_coconut_match_temp_8) is Jugs and _coconut.len(_coconut_match_temp_8) == 2 else _coconut_match_data_fields(_coconut_match_temp_8, Jugs, 'Jugs', 2)  #131 (line in Coconut source)
                        _coconut_match_temp_11 = _coconut_match_temp_9 if _coconut_type(_coconut_match_temp_9) is EmptyBig and _coconut.len(_coconut_match_temp_9) == 0 else _coconut_match_data_fields(_coconut_match_temp_9, EmptyBig, 'EmptyBig', 0)  #131 (line in Coconut source)
                        if (_coconut_match_temp_10 is not None) and (_coconut_match_temp_11 is not None):  #131 (line in Coconut source)
                            _coconut_match_set_name_small = _coconut_match_temp_10[1]  #131 (line in Coconut source)
                            if not _coconut_match_kwargs:  #131 (line in Coconut source)
                                _coconut_match_check_0 = True  #131 (line in Coconut source)
                if _coconut_match_check_0:  #131 (line in Coconut source)
                    small = _coconut_match_set_name_small  #131 (line in Coconut source)

                    return Jugs(0, small)  #131 (line in Coconut source)

        if not _coconut_match_check_0:  #132 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0:  #132 (line in Coconut source)
                if _coconut_match_args_len == 3:  #132 (line in Coconut source)
                    _coconut_match_temp_12 = _coconut_match_args[0]  #132 (line in Coconut source)
                    _coconut_match_temp_13 = _coconut_match_args[1]  #132 (line in Coconut source)
                    if ((not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_12, Jugs if TYPE_CHECKING or _coconut_type(Jugs) is _coconut_type else _coconut_checkable(Jugs)))) and (_coconut.isinstance(_coconut_match_temp_13, EmptySmall if TYPE_CHECKING or _coconut_type(EmptySmall) is _coconut_type else _coconut_checkable(EmptySmall))):  #132 (line in Coconut source)
                        _coconut_match_temp_14 = _coconut_match_temp_12 if _coconut_type(_coconut_match_temp_12) is Jugs and _coconut.len(_coconut_match_temp_12) == 2 else _coconut_match_data_fields(_coconut_match_temp_12, Jugs, 'Jugs', 2)  #132 (line in Coconut source)
                        _coconut_match_temp_15 = _coconut_match_temp_13 if _coconut_type(_coconut_match_temp_13) is EmptySmall and _coconut.len(_coconut_match_temp_13) == 0 else _coconut_match_data_fields(_coconut_match_temp_13, EmptySmall, 'EmptySmall', 0)  #132 (line in Coconut source)
                        if (_coconut_match_temp_14 is not None) and (_coconut_match_temp_15 is not None):  #132 (line in Coconut source)
                            _coconut_match_set_name_big = _coconut_match_temp_14[0]  #132 (line in Coconut source)
                            if not _coconut_match_kwargs:  #132 (line in Coconut source)
                                _coconut_match_check_0 = True  #132 (line in Coconut source)
                if _coconut_match_check_0:  #132 (line in Coconut source)
                    big = _coconut_match_set_name_big  #132 (line in Coconut source)

                    return Jugs(big, 0)  #132 (line in Coconut source)

        if not _coconut_match_check_0:  #133 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0:  #133 (line in Coconut source)
                if _coconut_match_args_len == 3:  #133 (line in Coconut source)
                    _coconut_match_temp_16 = _coconut_match_args[0]  #133 (line in Coconut source)
                    _coconut_match_temp_17 = _coconut_match_args[1]  #133 (line in Coconut source)
                    if ((not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_16, Jugs if TYPE_CHECKING or _coconut_type(Jugs) is _coconut_type else _coconut_checkable(Jugs)))) and (_coconut.isinstance(_coconut_match_temp_17, SmallIntoBig if TYPE_CHECKING or _coconut_type(SmallIntoBig) is _coconut_type else _coconut_checkable(SmallIntoBig))):  #133 (line in Coconut source)
                        _coconut_match_temp_18 = _coconut_match_temp_16 if _coconut_type(_coconut_match_temp_16) is Jugs and _coconut.len(_coconut_match_temp_16) == 2 else _coconut_match_data_fields(_coconut_match_temp_16, Jugs, 'Jugs', 2)  #133 (line in Coconut source)
                        _coconut_match_temp_19 = _coconut_match_temp_17 if _coconut_type(_coconut_match_temp_17) is SmallIntoBig and _coconut.len(_coconut_match_temp_17) == 0 else _coconut_match_data_fields(_coconut_match_temp_17, SmallIntoBig, 'SmallIntoBig', 0)  #133 (line in Coconut source)
                        if (_coconut_match_temp_18 is not None) and (_coconut_match_temp_19 is not None):  #133 (line in Coconut source)
                            _coconut_match_set_name_big = _coconut_match_temp_18[0]  #133 (line in Coconut source)
                            _coconut_match_set_name_small = _coconut_match_temp_18[1]  #133 (line in Coconut source)
                            if not _coconut_match_kwargs:  #133 (line in Coconut source)
                                _coconut_match_check_0 = True  #133 (line in Coconut source)
                if _coconut_match_check_0:  #133 (line in Coconut source)
                    big = _coconut_match_set_name_big  #133 (line in Coconut source)
                    small = _coconut_match_set_name_small  #133 (line in Coconut source)

                    after = min(5, big + small)  #134 (line in Coconut source)
                    return Jugs(after, small - (after - big))  #135 (line in Coconut source)

        if not _coconut_match_check_0:  #136 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0:  #136 (line in Coconut source)
                if _coconut_match_args_len == 3:  #136 (line in Coconut source)
                    _coconut_match_temp_20 = _coconut_match_args[0]  #136 (line in Coconut source)
                    _coconut_match_temp_21 = _coconut_match_args[1]  #136 (line in Coconut source)
                    if ((not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_20, Jugs if TYPE_CHECKING or _coconut_type(Jugs) is _coconut_type else _coconut_checkable(Jugs)))) and (_coconut.isinstance(_coconut_match_temp_21, BigIntoSmall if TYPE_CHECKING or _coconut_type(BigIntoSmall) is _coconut_type else _coconut_checkable(BigIntoSmall))):  #136 (line in Coconut source)
                        _coconut_match_temp_22 = _coconut_match_temp_20 if _coconut_type(_coconut_match_temp_20) is Jugs and _coconut.len(_coconut_match_temp_20) == 2 else _coconut_match_data_fields(_coconut_match_temp_20, Jugs, 'Jugs', 2)  #136 (line in Coconut source)
                        _coconut_match_temp_23 = _coconut_match_temp_21 if _coconut_type(_coconut_match_temp_21) is BigIntoSmall and _coconut.len(_coconut_match_temp_21) == 0 else _coconut_match_data_fields(_coconut_match_temp_21, BigIntoSmall, 'BigIntoSmall', 0)  #136 (line in Coconut source)
                        if (_coconut_match_temp_22 is not None) and (_coconut_match_temp_23 is not None):  #136 (line in Coconut source)
                            _coconut_match_set_name_big = _coconut_match_temp_22[0]  #136 (line in Coconut source)
                            _coconut_match_set_name_small = _coconut_match_temp_22[1]  #136 (line in Coconut source)
                            if not _coconut_match_kwargs:  #136 (line in Coconut source)
                                _coconut_match_check_0 = True  #136 (line in Coconut source)
                if _coconut_match_check_0:  #136 (line in Coconut source)
                    big = _coconut_match_set_name_big  #136 (line in Coconut source)
                    small = _coconut_match_set_name_small  #136 (line in Coconut source)

                    after = min(3, big + small)  #137 (line in Coconut source)
                    return Jugs(big - (after - small), after)  #138 (line in Coconut source)



        if _coconut_match_check_0 is False:  #127 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def poured', _coconut_match_args, _coconut_match_kwargs)  #127 (line in Coconut source)




_POURS: T.List[Pour] = [  #141 (line in Coconut source)
    FillBig(), FillSmall(), EmptyBig(), EmptySmall(), SmallIntoBig(), BigIntoSmall()]  #142 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #141 (line in Coconut source)

jugs: StateMachine[Jugs, Pour, T.Any] = StateMachine(  #145 (line in Coconut source)
    initModel=Jugs(0, 0),  #146 (line in Coconut source)
    transition=poured,  #147 (line in Coconut source)
    precondition=lambda m, cmd: Top(),  #148 (line in Coconut source)
    postcondition=lambda m, cmd, resp: (_coconut_op_U2e_U2f_U3d)(poured(m, cmd, resp).big, 4),  #149 (line in Coconut source)
    generator=lambda m: elements(_POURS),  #150 (line in Coconut source)
    semantics=lambda cmd: pure(()),  #151 (line in Coconut source)
    mock=lambda m, cmd: pure(()))  #152 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #145 (line in Coconut source)


@_coconut_tco  #156 (line in Coconut source)
def _sequential(sm: T.Any) -> T.Any:  #156 (line in Coconut source)
    def _coconut_lambda_builder_0(_coconut_lambda_locals_0, _coconut_lambda_refs_0):  #156 (line in Coconut source)
        if TYPE_CHECKING:  #156 (line in Coconut source)
            cmds = _coconut.typing.cast(_coconut.typing.Any, None)  #156 (line in Coconut source)
        else:  #156 (line in Coconut source)
            try: cmds = _coconut_lambda_locals_0['cmds'] if 'cmds' in _coconut_lambda_locals_0 else _coconut_lambda_refs_0()[0]()  #156 (line in Coconut source)
            except _coconut.NameError: pass  #156 (line in Coconut source)
        if TYPE_CHECKING:  #156 (line in Coconut source)
            _coconut_lambda_0 = (  #158 (line in Coconut source)
                lambda _coconut_lambda_arg_0: ([((  #157 (line in Coconut source)
                    prettyCommands(sm, hist, checkCommandNames(cmds, isOK(reason))))) for  #158 (line in Coconut source)
                [hist, _coconut_wildcard, reason] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #157 (line in Coconut source)
        else:  #156 (line in Coconut source)
            @_coconut_tco  #156 (line in Coconut source)
            @_coconut_match_params('1 _coconut_match_arg_0')  #156 (line in Coconut source)
            def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #156 (line in Coconut source)
                if TYPE_CHECKING:  #156 (line in Coconut source)
                    _coconut_match_set_name_hist = _coconut.unmatched  #156 (line in Coconut source)
                    _coconut_match_set_name_reason = _coconut.unmatched  #156 (line in Coconut source)
                    hist = _coconut.unmatched  #156 (line in Coconut source)
                    reason = _coconut.unmatched  #156 (line in Coconut source)
                _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #158 (line in Coconut source)

                _coconut_match_args_len = _coconut.len(_coconut_match_args)  #156 (line in Coconut source)
                if not (_coconut_match_args_len == 1):  #156 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((hist, _, reason))', _coconut_match_args, _coconut_match_kwargs)  #156 (line in Coconut source)
                _coconut_match_temp_24 = _coconut_match_args[0]  #156 (line in Coconut source)
                if not (((_coconut.isinstance(_coconut_match_temp_24, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_24, _coconut.list) or _coconut.isinstance(_coconut_match_temp_24, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_24, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_24) == 3)):  #156 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((hist, _, reason))', _coconut_match_args, _coconut_match_kwargs)  #156 (line in Coconut source)
                _coconut_match_set_name_hist = _coconut_match_temp_24[0]  #156 (line in Coconut source)
                _coconut_match_set_name_reason = _coconut_match_temp_24[2]  #156 (line in Coconut source)
                if _coconut_match_kwargs:  #156 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((hist, _, reason))', _coconut_match_args, _coconut_match_kwargs)  #156 (line in Coconut source)
                hist = _coconut_match_set_name_hist  #156 (line in Coconut source)
                reason = _coconut_match_set_name_reason  #156 (line in Coconut source)
                if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_24, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_24, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_24, _coconut.str_like_types)):  #156 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((hist, _, reason))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #156 (line in Coconut source)
                return _coconut_tail_call_of(prettyCommands)(sm, hist, checkCommandNames(cmds, isOK(reason)))  #158 (line in Coconut source)

        return _coconut_lambda_0  #156 (line in Coconut source)
    return _coconut_tail_call_of(forAllCommands)(sm, nothing, lambda cmds: monadicIO(  #156 (line in Coconut source)
        runCommands(sm, cmds).__bind__(((lambda _coconut_lambda_arg_0: ([((  #157 (line in Coconut source)
            prettyCommands(sm, hist, checkCommandNames(cmds, isOK(reason))))) for  #158 (line in Coconut source)
        [hist, _coconut_wildcard, reason] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_builder_0(_coconut.locals(), TYPE_CHECKING or (lambda: (lambda: cmds, )))))))  #157 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_sequential)  #156 (line in Coconut source)


def test_die_hard(capsys):  #163 (line in Coconut source)
    result = check(_sequential(jugs), 1000)  #164 (line in Coconut source)
    assert not isSuccess(result)  #165 (line in Coconut source)
    printed = capsys.readouterr().out  #166 (line in Coconut source)
    # the shortest way takes 6 steps, which shrinking (that only leaves commands out) can miss
    steps = re.findall(r"== (\w+) ==>", printed)  #168 (line in Coconut source)
    assert len(steps) >= 6  #169 (line in Coconut source)
    assert steps[-1] in ("BigIntoSmall", "SmallIntoBig")  #170 (line in Coconut source)



def test_shown_history():  #173 (line in Coconut source)
    hist = History([  #174 (line in Coconut source)
        (Pid(0), Invocation(FillBig(), [])),  #175 (line in Coconut source)
        (Pid(0), Response(())),  #176 (line in Coconut source)
        (Pid(0), Invocation(BigIntoSmall(), [])),  #177 (line in Coconut source)
        (Pid(0), Response(()))])  #178 (line in Coconut source)
    assert showHistory(jugs, hist) == """
Jugs 0 0

   == FillBig ==> () [ 0 ]

-Jugs 0 0
+Jugs 5 0

   == BigIntoSmall ==> () [ 0 ]

-Jugs 5 0
+Jugs 2 3

"""  #193 (line in Coconut source)


# References to memory:



@deriving(Read)  #199 (line in Coconut source)
@_coconut.class_named(_coconut_py_str('Memory'))  #200 (line in Coconut source)
class _coconut_union_Memory(_coconut.union_base):  #200 (line in Coconut source)
    __slots__ = ()  #200 (line in Coconut source)
    if TYPE_CHECKING:  #200 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[Create], _coconut.typing.Type[ReadRef], _coconut.typing.Type[Write], _coconut.typing.Type[Increment]], ...]]'  #200 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Memory]]'  #200 (line in Coconut source)
    else:  #200 (line in Coconut source)
        _coconut_union_variants = ('Create', 'ReadRef', 'Write', 'Increment')  #200 (line in Coconut source)
class Create(_coconut_union_Memory, _coconut.collections.namedtuple("Create", ()), _coconut.union_variant):  #201 (line in Coconut source)
    __slots__ = ()  #201 (line in Coconut source)
    _coconut_is_data = True  #201 (line in Coconut source)
    __match_args__ = ()  #201 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #201 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #201 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #201 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #201 (line in Coconut source)
    def __eq__(self, other):  #201 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #201 (line in Coconut source)
    def __hash__(self):  #201 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #201 (line in Coconut source)
    if not TYPE_CHECKING:  #201 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #201 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #201 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #201 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #201 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #201 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #201 (line in Coconut source)

class ReadRef(_coconut_union_Memory, _coconut.NamedTuple("ReadRef", [("ref", 'Reference[Opaque[IORef[int]]]')]), _coconut.union_variant):  #202 (line in Coconut source)
    __slots__ = ()  #202 (line in Coconut source)
    _coconut_is_data = True  #202 (line in Coconut source)
    __match_args__ = ('ref',)  #202 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #202 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #202 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #202 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #202 (line in Coconut source)
    def __eq__(self, other):  #202 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #202 (line in Coconut source)
    def __hash__(self):  #202 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #202 (line in Coconut source)
    if not TYPE_CHECKING:  #202 (line in Coconut source)
        ref: Reference[Opaque[IORef[int]]]  #202 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #202 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #202 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #202 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #202 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #202 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (ref,) = _coconut.data_field_getters(1)  #202 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #202 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('ref',))  #202 (line in Coconut source)
class Write(_coconut_union_Memory, _coconut.NamedTuple("Write", [("ref", 'Reference[Opaque[IORef[int]]]'), ("x", 'int')]), _coconut.union_variant):  #203 (line in Coconut source)
    __slots__ = ()  #203 (line in Coconut source)
    _coconut_is_data = True  #203 (line in Coconut source)
    __match_args__ = ('ref', 'x')  #203 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #203 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #203 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #203 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #203 (line in Coconut source)
    def __eq__(self, other):  #203 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #203 (line in Coconut source)
    def __hash__(self):  #203 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #203 (line in Coconut source)
    if not TYPE_CHECKING:  #203 (line in Coconut source)
        ref: Reference[Opaque[IORef[int]]]  #203 (line in Coconut source)
        x: int  #203 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #203 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #203 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #203 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #203 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #203 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (ref, x,) = _coconut.data_field_getters(2)  #203 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #203 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('ref', 'x'))  #203 (line in Coconut source)
class Increment(_coconut_union_Memory, _coconut.NamedTuple("Increment", [("ref", 'Reference[Opaque[IORef[int]]]')]), _coconut.union_variant):  #204 (line in Coconut source)
    __slots__ = ()  #204 (line in Coconut source)
    _coconut_is_data = True  #204 (line in Coconut source)
    __match_args__ = ('ref',)  #204 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #204 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #204 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #204 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #204 (line in Coconut source)
    def __eq__(self, other):  #204 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #204 (line in Coconut source)
    def __hash__(self):  #204 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #204 (line in Coconut source)
    if not TYPE_CHECKING:  #204 (line in Coconut source)
        ref: Reference[Opaque[IORef[int]]]  #204 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #204 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #204 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #204 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #204 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #204 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (ref,) = _coconut.data_field_getters(1)  #204 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #204 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('ref',))  #204 (line in Coconut source)


if TYPE_CHECKING:  #200 (line in Coconut source)
    Memory: _coconut.typing.TypeAlias = Create | ReadRef | Write | Increment  #200 (line in Coconut source)
else:  #200 (line in Coconut source)
    _coconut_union_Memory.__union_variants__ = (Create, ReadRef, Write, Increment)  #200 (line in Coconut source)
    _coconut_union_Memory.__union__ = _coconut_union_Memory  #200 (line in Coconut source)
    Memory = _coconut_union_Memory  #200 (line in Coconut source)

@deriving(Read)  #207 (line in Coconut source)
@_coconut.class_named(_coconut_py_str('Gave'))  #208 (line in Coconut source)
class _coconut_union_Gave(_coconut.union_base):  #208 (line in Coconut source)
    __slots__ = ()  #208 (line in Coconut source)
    if TYPE_CHECKING:  #208 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[Created], _coconut.typing.Type[ReadValue], _coconut.typing.Type[Written], _coconut.typing.Type[Incremented]], ...]]'  #208 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Gave]]'  #208 (line in Coconut source)
    else:  #208 (line in Coconut source)
        _coconut_union_variants = ('Created', 'ReadValue', 'Written', 'Incremented')  #208 (line in Coconut source)
class Created(_coconut_union_Gave, _coconut.NamedTuple("Created", [("ref", 'Reference[Opaque[IORef[int]]]')]), _coconut.union_variant):  #209 (line in Coconut source)
    __slots__ = ()  #209 (line in Coconut source)
    _coconut_is_data = True  #209 (line in Coconut source)
    __match_args__ = ('ref',)  #209 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #209 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #209 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #209 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #209 (line in Coconut source)
    def __eq__(self, other):  #209 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #209 (line in Coconut source)
    def __hash__(self):  #209 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #209 (line in Coconut source)
    if not TYPE_CHECKING:  #209 (line in Coconut source)
        ref: Reference[Opaque[IORef[int]]]  #209 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #209 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #209 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #209 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #209 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #209 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (ref,) = _coconut.data_field_getters(1)  #209 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #209 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('ref',))  #209 (line in Coconut source)
class ReadValue(_coconut_union_Gave, _coconut.NamedTuple("ReadValue", [("x", 'int')]), _coconut.union_variant):  #210 (line in Coconut source)
    __slots__ = ()  #210 (line in Coconut source)
    _coconut_is_data = True  #210 (line in Coconut source)
    __match_args__ = ('x',)  #210 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #210 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #210 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #210 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #210 (line in Coconut source)
    def __eq__(self, other):  #210 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #210 (line in Coconut source)
    def __hash__(self):  #210 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #210 (line in Coconut source)
    if not TYPE_CHECKING:  #210 (line in Coconut source)
        x: int  #210 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #210 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #210 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #210 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #210 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #210 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (x,) = _coconut.data_field_getters(1)  #210 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #210 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('x',))  #210 (line in Coconut source)
class Written(_coconut_union_Gave, _coconut.collections.namedtuple("Written", ()), _coconut.union_variant):  #211 (line in Coconut source)
    __slots__ = ()  #211 (line in Coconut source)
    _coconut_is_data = True  #211 (line in Coconut source)
    __match_args__ = ()  #211 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #211 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #211 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #211 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #211 (line in Coconut source)
    def __eq__(self, other):  #211 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #211 (line in Coconut source)
    def __hash__(self):  #211 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #211 (line in Coconut source)
    if not TYPE_CHECKING:  #211 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #211 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #211 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #211 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #211 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #211 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #211 (line in Coconut source)

class Incremented(_coconut_union_Gave, _coconut.collections.namedtuple("Incremented", ()), _coconut.union_variant):  #212 (line in Coconut source)
    __slots__ = ()  #212 (line in Coconut source)
    _coconut_is_data = True  #212 (line in Coconut source)
    __match_args__ = ()  #212 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #212 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #212 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #212 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #212 (line in Coconut source)
    def __eq__(self, other):  #212 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #212 (line in Coconut source)
    def __hash__(self):  #212 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #212 (line in Coconut source)
    if not TYPE_CHECKING:  #212 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #212 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #212 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #212 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #212 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #212 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #212 (line in Coconut source)



if TYPE_CHECKING:  #208 (line in Coconut source)
    Gave: _coconut.typing.TypeAlias = Created | ReadValue | Written | Incremented  #208 (line in Coconut source)
else:  #208 (line in Coconut source)
    _coconut_union_Gave.__union_variants__ = (Created, ReadValue, Written, Incremented)  #208 (line in Coconut source)
    _coconut_union_Gave.__union__ = _coconut_union_Gave  #208 (line in Coconut source)
    Gave = _coconut_union_Gave  #208 (line in Coconut source)

class Model(_coconut.NamedTuple("Model", [("refs", '_coconut.typing.Sequence[((_coconut.typing.Tuple[Reference[T.Any], int]))]')])):  #215 (line in Coconut source)
    __slots__ = ()  #215 (line in Coconut source)
    _coconut_is_data = True  #215 (line in Coconut source)
    __match_args__ = ('refs',)  #215 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #215 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #215 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #215 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #215 (line in Coconut source)
    def __eq__(self, other):  #215 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #215 (line in Coconut source)
    def __hash__(self):  #215 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #215 (line in Coconut source)
    if not TYPE_CHECKING:  #215 (line in Coconut source)
        refs: _coconut.typing.Sequence[((_coconut.typing.Tuple[Reference[T.Any], int]))]  #215 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #215 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #215 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #215 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #215 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #215 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (refs,) = _coconut.data_field_getters(1)  #215 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #215 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('refs',))  #215 (line in Coconut source)


@_coconut_tco  #218 (line in Coconut source)
def _value(m: Model, ref: T.Any) -> int:  #218 (line in Coconut source)
    return _coconut_tail_call_of(next)((x for r, x in m.refs if r == ref))  #218 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_value)  #218 (line in Coconut source)


def _updated(m: Model, ref: T.Any, x: int) -> Model:  #221 (line in Coconut source)
    return Model([(ref, x), *(pair for pair in m.refs if pair[0] != ref)])  #222 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_updated)  #221 (line in Coconut source)


if TYPE_CHECKING:  #225 (line in Coconut source)
    @_coconut_tco  #225 (line in Coconut source)
    def memory_transition(m: Model, cmd: Memory, resp: Gave) -> Model:  #225 (line in Coconut source)

        if _coconut.isinstance(cmd, Create) and _coconut.isinstance(resp, Created):  #227 (line in Coconut source)
            _coconut_case_ref_0 = resp.ref  #227 (line in Coconut source)
            return Model([(_coconut_case_ref_0, 0), *m.refs])  #227 (line in Coconut source)
        if _coconut.isinstance(cmd, Write) and _coconut.isinstance(resp, Written):  #228 (line in Coconut source)
            _coconut_case_ref_1 = cmd.ref  #228 (line in Coconut source)
            x = cmd.x  #228 (line in Coconut source)
            return _updated(m, _coconut_case_ref_1, x)  #228 (line in Coconut source)
        if _coconut.isinstance(cmd, Increment) and _coconut.isinstance(resp, Incremented):  #229 (line in Coconut source)
            _coconut_case_ref_2 = cmd.ref  #229 (line in Coconut source)
            return _updated(m, _coconut_case_ref_2, _value(m, _coconut_case_ref_2) + 1)  #229 (line in Coconut source)
        return m  #230 (line in Coconut source)


else:  #225 (line in Coconut source)
    @_coconut_tco  #225 (line in Coconut source)
    @_coconut_match_params('3 m, cmd, resp', {"m": 'Model', "cmd": 'Memory', "resp": 'Gave', "return": 'Model'})  #225 (line in Coconut source)
    def memory_transition(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #225 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #225 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #225 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #225 (line in Coconut source)
        if not _coconut_match_check_1:  #227 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("m" not in _coconut_match_kwargs):  #227 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_match_args[0]  #227 (line in Coconut source)
                _coconut_match_temp_25 = _coconut_match_args[1]  #227 (line in Coconut source)
                _coconut_match_temp_26 = _coconut_match_args[2]  #227 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_temp_25, Create if TYPE_CHECKING or _coconut_type(Create) is _coconut_type else _coconut_checkable(Create))) and (_coconut.isinstance(_coconut_match_temp_26, Created if TYPE_CHECKING or _coconut_type(Created) is _coconut_type else _coconut_checkable(Created))):  #227 (line in Coconut source)
                    _coconut_match_temp_27 = _coconut_match_data_fields(_coconut_match_temp_25, Create, 'Create', 0)  #227 (line in Coconut source)
                    _coconut_match_temp_28 = _coconut_match_data_fields(_coconut_match_temp_26, Created, 'Created', 1)  #227 (line in Coconut source)
                    if (_coconut_match_temp_27 is not None) and (_coconut_match_temp_28 is not None):  #227 (line in Coconut source)
                        _coconut_match_set_name_ref = _coconut_match_temp_28[0]  #227 (line in Coconut source)
                        if not _coconut_match_kwargs:  #227 (line in Coconut source)
                            _coconut_match_check_1 = True  #227 (line in Coconut source)
            if _coconut_match_check_1:  #227 (line in Coconut source)
                m = _coconut_match_set_name_m  #227 (line in Coconut source)
                ref = _coconut_match_set_name_ref  #227 (line in Coconut source)

                return Model([(ref, 0), *m.refs])  #227 (line in Coconut source)

        if not _coconut_match_check_1:  #228 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("m" not in _coconut_match_kwargs):  #228 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_match_args[0]  #228 (line in Coconut source)
                _coconut_match_temp_29 = _coconut_match_args[1]  #228 (line in Coconut source)
                _coconut_match_temp_30 = _coconut_match_args[2]  #228 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_temp_29, Write if TYPE_CHECKING or _coconut_type(Write) is _coconut_type else _coconut_checkable(Write))) and (_coconut.isinstance(_coconut_match_temp_30, Written if TYPE_CHECKING or _coconut_type(Written) is _coconut_type else _coconut_checkable(Written))):  #228 (line in Coconut source)
                    _coconut_match_temp_31 = _coconut_match_data_fields(_coconut_match_temp_29, Write, 'Write', 2)  #228 (line in Coconut source)
                    _coconut_match_temp_32 = _coconut_match_data_fields(_coconut_match_temp_30, Written, 'Written', 0)  #228 (line in Coconut source)
                    if (_coconut_match_temp_31 is not None) and (_coconut_match_temp_32 is not None):  #228 (line in Coconut source)
                        _coconut_match_set_name_ref = _coconut_match_temp_31[0]  #228 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_31[1]  #228 (line in Coconut source)
                        if not _coconut_match_kwargs:  #228 (line in Coconut source)
                            _coconut_match_check_1 = True  #228 (line in Coconut source)
            if _coconut_match_check_1:  #228 (line in Coconut source)
                m = _coconut_match_set_name_m  #228 (line in Coconut source)
                ref = _coconut_match_set_name_ref  #228 (line in Coconut source)
                x = _coconut_match_set_name_x  #228 (line in Coconut source)

                return _coconut_tail_call_of(_updated)(m, ref, x)  #228 (line in Coconut source)

        if not _coconut_match_check_1:  #229 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("m" not in _coconut_match_kwargs):  #229 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_match_args[0]  #229 (line in Coconut source)
                _coconut_match_temp_33 = _coconut_match_args[1]  #229 (line in Coconut source)
                _coconut_match_temp_34 = _coconut_match_args[2]  #229 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_temp_33, Increment if TYPE_CHECKING or _coconut_type(Increment) is _coconut_type else _coconut_checkable(Increment))) and (_coconut.isinstance(_coconut_match_temp_34, Incremented if TYPE_CHECKING or _coconut_type(Incremented) is _coconut_type else _coconut_checkable(Incremented))):  #229 (line in Coconut source)
                    _coconut_match_temp_35 = _coconut_match_data_fields(_coconut_match_temp_33, Increment, 'Increment', 1)  #229 (line in Coconut source)
                    _coconut_match_temp_36 = _coconut_match_data_fields(_coconut_match_temp_34, Incremented, 'Incremented', 0)  #229 (line in Coconut source)
                    if (_coconut_match_temp_35 is not None) and (_coconut_match_temp_36 is not None):  #229 (line in Coconut source)
                        _coconut_match_set_name_ref = _coconut_match_temp_35[0]  #229 (line in Coconut source)
                        if not _coconut_match_kwargs:  #229 (line in Coconut source)
                            _coconut_match_check_1 = True  #229 (line in Coconut source)
            if _coconut_match_check_1:  #229 (line in Coconut source)
                m = _coconut_match_set_name_m  #229 (line in Coconut source)
                ref = _coconut_match_set_name_ref  #229 (line in Coconut source)

                return _coconut_tail_call_of(_updated)(m, ref, _value(m, ref) + 1)  #229 (line in Coconut source)

        if not _coconut_match_check_1:  #230 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("m" not in _coconut_match_kwargs):  #230 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_match_args[0]  #230 (line in Coconut source)
                if not _coconut_match_kwargs:  #230 (line in Coconut source)
                    _coconut_match_check_1 = True  #230 (line in Coconut source)
            if _coconut_match_check_1:  #230 (line in Coconut source)
                m = _coconut_match_set_name_m  #230 (line in Coconut source)

                return m  #230 (line in Coconut source)



        if _coconut_match_check_1 is False:  #225 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def memory_transition', _coconut_match_args, _coconut_match_kwargs)  #225 (line in Coconut source)




@_coconut_tco  #233 (line in Coconut source)
def memory_precondition(m: Model, cmd: Memory) -> _coconut.typing.Union[Logic, bool]:  #233 (line in Coconut source)
    return _coconut_tail_call_of(forAll)(references(cmd), lambda ref: member(ref, [r for r, _ in m.refs]))  #234 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(memory_precondition)  #233 (line in Coconut source)


if TYPE_CHECKING:  #237 (line in Coconut source)
    @_coconut_tco  #237 (line in Coconut source)
    def memory_postcondition(m: Model, cmd: Memory, resp: Gave) -> _coconut.typing.Union[Logic, bool]:  #237 (line in Coconut source)

        if _coconut.isinstance(cmd, ReadRef) and _coconut.isinstance(resp, ReadValue):  #239 (line in Coconut source)
            ref = cmd.ref  #239 (line in Coconut source)
            x = resp.x  #239 (line in Coconut source)
            return (_coconut_op_U2e_U2f_U2f)(((_coconut_op_U2e_U3d_U3d)(x, _value(m, ref))), "Read")  #239 (line in Coconut source)
        return True  #240 (line in Coconut source)


else:  #237 (line in Coconut source)
    @_coconut_tco  #237 (line in Coconut source)
    @_coconut_match_params('3 m, cmd, resp', {"m": 'Model', "cmd": 'Memory', "resp": 'Gave', "return": '_coconut.typing.Union[Logic, bool]'})  #237 (line in Coconut source)
    def memory_postcondition(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #237 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #237 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #237 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #237 (line in Coconut source)
        if not _coconut_match_check_2:  #239 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("m" not in _coconut_match_kwargs):  #239 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_match_args[0]  #239 (line in Coconut source)
                _coconut_match_temp_37 = _coconut_match_args[1]  #239 (line in Coconut source)
                _coconut_match_temp_38 = _coconut_match_args[2]  #239 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_temp_37, ReadRef if TYPE_CHECKING or _coconut_type(ReadRef) is _coconut_type else _coconut_checkable(ReadRef))) and (_coconut.isinstance(_coconut_match_temp_38, ReadValue if TYPE_CHECKING or _coconut_type(ReadValue) is _coconut_type else _coconut_checkable(ReadValue))):  #239 (line in Coconut source)
                    _coconut_match_temp_39 = _coconut_match_data_fields(_coconut_match_temp_37, ReadRef, 'ReadRef', 1)  #239 (line in Coconut source)
                    _coconut_match_temp_40 = _coconut_match_data_fields(_coconut_match_temp_38, ReadValue, 'ReadValue', 1)  #239 (line in Coconut source)
                    if (_coconut_match_temp_39 is not None) and (_coconut_match_temp_40 is not None):  #239 (line in Coconut source)
                        _coconut_match_set_name_ref = _coconut_match_temp_39[0]  #239 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_40[0]  #239 (line in Coconut source)
                        if not _coconut_match_kwargs:  #239 (line in Coconut source)
                            _coconut_match_check_2 = True  #239 (line in Coconut source)
            if _coconut_match_check_2:  #239 (line in Coconut source)
                m = _coconut_match_set_name_m  #239 (line in Coconut source)
                ref = _coconut_match_set_name_ref  #239 (line in Coconut source)
                x = _coconut_match_set_name_x  #239 (line in Coconut source)

                return _coconut_tail_call_of((_coconut_op_U2e_U2f_U2f))(((_coconut_op_U2e_U3d_U3d)(x, _value(m, ref))), "Read")  #239 (line in Coconut source)

        if not _coconut_match_check_2:  #240 (line in Coconut source)
            if _coconut_match_args_len == 3:  #240 (line in Coconut source)
                if not _coconut_match_kwargs:  #240 (line in Coconut source)
                    _coconut_match_check_2 = True  #240 (line in Coconut source)
            if _coconut_match_check_2:  #240 (line in Coconut source)

                return True  #240 (line in Coconut source)



        if _coconut_match_check_2 is False:  #237 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def memory_postcondition', _coconut_match_args, _coconut_match_kwargs)  #237 (line in Coconut source)




if TYPE_CHECKING:  #243 (line in Coconut source)
    Bug = _coconut.TypeAliasType("Bug", 'str')  # type: _coconut.typing.TypeAlias  #243 (line in Coconut source)
else:  #243 (line in Coconut source)
    Bug = _coconut_type_alias('Bug', 'str', _coconut.globals())  #243 (line in Coconut source)



if TYPE_CHECKING:  #246 (line in Coconut source)
    @_coconut_tco  #246 (line in Coconut source)
    def memory_semantics(bug: Bug, cmd: Memory) -> T.Any:  #246 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_1() -> None:  #246 (line in Coconut source)
            if _coconut.isinstance(cmd, Create) or _coconut.isinstance(cmd, ReadRef) or _coconut.isinstance(cmd, Write) or _coconut.isinstance(cmd, Increment):  #246 (line in Coconut source)
                pass  #246 (line in Coconut source)
            else:  #246 (line in Coconut source)
                _coconut.match_must_be_total(cmd)  #246 (line in Coconut source)
        if _coconut.isinstance(cmd, Create):  #248 (line in Coconut source)
            return newIORef(0).__fmap__(_coconut_base_compose(Opaque, (reference, 0, False), (Created, 0, False)))  #248 (line in Coconut source)
        if _coconut.isinstance(cmd, ReadRef):  #249 (line in Coconut source)
            _coconut_case_ref_3 = cmd.ref  #249 (line in Coconut source)
            return readIORef(opaque(_coconut_case_ref_3)).__fmap__(ReadValue)  #249 (line in Coconut source)
        if bug == "logic" and _coconut.isinstance(cmd, Write):  #250 (line in Coconut source)
            _coconut_case_ref_4 = cmd.ref  #250 (line in Coconut source)
            _coconut_case_x_0 = cmd.x  #250 (line in Coconut source)
            if 5 <= _coconut_case_x_0 <= 10:  #250 (line in Coconut source)
                return writeIORef(opaque(_coconut_case_ref_4), _coconut_case_x_0 + 1).__fmap__(const(Written()))  #251 (line in Coconut source)
        if bug == "crash" and _coconut.isinstance(cmd, Write):  #252 (line in Coconut source)
            _coconut_case_ref_5 = cmd.ref  #252 (line in Coconut source)
            _coconut_case_x_1 = cmd.x  #252 (line in Coconut source)
            return writeIORef(opaque(_coconut_case_ref_5), _coconut_case_x_1).__fmap__(lambda _: 1 // 0)  #253 (line in Coconut source)
        if _coconut.isinstance(cmd, Write):  #254 (line in Coconut source)
            _coconut_case_ref_6 = cmd.ref  #254 (line in Coconut source)
            _coconut_case_x_2 = cmd.x  #254 (line in Coconut source)
            return writeIORef(opaque(_coconut_case_ref_6), _coconut_case_x_2).__fmap__(const(Written()))  #254 (line in Coconut source)
        if bug == "race" and _coconut.isinstance(cmd, Increment):  #255 (line in Coconut source)
            _coconut_case_ref_7 = cmd.ref  #255 (line in Coconut source)
            return readIORef(opaque(_coconut_case_ref_7)).__bind__(  #255 (line in Coconut source)
                lambda x: pure(time.sleep(0.002)).__bind__(  #256 (line in Coconut source)
                    lambda _: writeIORef(opaque(_coconut_case_ref_7), x + 1).__fmap__(const(Incremented()))))  #257 (line in Coconut source)
        if _coconut.isinstance(cmd, Increment):  #260 (line in Coconut source)
            _coconut_case_ref_8 = cmd.ref  #260 (line in Coconut source)
            return atomicModifyIORef(opaque(_coconut_case_ref_8), lambda x: (x + 1, Incremented()))  #261 (line in Coconut source)


        raise _coconut.NotImplementedError  #246 (line in Coconut source)
else:  #246 (line in Coconut source)
    @_coconut_tco  #246 (line in Coconut source)
    @_coconut_match_params('2 bug, cmd', {"bug": 'Bug', "cmd": 'Memory', "return": 'T.Any'})  #246 (line in Coconut source)
    def memory_semantics(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #246 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #246 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #246 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #246 (line in Coconut source)
        if not _coconut_match_check_3:  #248 (line in Coconut source)
            if _coconut_match_args_len == 2:  #248 (line in Coconut source)
                _coconut_match_temp_41 = _coconut_match_args[1]  #248 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_41, Create if TYPE_CHECKING or _coconut_type(Create) is _coconut_type else _coconut_checkable(Create)):  #248 (line in Coconut source)
                    _coconut_match_temp_42 = _coconut_match_data_fields(_coconut_match_temp_41, Create, 'Create', 0)  #248 (line in Coconut source)
                    if _coconut_match_temp_42 is not None:  #248 (line in Coconut source)
                        if not _coconut_match_kwargs:  #248 (line in Coconut source)
                            _coconut_match_check_3 = True  #248 (line in Coconut source)
            if _coconut_match_check_3:  #248 (line in Coconut source)

                return _coconut_tail_call_of(newIORef(0).__fmap__)(_coconut_base_compose(Opaque, (reference, 0, False), (Created, 0, False)))  #248 (line in Coconut source)

        if not _coconut_match_check_3:  #249 (line in Coconut source)
            if _coconut_match_args_len == 2:  #249 (line in Coconut source)
                _coconut_match_temp_43 = _coconut_match_args[1]  #249 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_43, ReadRef if TYPE_CHECKING or _coconut_type(ReadRef) is _coconut_type else _coconut_checkable(ReadRef)):  #249 (line in Coconut source)
                    _coconut_match_temp_44 = _coconut_match_data_fields(_coconut_match_temp_43, ReadRef, 'ReadRef', 1)  #249 (line in Coconut source)
                    if _coconut_match_temp_44 is not None:  #249 (line in Coconut source)
                        _coconut_match_set_name_ref = _coconut_match_temp_44[0]  #249 (line in Coconut source)
                        if not _coconut_match_kwargs:  #249 (line in Coconut source)
                            _coconut_match_check_3 = True  #249 (line in Coconut source)
            if _coconut_match_check_3:  #249 (line in Coconut source)
                ref = _coconut_match_set_name_ref  #249 (line in Coconut source)

                return _coconut_tail_call_of(readIORef(opaque(ref)).__fmap__)(ReadValue)  #249 (line in Coconut source)

        if not _coconut_match_check_3:  #250 (line in Coconut source)
            if _coconut_match_args_len == 2:  #250 (line in Coconut source)
                if _coconut_match_args[0] == "logic":  #250 (line in Coconut source)
                    _coconut_match_temp_45 = _coconut_match_args[1]  #250 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_45, Write if TYPE_CHECKING or _coconut_type(Write) is _coconut_type else _coconut_checkable(Write)):  #250 (line in Coconut source)
                        _coconut_match_temp_46 = _coconut_match_data_fields(_coconut_match_temp_45, Write, 'Write', 2)  #250 (line in Coconut source)
                        if _coconut_match_temp_46 is not None:  #250 (line in Coconut source)
                            _coconut_match_set_name_ref = _coconut_match_temp_46[0]  #250 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_46[1]  #250 (line in Coconut source)
                            if not _coconut_match_kwargs:  #250 (line in Coconut source)
                                _coconut_match_check_3 = True  #250 (line in Coconut source)
            if _coconut_match_check_3:  #250 (line in Coconut source)
                ref = _coconut_match_set_name_ref  #250 (line in Coconut source)
                x = _coconut_match_set_name_x  #250 (line in Coconut source)
                if 5 <= x <= 10:  #250 (line in Coconut source)

                    return _coconut_tail_call_of(writeIORef(opaque(ref), x + 1).__fmap__)(const(Written()))  #251 (line in Coconut source)
                else:  #250 (line in Coconut source)
                    _coconut_match_check_3 = False  #250 (line in Coconut source)

        if not _coconut_match_check_3:  #252 (line in Coconut source)
            if _coconut_match_args_len == 2:  #252 (line in Coconut source)
                if _coconut_match_args[0] == "crash":  #252 (line in Coconut source)
                    _coconut_match_temp_47 = _coconut_match_args[1]  #252 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_47, Write if TYPE_CHECKING or _coconut_type(Write) is _coconut_type else _coconut_checkable(Write)):  #252 (line in Coconut source)
                        _coconut_match_temp_48 = _coconut_match_data_fields(_coconut_match_temp_47, Write, 'Write', 2)  #252 (line in Coconut source)
                        if _coconut_match_temp_48 is not None:  #252 (line in Coconut source)
                            _coconut_match_set_name_ref = _coconut_match_temp_48[0]  #252 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_48[1]  #252 (line in Coconut source)
                            if not _coconut_match_kwargs:  #252 (line in Coconut source)
                                _coconut_match_check_3 = True  #252 (line in Coconut source)
            if _coconut_match_check_3:  #252 (line in Coconut source)
                ref = _coconut_match_set_name_ref  #252 (line in Coconut source)
                x = _coconut_match_set_name_x  #252 (line in Coconut source)

                return _coconut_tail_call_of(writeIORef(opaque(ref), x).__fmap__)(lambda _: 1 // 0)  #253 (line in Coconut source)

        if not _coconut_match_check_3:  #254 (line in Coconut source)
            if _coconut_match_args_len == 2:  #254 (line in Coconut source)
                _coconut_match_temp_49 = _coconut_match_args[1]  #254 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_49, Write if TYPE_CHECKING or _coconut_type(Write) is _coconut_type else _coconut_checkable(Write)):  #254 (line in Coconut source)
                    _coconut_match_temp_50 = _coconut_match_data_fields(_coconut_match_temp_49, Write, 'Write', 2)  #254 (line in Coconut source)
                    if _coconut_match_temp_50 is not None:  #254 (line in Coconut source)
                        _coconut_match_set_name_ref = _coconut_match_temp_50[0]  #254 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_50[1]  #254 (line in Coconut source)
                        if not _coconut_match_kwargs:  #254 (line in Coconut source)
                            _coconut_match_check_3 = True  #254 (line in Coconut source)
            if _coconut_match_check_3:  #254 (line in Coconut source)
                ref = _coconut_match_set_name_ref  #254 (line in Coconut source)
                x = _coconut_match_set_name_x  #254 (line in Coconut source)

                return _coconut_tail_call_of(writeIORef(opaque(ref), x).__fmap__)(const(Written()))  #254 (line in Coconut source)

        if not _coconut_match_check_3:  #255 (line in Coconut source)
            if _coconut_match_args_len == 2:  #255 (line in Coconut source)
                if _coconut_match_args[0] == "race":  #255 (line in Coconut source)
                    _coconut_match_temp_51 = _coconut_match_args[1]  #255 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_51, Increment if TYPE_CHECKING or _coconut_type(Increment) is _coconut_type else _coconut_checkable(Increment)):  #255 (line in Coconut source)
                        _coconut_match_temp_52 = _coconut_match_data_fields(_coconut_match_temp_51, Increment, 'Increment', 1)  #255 (line in Coconut source)
                        if _coconut_match_temp_52 is not None:  #255 (line in Coconut source)
                            _coconut_match_set_name_ref = _coconut_match_temp_52[0]  #255 (line in Coconut source)
                            if not _coconut_match_kwargs:  #255 (line in Coconut source)
                                _coconut_match_check_3 = True  #255 (line in Coconut source)
            if _coconut_match_check_3:  #255 (line in Coconut source)
                ref = _coconut_match_set_name_ref  #255 (line in Coconut source)

                return _coconut_tail_call_of(readIORef(opaque(ref)).__bind__)(  #255 (line in Coconut source)
                    lambda x: pure(time.sleep(0.002)).__bind__(  #256 (line in Coconut source)
                        lambda _: writeIORef(opaque(ref), x + 1).__fmap__(const(Incremented()))))  #257 (line in Coconut source)

        if not _coconut_match_check_3:  #260 (line in Coconut source)
            if _coconut_match_args_len == 2:  #260 (line in Coconut source)
                _coconut_match_temp_53 = _coconut_match_args[1]  #260 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_53, Increment if TYPE_CHECKING or _coconut_type(Increment) is _coconut_type else _coconut_checkable(Increment)):  #260 (line in Coconut source)
                    _coconut_match_temp_54 = _coconut_match_data_fields(_coconut_match_temp_53, Increment, 'Increment', 1)  #260 (line in Coconut source)
                    if _coconut_match_temp_54 is not None:  #260 (line in Coconut source)
                        _coconut_match_set_name_ref = _coconut_match_temp_54[0]  #260 (line in Coconut source)
                        if not _coconut_match_kwargs:  #260 (line in Coconut source)
                            _coconut_match_check_3 = True  #260 (line in Coconut source)
            if _coconut_match_check_3:  #260 (line in Coconut source)
                ref = _coconut_match_set_name_ref  #260 (line in Coconut source)

                return _coconut_tail_call_of(atomicModifyIORef)(opaque(ref), lambda x: (x + 1, Incremented()))  #261 (line in Coconut source)



        if _coconut_match_check_3 is False:  #246 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def memory_semantics', _coconut_match_args, _coconut_match_kwargs)  #246 (line in Coconut source)




if TYPE_CHECKING:  #264 (line in Coconut source)
    @_coconut_tco  #264 (line in Coconut source)
    def memory_mock(m: Model, cmd: Memory) -> T.Any:  #264 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_2() -> None:  #264 (line in Coconut source)
            if _coconut.isinstance(cmd, Create) or _coconut.isinstance(cmd, ReadRef) or _coconut.isinstance(cmd, Write) or _coconut.isinstance(cmd, Increment):  #264 (line in Coconut source)
                pass  #264 (line in Coconut source)
            else:  #264 (line in Coconut source)
                _coconut.match_must_be_total(cmd)  #264 (line in Coconut source)
        if _coconut.isinstance(cmd, Create):  #266 (line in Coconut source)
            return genSym.__fmap__(Created)  #266 (line in Coconut source)
        if _coconut.isinstance(cmd, ReadRef):  #267 (line in Coconut source)
            ref = cmd.ref  #267 (line in Coconut source)
            return pure(ReadValue(_value(m, ref)))  #267 (line in Coconut source)
        if _coconut.isinstance(cmd, Write):  #268 (line in Coconut source)
            return pure(Written())  #268 (line in Coconut source)
        if _coconut.isinstance(cmd, Increment):  #269 (line in Coconut source)
            return pure(Incremented())  #269 (line in Coconut source)


        raise _coconut.NotImplementedError  #264 (line in Coconut source)
else:  #264 (line in Coconut source)
    @_coconut_tco  #264 (line in Coconut source)
    @_coconut_match_params('2 m, cmd', {"m": 'Model', "cmd": 'Memory', "return": 'T.Any'})  #264 (line in Coconut source)
    def memory_mock(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #264 (line in Coconut source)

        _coconut_match_check_4 = False  # type: _coconut.bool  #264 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #264 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #264 (line in Coconut source)
        if not _coconut_match_check_4:  #266 (line in Coconut source)
            if _coconut_match_args_len == 2:  #266 (line in Coconut source)
                _coconut_match_temp_55 = _coconut_match_args[1]  #266 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_55, Create if TYPE_CHECKING or _coconut_type(Create) is _coconut_type else _coconut_checkable(Create)):  #266 (line in Coconut source)
                    _coconut_match_temp_56 = _coconut_match_data_fields(_coconut_match_temp_55, Create, 'Create', 0)  #266 (line in Coconut source)
                    if _coconut_match_temp_56 is not None:  #266 (line in Coconut source)
                        if not _coconut_match_kwargs:  #266 (line in Coconut source)
                            _coconut_match_check_4 = True  #266 (line in Coconut source)
            if _coconut_match_check_4:  #266 (line in Coconut source)

                return _coconut_tail_call_of(genSym.__fmap__)(Created)  #266 (line in Coconut source)

        if not _coconut_match_check_4:  #267 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("m" not in _coconut_match_kwargs):  #267 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_match_args[0]  #267 (line in Coconut source)
                _coconut_match_temp_57 = _coconut_match_args[1]  #267 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_57, ReadRef if TYPE_CHECKING or _coconut_type(ReadRef) is _coconut_type else _coconut_checkable(ReadRef)):  #267 (line in Coconut source)
                    _coconut_match_temp_58 = _coconut_match_data_fields(_coconut_match_temp_57, ReadRef, 'ReadRef', 1)  #267 (line in Coconut source)
                    if _coconut_match_temp_58 is not None:  #267 (line in Coconut source)
                        _coconut_match_set_name_ref = _coconut_match_temp_58[0]  #267 (line in Coconut source)
                        if not _coconut_match_kwargs:  #267 (line in Coconut source)
                            _coconut_match_check_4 = True  #267 (line in Coconut source)
            if _coconut_match_check_4:  #267 (line in Coconut source)
                m = _coconut_match_set_name_m  #267 (line in Coconut source)
                ref = _coconut_match_set_name_ref  #267 (line in Coconut source)

                return _coconut_tail_call_of(pure)(ReadValue(_value(m, ref)))  #267 (line in Coconut source)

        if not _coconut_match_check_4:  #268 (line in Coconut source)
            if _coconut_match_args_len == 2:  #268 (line in Coconut source)
                _coconut_match_temp_59 = _coconut_match_args[1]  #268 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_59, Write if TYPE_CHECKING or _coconut_type(Write) is _coconut_type else _coconut_checkable(Write)):  #268 (line in Coconut source)
                    _coconut_match_temp_60 = _coconut_match_data_fields(_coconut_match_temp_59, Write, 'Write', 2)  #268 (line in Coconut source)
                    if _coconut_match_temp_60 is not None:  #268 (line in Coconut source)
                        if not _coconut_match_kwargs:  #268 (line in Coconut source)
                            _coconut_match_check_4 = True  #268 (line in Coconut source)
            if _coconut_match_check_4:  #268 (line in Coconut source)

                return _coconut_tail_call_of(pure)(Written())  #268 (line in Coconut source)

        if not _coconut_match_check_4:  #269 (line in Coconut source)
            if _coconut_match_args_len == 2:  #269 (line in Coconut source)
                _coconut_match_temp_61 = _coconut_match_args[1]  #269 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_61, Increment if TYPE_CHECKING or _coconut_type(Increment) is _coconut_type else _coconut_checkable(Increment)):  #269 (line in Coconut source)
                    _coconut_match_temp_62 = _coconut_match_data_fields(_coconut_match_temp_61, Increment, 'Increment', 1)  #269 (line in Coconut source)
                    if _coconut_match_temp_62 is not None:  #269 (line in Coconut source)
                        if not _coconut_match_kwargs:  #269 (line in Coconut source)
                            _coconut_match_check_4 = True  #269 (line in Coconut source)
            if _coconut_match_check_4:  #269 (line in Coconut source)

                return _coconut_tail_call_of(pure)(Incremented())  #269 (line in Coconut source)



        if _coconut_match_check_4 is False:  #264 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def memory_mock', _coconut_match_args, _coconut_match_kwargs)  #264 (line in Coconut source)




@_coconut_tco  #272 (line in Coconut source)
def memory_generator(m: Model) -> Gen[T.Any]:  #272 (line in Coconut source)
    _coconut_where_refs_0 = elements([ref for ref, _ in m.refs]) if m.refs else T.cast(T.Any, None)  #279 (line in Coconut source)


    if m.refs:  #278 (line in Coconut source)
        return _coconut_tail_call_of(frequency)([  #273 (line in Coconut source)
            (1, pure(Create())),  #274 (line in Coconut source)
            (4, _coconut_where_refs_0.__fmap__(ReadRef)),  #275 (line in Coconut source)
            (4, _coconut_where_refs_0.__bind__(lambda ref: arbitrary(int).__fmap__(_coconut_partial(Write, ref)))),  #276 (line in Coconut source)
            (4, _coconut_where_refs_0.__fmap__(Increment))])  #277 (line in Coconut source)
    return _coconut_tail_call_of(asGen)(pure(Create()))  #278 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(memory_generator)  #272 (line in Coconut source)


if TYPE_CHECKING:  #282 (line in Coconut source)
    def memory_shrinker(m: Model, cmd: Memory) -> T.Any:  #282 (line in Coconut source)

        if _coconut.isinstance(cmd, Write):  #284 (line in Coconut source)
            ref = cmd.ref  #284 (line in Coconut source)
            x = cmd.x  #284 (line in Coconut source)
            return [Write(ref, y) for y in {0, x // 2} - {x}]  #284 (line in Coconut source)
        return []  #285 (line in Coconut source)


else:  #282 (line in Coconut source)
    @_coconut_match_params('2 m, cmd', {"m": 'Model', "cmd": 'Memory', "return": 'T.Any'})  #282 (line in Coconut source)
    def memory_shrinker(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #282 (line in Coconut source)

        _coconut_match_check_5 = False  # type: _coconut.bool  #282 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #282 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #282 (line in Coconut source)
        if not _coconut_match_check_5:  #284 (line in Coconut source)
            if _coconut_match_args_len == 2:  #284 (line in Coconut source)
                _coconut_match_temp_63 = _coconut_match_args[1]  #284 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_63, Write if TYPE_CHECKING or _coconut_type(Write) is _coconut_type else _coconut_checkable(Write)):  #284 (line in Coconut source)
                    _coconut_match_temp_64 = _coconut_match_data_fields(_coconut_match_temp_63, Write, 'Write', 2)  #284 (line in Coconut source)
                    if _coconut_match_temp_64 is not None:  #284 (line in Coconut source)
                        _coconut_match_set_name_ref = _coconut_match_temp_64[0]  #284 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_64[1]  #284 (line in Coconut source)
                        if not _coconut_match_kwargs:  #284 (line in Coconut source)
                            _coconut_match_check_5 = True  #284 (line in Coconut source)
            if _coconut_match_check_5:  #284 (line in Coconut source)
                ref = _coconut_match_set_name_ref  #284 (line in Coconut source)
                x = _coconut_match_set_name_x  #284 (line in Coconut source)

                return [Write(ref, y) for y in {0, x // 2} - {x}]  #284 (line in Coconut source)

        if not _coconut_match_check_5:  #285 (line in Coconut source)
            if _coconut_match_args_len == 2:  #285 (line in Coconut source)
                if not _coconut_match_kwargs:  #285 (line in Coconut source)
                    _coconut_match_check_5 = True  #285 (line in Coconut source)
            if _coconut_match_check_5:  #285 (line in Coconut source)

                return []  #285 (line in Coconut source)



        if _coconut_match_check_5 is False:  #282 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def memory_shrinker', _coconut_match_args, _coconut_match_kwargs)  #282 (line in Coconut source)




@_coconut_tco  #288 (line in Coconut source)
def memory(bug: Bug="none") -> StateMachine[T.Any, T.Any, T.Any]:  #288 (line in Coconut source)
    return _coconut_tail_call_of(StateMachine)(  #288 (line in Coconut source)
        initModel=Model([]),  #289 (line in Coconut source)
        transition=memory_transition,  #290 (line in Coconut source)
        precondition=memory_precondition,  #291 (line in Coconut source)
        postcondition=memory_postcondition,  #292 (line in Coconut source)
        generator=memory_generator,  #293 (line in Coconut source)
        shrinker=memory_shrinker,  #294 (line in Coconut source)
        semantics=_coconut_partial(memory_semantics, bug),  #295 (line in Coconut source)
        mock=memory_mock)  #296 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(memory)  #288 (line in Coconut source)


@_coconut_tco  #300 (line in Coconut source)
def _parallel(sm: T.Any, threads: int=2, complete: T.Any=None) -> T.Any:  #300 (line in Coconut source)
    return _coconut_tail_call_of(forAllNParallelCommands)(sm, threads, lambda cmds: monadicIO((  #301 (line in Coconut source)
        runParallelCommands(sm, cmds) if complete is None else (  #302 (line in Coconut source)
            runParallelCommands_(sm, complete, cmds))  #303 (line in Coconut source)
        ).__bind__(_coconut_partial(prettyParallelCommands, cmds))))  #305 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_parallel)  #300 (line in Coconut source)


def test_memory():  #308 (line in Coconut source)
    assert isSuccess(check(_sequential(memory())))  #309 (line in Coconut source)



def test_logic_bug(capsys):  #312 (line in Coconut source)
    assert not isSuccess(check(_sequential(memory("logic")), 500))  #313 (line in Coconut source)
    printed = capsys.readouterr().out  #314 (line in Coconut source)
    assert "ReadValue 6" in printed, TYPE_CHECKING or _coconut_assert_msg('"ReadValue 6" in printed', 'printed', printed)  #315 (line in Coconut source)
    # shrunk to a reference, a write, and a read
    assert len(re.findall("==>", printed)) == 3  #317 (line in Coconut source)



def test_crash(capsys):  #320 (line in Coconut source)
    result = check(_sequential(memory("crash")), 500)  #321 (line in Coconut source)
    assert not isSuccess(result)  #322 (line in Coconut source)
    assert "division" in capsys.readouterr().out  #323 (line in Coconut source)



def test_race():  #326 (line in Coconut source)
    # (a race isn't there each time, but it's there most of the time)
    assert isSuccess(check(_sequential(memory("race")), 20))  #328 (line in Coconut source)
    assert not isSuccess(check(_parallel(memory("race")), 100))  #329 (line in Coconut source)



@pytest.mark.parametrize("threads", [2, 3])  #332 (line in Coconut source)
def test_parallel(threads):  #333 (line in Coconut source)
    assert isSuccess(check(_parallel(memory(), threads), 30))  #334 (line in Coconut source)



if TYPE_CHECKING:  #337 (line in Coconut source)
    def _completed(cmd: T.Any) -> T.Any:  #337 (line in Coconut source)

        if _coconut.isinstance(cmd, Create):  # type: ignore  #339 (line in Coconut source)
            return Created(reference(Opaque(None)))  # type: ignore  #339 (line in Coconut source)
        if _coconut.isinstance(cmd, ReadRef):  #340 (line in Coconut source)
            return ReadValue(0)  #340 (line in Coconut source)
        if _coconut.isinstance(cmd, Write):  #341 (line in Coconut source)
            return Written()  #341 (line in Coconut source)
        return Incremented()  #342 (line in Coconut source)


else:  #337 (line in Coconut source)
    @_coconut_match_params('1 cmd', {"cmd": 'T.Any', "return": 'T.Any'})  #337 (line in Coconut source)
    def _completed(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #337 (line in Coconut source)

        _coconut_match_check_6 = False  # type: _coconut.bool  #337 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #337 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #337 (line in Coconut source)
        if not _coconut_match_check_6:  # type: ignore  #339 (line in Coconut source)
            if _coconut_match_args_len == 1:  # type: ignore  #339 (line in Coconut source)
                _coconut_match_temp_65 = _coconut_match_args[0]  # type: ignore  #339 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_65, Create if TYPE_CHECKING or _coconut_type(Create) is _coconut_type else _coconut_checkable(Create)):  # type: ignore  #339 (line in Coconut source)
                    _coconut_match_temp_66 = _coconut_match_data_fields(_coconut_match_temp_65, Create, 'Create', 0)  # type: ignore  #339 (line in Coconut source)
                    if _coconut_match_temp_66 is not None:  # type: ignore  #339 (line in Coconut source)
                        if not _coconut_match_kwargs:  # type: ignore  #339 (line in Coconut source)
                            _coconut_match_check_6 = True  # type: ignore  #339 (line in Coconut source)
            if _coconut_match_check_6:  # type: ignore  #339 (line in Coconut source)

                return Created(reference(Opaque(None)))  # type: ignore  #339 (line in Coconut source)

        if not _coconut_match_check_6:  #340 (line in Coconut source)
            if _coconut_match_args_len == 1:  #340 (line in Coconut source)
                _coconut_match_temp_67 = _coconut_match_args[0]  #340 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_67, ReadRef if TYPE_CHECKING or _coconut_type(ReadRef) is _coconut_type else _coconut_checkable(ReadRef)):  #340 (line in Coconut source)
                    _coconut_match_temp_68 = _coconut_match_data_fields(_coconut_match_temp_67, ReadRef, 'ReadRef', 1)  #340 (line in Coconut source)
                    if _coconut_match_temp_68 is not None:  #340 (line in Coconut source)
                        if not _coconut_match_kwargs:  #340 (line in Coconut source)
                            _coconut_match_check_6 = True  #340 (line in Coconut source)
            if _coconut_match_check_6:  #340 (line in Coconut source)

                return ReadValue(0)  #340 (line in Coconut source)

        if not _coconut_match_check_6:  #341 (line in Coconut source)
            if _coconut_match_args_len == 1:  #341 (line in Coconut source)
                _coconut_match_temp_69 = _coconut_match_args[0]  #341 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_69, Write if TYPE_CHECKING or _coconut_type(Write) is _coconut_type else _coconut_checkable(Write)):  #341 (line in Coconut source)
                    _coconut_match_temp_70 = _coconut_match_data_fields(_coconut_match_temp_69, Write, 'Write', 2)  #341 (line in Coconut source)
                    if _coconut_match_temp_70 is not None:  #341 (line in Coconut source)
                        if not _coconut_match_kwargs:  #341 (line in Coconut source)
                            _coconut_match_check_6 = True  #341 (line in Coconut source)
            if _coconut_match_check_6:  #341 (line in Coconut source)

                return Written()  #341 (line in Coconut source)

        if not _coconut_match_check_6:  #342 (line in Coconut source)
            if _coconut_match_args_len == 1:  #342 (line in Coconut source)
                if not _coconut_match_kwargs:  #342 (line in Coconut source)
                    _coconut_match_check_6 = True  #342 (line in Coconut source)
            if _coconut_match_check_6:  #342 (line in Coconut source)

                return Incremented()  #342 (line in Coconut source)



        if _coconut_match_check_6 is False:  #337 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _completed', _coconut_match_args, _coconut_match_kwargs)  #337 (line in Coconut source)




def test_parallel_crash():  #345 (line in Coconut source)
    assert not isSuccess(check(_parallel(memory("crash")), 100))  #346 (line in Coconut source)
    assert isSuccess(check(_parallel(memory("crash"), 2, _completed), 20))  #347 (line in Coconut source)



def test_precondition():  #350 (line in Coconut source)
    cmds = Commands([Command(ReadRef(Reference(Symbolic(Var(0)))), ReadValue(0), []),])  #351 (line in Coconut source)
    _, _, reason = unIO(runCommands_(memory(), cmds))  #352 (line in Coconut source)
    assert reason == PreconditionFailed(  #353 (line in Coconut source)
        "ForallC (Reference (Symbolic (Var 0)))"  #354 (line in Coconut source)
        + " (PredicateC (NotMember (Reference (Symbolic (Var 0))) []))")  #355 (line in Coconut source)



def test_exists():  #359 (line in Coconut source)
    gens = [  #360 (line in Coconut source)
        lambda _: pure(Create()),  #361 (line in Coconut source)
        lambda m: pure(Write(m.refs[0][0], 3)),  #362 (line in Coconut source)
        lambda m: pure(Increment(m.refs[0][0])),  #363 (line in Coconut source)
        lambda m: pure(ReadRef(m.refs[0][0]))]  #364 (line in Coconut source)
    def _coconut_lambda_builder_1(_coconut_lambda_locals_1, _coconut_lambda_refs_1):  #366 (line in Coconut source)
        if TYPE_CHECKING:  #366 (line in Coconut source)
            cmds = _coconut.typing.cast(_coconut.typing.Any, None)  #366 (line in Coconut source)
        else:  #366 (line in Coconut source)
            try: cmds = _coconut_lambda_locals_1['cmds'] if 'cmds' in _coconut_lambda_locals_1 else _coconut_lambda_refs_1()[0]()  #366 (line in Coconut source)
            except _coconut.NameError: pass  #366 (line in Coconut source)
        if TYPE_CHECKING:  #366 (line in Coconut source)
            _coconut_lambda_1 = (  #368 (line in Coconut source)
                lambda _coconut_lambda_arg_0: ([((  #367 (line in Coconut source)
                    isOK(reason) and [x for _, x in model.refs] == [4,]  #368 (line in Coconut source)
                    and commandNamesInOrder(cmds) == ["Create", "Write", "Increment", "ReadRef"])) for  #369 (line in Coconut source)
                [_coconut_wildcard, model, reason] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #367 (line in Coconut source)
        else:  #366 (line in Coconut source)
            @_coconut_match_params('1 _coconut_match_arg_0')  #366 (line in Coconut source)
            def _coconut_lambda_1(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #366 (line in Coconut source)
                if TYPE_CHECKING:  #366 (line in Coconut source)
                    _coconut_match_set_name_model = _coconut.unmatched  #366 (line in Coconut source)
                    _coconut_match_set_name_reason = _coconut.unmatched  #366 (line in Coconut source)
                    model = _coconut.unmatched  #366 (line in Coconut source)
                    reason = _coconut.unmatched  #366 (line in Coconut source)
                _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #368 (line in Coconut source)

                _coconut_match_args_len = _coconut.len(_coconut_match_args)  #366 (line in Coconut source)
                if not (_coconut_match_args_len == 1):  #366 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((_, model, reason))', _coconut_match_args, _coconut_match_kwargs)  #366 (line in Coconut source)
                _coconut_match_temp_71 = _coconut_match_args[0]  #366 (line in Coconut source)
                if not (((_coconut.isinstance(_coconut_match_temp_71, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_71, _coconut.list) or _coconut.isinstance(_coconut_match_temp_71, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_71, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_71) == 3)):  #366 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((_, model, reason))', _coconut_match_args, _coconut_match_kwargs)  #366 (line in Coconut source)
                _coconut_match_set_name_model = _coconut_match_temp_71[1]  #366 (line in Coconut source)
                _coconut_match_set_name_reason = _coconut_match_temp_71[2]  #366 (line in Coconut source)
                if _coconut_match_kwargs:  #366 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((_, model, reason))', _coconut_match_args, _coconut_match_kwargs)  #366 (line in Coconut source)
                model = _coconut_match_set_name_model  #366 (line in Coconut source)
                reason = _coconut_match_set_name_reason  #366 (line in Coconut source)
                if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_71, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_71, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_71, _coconut.str_like_types)):  #366 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((_, model, reason))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #366 (line in Coconut source)
                return (isOK(reason) and [x for _, x in model.refs] == [4,]  #368 (line in Coconut source)
                        and commandNamesInOrder(cmds) == ["Create", "Write", "Increment", "ReadRef"])  #369 (line in Coconut source)

        return _coconut_lambda_1  #366 (line in Coconut source)
    assert isSuccess(check(existsCommands(memory(), gens, lambda cmds: monadicIO(  #366 (line in Coconut source)
        runCommands(memory(), cmds).__fmap__(((lambda _coconut_lambda_arg_0: ([((  #367 (line in Coconut source)
            isOK(reason) and [x for _, x in model.refs] == [4,]  #368 (line in Coconut source)
            and commandNamesInOrder(cmds) == ["Create", "Write", "Increment", "ReadRef"])) for  #369 (line in Coconut source)
        [_coconut_wildcard, model, reason] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_builder_1(_coconut.locals(), TYPE_CHECKING or (lambda: (lambda: cmds, )))))))))  #367 (line in Coconut source)



def _many(gen: Gen[T.Any], n: int) -> T.List[T.Any]:  #374 (line in Coconut source)
    return [gen.run(20, random.Random(seed)) for seed in range(n)]  #375 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_many)  #374 (line in Coconut source)


def test_shrunk_commands_are_possible():  #378 (line in Coconut source)
    sm = memory()  #379 (line in Coconut source)
    assert all(  #380 (line in Coconut source)
        (_in_scope(smaller) and unIO(runCommands_(sm, smaller))[2] == Ok()  #381 (line in Coconut source)
        for cmds in _many(generateCommands(sm), 5)  #382 (line in Coconut source)
        for smaller in shrinkCommands(sm, cmds)))  #383 (line in Coconut source)



@_coconut_tco  #387 (line in Coconut source)
def _in_scope(cmds: T.Any) -> bool:  #387 (line in Coconut source)
    return _coconut_tail_call_of(all)(  #388 (line in Coconut source)
        (var in [v for c in cmds.unCommands[:i] for v in c.vars_]  #389 (line in Coconut source)
        for i, c in enumerate(cmds.unCommands)  #390 (line in Coconut source)
        for var in getUsedVars(c.command)))  #391 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_in_scope)  #387 (line in Coconut source)


@_coconut_tco  #395 (line in Coconut source)
def _everything(cmds: T.Any) -> T.Any:  #395 (line in Coconut source)
    return _coconut_tail_call_of(Commands)([  #395 (line in Coconut source)
        c for thread in [cmds.prefix, *flatten(cmds.suffixes)] for c in thread.unCommands])  #396 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_everything)  #395 (line in Coconut source)


def test_shrunk_parallel_commands():  #400 (line in Coconut source)
    sm = memory()  #401 (line in Coconut source)
    found = [  #402 (line in Coconut source)
        smaller  #403 (line in Coconut source)
        for cmds in _many(generateParallelCommands(sm), 5)  #404 (line in Coconut source)
        for smaller in _coconut_iter_getitem(shrinkParallelCommands(sm, cmds), _coconut.slice(None, 100))]  #405 (line in Coconut source)
    assert found  #407 (line in Coconut source)
    assert all((_in_scope(_everything(smaller)) for smaller in found))  #408 (line in Coconut source)
    assert all(  #409 (line in Coconut source)
        (len(names) == len(set(names))  #410 (line in Coconut source)
        for smaller in found  #411 (line in Coconut source)
        for names in ([v for c in _everything(smaller).unCommands for v in c.vars_],)))  #412 (line in Coconut source)



def test_saved(tmp_path, capsys):  #416 (line in Coconut source)
    def _coconut_lambda_builder_2(_coconut_lambda_locals_2, _coconut_lambda_refs_2):  #417 (line in Coconut source)
        if TYPE_CHECKING:  #417 (line in Coconut source)
            cmds = _coconut.typing.cast(_coconut.typing.Any, None)  #417 (line in Coconut source)
        else:  #417 (line in Coconut source)
            try: cmds = _coconut_lambda_locals_2['cmds'] if 'cmds' in _coconut_lambda_locals_2 else _coconut_lambda_refs_2()[0]()  #417 (line in Coconut source)
            except _coconut.NameError: pass  #417 (line in Coconut source)
        if TYPE_CHECKING:  #417 (line in Coconut source)
            _coconut_lambda_2 = (lambda _coconut_lambda_arg_0: ([(isOK(reason)) for [_coconut_wildcard, _coconut_wildcard, reason] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #420 (line in Coconut source)
        else:  #417 (line in Coconut source)
            @_coconut_tco  #417 (line in Coconut source)
            @_coconut_match_params('1 _coconut_match_arg_0')  #417 (line in Coconut source)
            def _coconut_lambda_2(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #417 (line in Coconut source)
                if TYPE_CHECKING:  #417 (line in Coconut source)
                    _coconut_match_set_name_reason = _coconut.unmatched  #417 (line in Coconut source)
                    reason = _coconut.unmatched  #420 (line in Coconut source)
                _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #420 (line in Coconut source)

                _coconut_match_args_len = _coconut.len(_coconut_match_args)  #417 (line in Coconut source)
                if not (_coconut_match_args_len == 1):  #417 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((_, _, reason))', _coconut_match_args, _coconut_match_kwargs)  #417 (line in Coconut source)
                _coconut_match_temp_72 = _coconut_match_args[0]  #417 (line in Coconut source)
                if not (((_coconut.isinstance(_coconut_match_temp_72, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_72, _coconut.list) or _coconut.isinstance(_coconut_match_temp_72, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_72, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_72) == 3)):  #417 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((_, _, reason))', _coconut_match_args, _coconut_match_kwargs)  #417 (line in Coconut source)
                _coconut_match_set_name_reason = _coconut_match_temp_72[2]  #417 (line in Coconut source)
                if _coconut_match_kwargs:  #417 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((_, _, reason))', _coconut_match_args, _coconut_match_kwargs)  #417 (line in Coconut source)
                reason = _coconut_match_set_name_reason  #417 (line in Coconut source)
                if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_72, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_72, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_72, _coconut.str_like_types)):  #417 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((_, _, reason))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #417 (line in Coconut source)
                return _coconut_tail_call_of(isOK)(reason)  #420 (line in Coconut source)

        return _coconut_lambda_2  #417 (line in Coconut source)
    prop = forAllCommands(memory("logic"), nothing, lambda cmds: saveCommands(  #417 (line in Coconut source)
        str(tmp_path / "saved"), cmds, monadicIO(  #418 (line in Coconut source)
            runCommands(memory("logic"), cmds).__fmap__(  #419 (line in Coconut source)
                ((lambda _coconut_lambda_arg_0: ([(isOK(reason)) for [_coconut_wildcard, _coconut_wildcard, reason] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_builder_2(_coconut.locals(), TYPE_CHECKING or (lambda: (lambda: cmds, ))))))))  #420 (line in Coconut source)
    assert not isSuccess(check(prop, 500))  #424 (line in Coconut source)
    path = max((tmp_path / "saved").iterdir())  #425 (line in Coconut source)
    if TYPE_CHECKING:  #426 (line in Coconut source)
        _coconut_lambda_3 = (lambda _coconut_lambda_arg_0: ([((isinstance)(reason, PostconditionFailed)) for [_coconut_wildcard, _coconut_wildcard, _coconut_wildcard, reason] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #429 (line in Coconut source)
    else:  #426 (line in Coconut source)
        @_coconut_tco  #426 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #426 (line in Coconut source)
        def _coconut_lambda_3(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #426 (line in Coconut source)
            if TYPE_CHECKING:  #426 (line in Coconut source)
                _coconut_match_set_name_reason = _coconut.unmatched  #426 (line in Coconut source)
                reason = _coconut.unmatched  #429 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #429 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #426 (line in Coconut source)
            if not (_coconut_match_args_len == 1):  #426 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((_, _, _, reason))', _coconut_match_args, _coconut_match_kwargs)  #426 (line in Coconut source)
            _coconut_match_temp_73 = _coconut_match_args[0]  #426 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_73, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_73, _coconut.list) or _coconut.isinstance(_coconut_match_temp_73, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_73, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_73) == 4)):  #426 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((_, _, _, reason))', _coconut_match_args, _coconut_match_kwargs)  #426 (line in Coconut source)
            _coconut_match_set_name_reason = _coconut_match_temp_73[3]  #426 (line in Coconut source)
            if _coconut_match_kwargs:  #426 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((_, _, _, reason))', _coconut_match_args, _coconut_match_kwargs)  #426 (line in Coconut source)
            reason = _coconut_match_set_name_reason  #426 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_73, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_73, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_73, _coconut.str_like_types)):  #426 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((_, _, _, reason))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #426 (line in Coconut source)
            return _coconut_tail_call_of((isinstance))(reason, PostconditionFailed)  #429 (line in Coconut source)

    found = check(monadicIO(runSavedCommands(  #426 (line in Coconut source)
        memory("logic"), str(path), Commands[Memory, Gave]  #427 (line in Coconut source)
        ).__fmap__(  #428 (line in Coconut source)
        ((lambda _coconut_lambda_arg_0: ([((isinstance)(reason, PostconditionFailed)) for [_coconut_wildcard, _coconut_wildcard, _coconut_wildcard, reason] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_3)))  #429 (line in Coconut source)
        , 1)  #430 (line in Coconut source)
    assert isSuccess(found)  #431 (line in Coconut source)
    capsys.readouterr()  #432 (line in Coconut source)



def test_names():  #435 (line in Coconut source)
    assert cmdNames(Create()) == ["Create", "ReadRef", "Write", "Increment"]  #436 (line in Coconut source)
    assert cmdNames(5) == []  #437 (line in Coconut source)



def test_mock_mismatch():  #440 (line in Coconut source)
    sm = memory()._replace(mock=lambda m, cmd: pure(Written()))  #441 (line in Coconut source)
    cmds = Commands([Command(Create(), Written(), []),])  #442 (line in Coconut source)
    _, _, reason = unIO(runCommands_(sm, cmds))  #443 (line in Coconut source)
    assert (isinstance)(reason, MockSemanticsMismatch)  #444 (line in Coconut source)



def test_invariant():  #447 (line in Coconut source)
    sm = memory()._replace(invariant=lambda m: (_coconut_op_U2e_U3c)(len(m.refs), 2))  #448 (line in Coconut source)
    cmds = Commands([  #449 (line in Coconut source)
        Command(Create(), Created(Reference(Symbolic(Var(i)))), [Var(i),])  #450 (line in Coconut source)
        for i in range(4)])  #451 (line in Coconut source)
    hist, _, reason = unIO(runCommands_(sm, cmds))  #453 (line in Coconut source)
    assert reason == InvariantBroken("PredicateC (2 :>= 2)")  #454 (line in Coconut source)



def test_cleanup():  #457 (line in Coconut source)
    cleaned: T.List[int] = []  #458 (line in Coconut source)
    sm = memory("crash")._replace(cleanup=lambda m: pure(cleaned.append(len(m.refs))))  #459 (line in Coconut source)
    ref = Reference(Symbolic(Var(0)))  #460 (line in Coconut source)
    cmds = Commands([  #461 (line in Coconut source)
        Command(Create(), Created(ref), [Var(0),]), Command(Write(ref, 1), Written(), [])])  #462 (line in Coconut source)
    _, _, reason = unIO(runCommands_(sm, cmds))  #464 (line in Coconut source)
    assert (isinstance)(reason, ExceptionThrown)  #465 (line in Coconut source)
    assert cleaned == [1,]  #466 (line in Coconut source)



def test_deadlock():  #469 (line in Coconut source)
    sm = jugs._replace(precondition=lambda m, cmd: False)  #470 (line in Coconut source)
    exc = raised(lambda: _many(generateCommands(sm, Just(1)), 1))  #471 (line in Coconut source)
    assert "A deadlock occurred" in str(exc)  #472 (line in Coconut source)


# Giving out numbered tickets, by processes that don't lock:



@_coconut_tco  #478 (line in Coconut source)
def _ticket_machine(  #478 (line in Coconut source)
    take: T.Any,  #479 (line in Coconut source)
    tickets: T.List[int]  #480 (line in Coconut source)
    ) -> StateMachine[T.Any, T.Any, T.Any]:  #481 (line in Coconut source)
    return _coconut_tail_call_of(StateMachine)(  #482 (line in Coconut source)
        initModel=0,  #483 (line in Coconut source)
        transition=lambda n, cmd, resp: n + 1,  #484 (line in Coconut source)
        precondition=lambda n, cmd: True,  #485 (line in Coconut source)
        postcondition=lambda n, cmd, resp: (_coconut_op_U2e_U3d_U3d)(resp, n + 1),  #486 (line in Coconut source)
        generator=lambda n: elements(["take",]),  #487 (line in Coconut source)
        semantics=lambda _: take,  #488 (line in Coconut source)
        mock=lambda n, cmd: pure(n + 1),  #489 (line in Coconut source)
        cleanup=lambda _: pure(tickets.clear()))  #490 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_ticket_machine)  #478 (line in Coconut source)


def test_box_drawing(capsys):  #494 (line in Coconut source)
    tickets: T.List[int] = []  #495 (line in Coconut source)

    @_coconut_tco  #497 (line in Coconut source)
    def take():  #497 (line in Coconut source)
        n = len(tickets)  #498 (line in Coconut source)
        return _coconut_tail_call_of(ident)(n + 1, side_effect=lambda _: (time.sleep(0.002), tickets.append(n)))  #499 (line in Coconut source)


    machine = _ticket_machine(IO(take), tickets)  #501 (line in Coconut source)
    assert isSuccess(check(_sequential(machine), 20))  #502 (line in Coconut source)
    assert not isSuccess(check(_parallel(machine), 100))  #503 (line in Coconut source)
    printed = capsys.readouterr().out  #504 (line in Coconut source)
    assert "┌" in printed, TYPE_CHECKING or _coconut_assert_msg('"\u250c" in printed', 'printed', printed)  #505 (line in Coconut source)
    assert "PredicateC" in printed, TYPE_CHECKING or _coconut_assert_msg('"PredicateC" in printed', 'printed', printed)  #506 (line in Coconut source)



def test_boxes():  #509 (line in Coconut source)
    assert "\n".join(exec_(  #510 (line in Coconut source)
        ["one", "1"],  #511 (line in Coconut source)
        [(Open(), 1, "a"), (Open(), 2, "bbbb"), (Close(), 1, "x"), (Close(), 2, "y")]  #512 (line in Coconut source)
        )) == """
┌─────┐
│ one │
│ → 1 │
└─────┘
┌─────┐ │         
│ a   │ │         
│     │ │ ┌──────┐
│     │ │ │ bbbb │
│ → x │ │ │      │
└─────┘ │ │      │
        │ │  → y │
        │ └──────┘
"""[1:-1]  #526 (line in Coconut source)



def test_interleavings():  #529 (line in Coconut source)
    events = [  #530 (line in Coconut source)
        (Pid(1), Invocation("a", [])),  #531 (line in Coconut source)
        (Pid(2), Invocation("b", [])),  #532 (line in Coconut source)
        (Pid(1), Response(1)),  #533 (line in Coconut source)
        (Pid(1), Invocation("c", [])),  #534 (line in Coconut source)
        (Pid(2), Response(2)),  #535 (line in Coconut source)
        (Pid(1), Response(3))]  #536 (line in Coconut source)

    def orders(forest):  #539 (line in Coconut source)
        return [[node.rootLabel.command, *rest]  #540 (line in Coconut source)
            for node in forest  #541 (line in Coconut source)
            for rest in orders(node.subForest) or [[],]]  #542 (line in Coconut source)


    assert sorted(orders(interleavings(events))) == [  #545 (line in Coconut source)
        ["a", "b", "c"], ["a", "c", "b"], ["b", "a", "c"]]  #546 (line in Coconut source)
    assert [op.command for op in operationsPath(interleavings(events))] == [  #548 (line in Coconut source)
        "a",  #549 (line in Coconut source)
        "b",  #550 (line in Coconut source)
        "c"]  #551 (line in Coconut source)



def test_linearise():  #555 (line in Coconut source)
    machine = _ticket_machine(None, [])  #556 (line in Coconut source)
    events = [  #557 (line in Coconut source)
        (Pid(1), Invocation("take", [])),  #558 (line in Coconut source)
        (Pid(2), Invocation("take", [])),  #559 (line in Coconut source)
        (Pid(1), Response(2)),  #560 (line in Coconut source)
        (Pid(2), Response(1))]  #561 (line in Coconut source)
    assert boolean(linearise(machine, History(events)))  #563 (line in Coconut source)
    # the first was over before the second began, so it can't have come after
    assert not boolean(  #565 (line in Coconut source)
        linearise(machine, History([events[0], events[2], events[1], events[3]])))  #566 (line in Coconut source)



def test_parallel_safe():  #570 (line in Coconut source)
    ref = Reference(Symbolic(Var(0)))  #571 (line in Coconut source)
    create = Command(Create(), Created(ref), [Var(0),])  #572 (line in Coconut source)
    write = Command(Write(ref, 1), Written(), [])  #573 (line in Coconut source)
    model = Model([(ref, 0),])  #574 (line in Coconut source)
    assert parallelSafe(memory(), model, Commands([write, write]))  #575 (line in Coconut source)
    assert not parallelSafe(memory(), Model([]), Commands([create, write]))  #576 (line in Coconut source)



def test_labels():  #579 (line in Coconut source)
    sm = memory()  #580 (line in Coconut source)
    cmds = generateCommands(sm, Just(20)).run(20, random.Random(3))  #581 (line in Coconut source)
    events = execCmds(sm, cmds)  #582 (line in Coconut source)
    assert len(events) == len(cmds.unCommands)  #583 (line in Coconut source)
    assert classify([maximum(lambda event: Just(len(event.eventAfter.refs))),], events) == [  #584 (line in Coconut source)
        max((len(event.eventAfter.refs) for event in events)),]  #585 (line in Coconut source)



def test_labelled_examples(capsys):  #589 (line in Coconut source)
    unIO(showLabelledExamples_(memory(), Just(5), 50, (  #590 (line in Coconut source)
        lambda events: ["two",] if any(  #591 (line in Coconut source)
            (len(event.eventAfter.refs) > 1 for event in events)  #592 (line in Coconut source)
        ) else [])  #593 (line in Coconut source)
        , const(True)))  #594 (line in Coconut source)
    printed = capsys.readouterr().out  #595 (line in Coconut source)
    assert "two" in printed, TYPE_CHECKING or _coconut_assert_msg('"two" in printed', 'printed', printed)  #596 (line in Coconut source)
    assert "Used replaySeed 5" in printed, TYPE_CHECKING or _coconut_assert_msg('"Used replaySeed 5" in printed', 'printed', printed)  #597 (line in Coconut source)



def test_rank2():  #600 (line in Coconut source)
    x = Write(Reference(Symbolic(Var(3))), 5)  #601 (line in Coconut source)
    assert references([{"a": x}, (x, 1)]) == [Reference(Symbolic(Var(3))),] * 2  #602 (line in Coconut source)
    assert fmap_(const(Concrete("ref")), {"a": x}) == {"a": Write(reference("ref"), 5)}  # type: ignore  #603 (line in Coconut source)
    assert show(Opaque(object())) == "Opaque"  #604 (line in Coconut source)
