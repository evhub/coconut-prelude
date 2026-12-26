#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xf1a0f7ff

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../prelude-source/Hedgehog/__init__.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Hedgehog: property-based testing where shrinking comes for free (the hedgehog
package).

    from prelude.Hedgehog import *
    from prelude.Hedgehog import operator ===

    @property
    async def prop_reverse():
        xs = await forAll(Gen.list(Range.linear(0, 100), Gen.alpha))
        return reverse(reverse(xs)) === xs

    if __name__ == "__main__":
        defaultMain([checkSequential(discover())])

In QuickCheck, a type has a way to shrink its values, which knows nothing of
how they were generated. Here, a generator makes a value along with everything
that it can shrink to, so a shrunk value always could have been generated, and
nothing has to be written for new types. When a property fails, the report has
the source of the test, with the smallest values that make it fail and the
line where it did.

A property is a do block of PropertyT, which draws from generators with forAll
and checks with (===), diff, assert_, and so on. Its result is its last action,
so it returns the last check (or success). evalIO runs an IO action. Any
exception fails the test, and the report says where it came from.

Gen and Range are Hedgehog.Gen and Hedgehog.Range, for Gen.int, Range.linear,
and the rest; their types are Gen.Gen and Range.Range (or GenT). To keep
Python's own property and eval, name what you need instead of using *.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev75', '39', True)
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
from __coconut__ import *  # pyright: ignore[reportAssignmentType]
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

if not TYPE_CHECKING and _coconut_sys.version_info < (3, 11):
    BaseExceptionGroup, ExceptionGroup = _coconut.BaseExceptionGroup, _coconut.ExceptionGroup


if TYPE_CHECKING:  #33 (line in Coconut source)
    import typing as T  #33 (line in Coconut source)
else:  #33 (line in Coconut source)
    try:  #33 (line in Coconut source)
        T = _coconut.typing  #33 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #33 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #33 (line in Coconut source)
import sys as _sys  #34 (line in Coconut source)
import types as _types  #35 (line in Coconut source)

from prelude.GHC.Stack import _calling_frame  #37 (line in Coconut source)
from prelude.Hedgehog import Gen  # NOQA (re-exported)  #38 (line in Coconut source)
from prelude.Hedgehog import Range  # NOQA (re-exported)  #38 (line in Coconut source)
from prelude.Hedgehog.Internal.Gen import GenT  # NOQA (re-exported)  #39 (line in Coconut source)
from prelude.Hedgehog.Internal.Property import eval  # NOQA (re-exported)  #40 (line in Coconut source)
from prelude.Hedgehog.Internal.Property import property  # NOQA (re-exported)  #40 (line in Coconut source)
from prelude.Hedgehog.Internal.Property import Group  # NOQA (re-exported)  #40 (line in Coconut source)
from prelude.Hedgehog.Internal.Property import Property  # NOQA (re-exported)  #40 (line in Coconut source)
from prelude.Hedgehog.Internal.Property import PropertyT  # NOQA (re-exported)  #40 (line in Coconut source)
from prelude.Hedgehog.Internal.Property import Skip  # NOQA (re-exported)  #40 (line in Coconut source)
from prelude.Hedgehog.Internal.Property import SkipNothing  # NOQA (re-exported)  #40 (line in Coconut source)
from prelude.Hedgehog.Internal.Property import SkipToShrink  # NOQA (re-exported)  #40 (line in Coconut source)
from prelude.Hedgehog.Internal.Property import SkipToTest  # NOQA (re-exported)  #40 (line in Coconut source)
from prelude.Hedgehog.Internal.Property import Test  # NOQA (re-exported)  #40 (line in Coconut source)
from prelude.Hedgehog.Internal.Property import TestT  # NOQA (re-exported)  #40 (line in Coconut source)
from prelude.Hedgehog.Internal.Property import annotate  # NOQA (re-exported)  #40 (line in Coconut source)
from prelude.Hedgehog.Internal.Property import annotateShow  # NOQA (re-exported)  #40 (line in Coconut source)
from prelude.Hedgehog.Internal.Property import assert_  # NOQA (re-exported)  #40 (line in Coconut source)
from prelude.Hedgehog.Internal.Property import classify  # NOQA (re-exported)  #40 (line in Coconut source)
from prelude.Hedgehog.Internal.Property import collect  # NOQA (re-exported)  #40 (line in Coconut source)
from prelude.Hedgehog.Internal.Property import cover  # NOQA (re-exported)  #40 (line in Coconut source)
from prelude.Hedgehog.Internal.Property import diff  # NOQA (re-exported)  #40 (line in Coconut source)
from prelude.Hedgehog.Internal.Property import discard  # NOQA (re-exported)  #40 (line in Coconut source)
from prelude.Hedgehog.Internal.Property import evalEither  # NOQA (re-exported)  #40 (line in Coconut source)
from prelude.Hedgehog.Internal.Property import evalEitherM  # NOQA (re-exported)  #40 (line in Coconut source)
from prelude.Hedgehog.Internal.Property import evalExceptT  # NOQA (re-exported)  #40 (line in Coconut source)
from prelude.Hedgehog.Internal.Property import evalIO  # NOQA (re-exported)  #40 (line in Coconut source)
from prelude.Hedgehog.Internal.Property import evalM  # NOQA (re-exported)  #40 (line in Coconut source)
from prelude.Hedgehog.Internal.Property import evalMaybe  # NOQA (re-exported)  #40 (line in Coconut source)
from prelude.Hedgehog.Internal.Property import evalMaybeM  # NOQA (re-exported)  #40 (line in Coconut source)
from prelude.Hedgehog.Internal.Property import evalNF  # NOQA (re-exported)  #40 (line in Coconut source)
from prelude.Hedgehog.Internal.Property import failure  # NOQA (re-exported)  #40 (line in Coconut source)
from prelude.Hedgehog.Internal.Property import footnote  # NOQA (re-exported)  #40 (line in Coconut source)
from prelude.Hedgehog.Internal.Property import footnoteShow  # NOQA (re-exported)  #40 (line in Coconut source)
from prelude.Hedgehog.Internal.Property import forAll  # NOQA (re-exported)  #40 (line in Coconut source)
from prelude.Hedgehog.Internal.Property import forAllT  # NOQA (re-exported)  #40 (line in Coconut source)
from prelude.Hedgehog.Internal.Property import forAllWith  # NOQA (re-exported)  #40 (line in Coconut source)
from prelude.Hedgehog.Internal.Property import forAllWithT  # NOQA (re-exported)  #40 (line in Coconut source)
from prelude.Hedgehog.Internal.Property import label  # NOQA (re-exported)  #40 (line in Coconut source)
from prelude.Hedgehog.Internal.Property import success  # NOQA (re-exported)  #40 (line in Coconut source)
from prelude.Hedgehog.Internal.Property import test  # NOQA (re-exported)  #40 (line in Coconut source)
from prelude.Hedgehog.Internal.Property import verifiedTermination  # NOQA (re-exported)  #40 (line in Coconut source)
from prelude.Hedgehog.Internal.Property import withConfidence  # NOQA (re-exported)  #40 (line in Coconut source)
from prelude.Hedgehog.Internal.Property import withDiscards  # NOQA (re-exported)  #40 (line in Coconut source)
from prelude.Hedgehog.Internal.Property import withRetries  # NOQA (re-exported)  #40 (line in Coconut source)
from prelude.Hedgehog.Internal.Property import withShrinks  # NOQA (re-exported)  #40 (line in Coconut source)
from prelude.Hedgehog.Internal.Property import withSkip  # NOQA (re-exported)  #40 (line in Coconut source)
from prelude.Hedgehog.Internal.Property import withTests  # NOQA (re-exported)  #40 (line in Coconut source)
from prelude.Hedgehog.Internal.Property import _coconut_op_U3d_U3d_U3d  # NOQA (re-exported)  #86 (line in Coconut source)
from prelude.Hedgehog.Internal.Property import _coconut_op_U2f_U3d_U3d  # NOQA (re-exported)  #86 (line in Coconut source)
from prelude.Hedgehog.Internal.Runner import check  # NOQA (re-exported)  #87 (line in Coconut source)
from prelude.Hedgehog.Internal.Runner import checkParallel  # NOQA (re-exported)  #87 (line in Coconut source)
from prelude.Hedgehog.Internal.Runner import checkSequential  # NOQA (re-exported)  #87 (line in Coconut source)
from prelude.Hedgehog.Internal.Runner import recheck  # NOQA (re-exported)  #87 (line in Coconut source)
from prelude.Hedgehog.Internal.Runner import recheckAt  # NOQA (re-exported)  #87 (line in Coconut source)
from prelude.Hedgehog.Internal.Seed import Seed  # NOQA (re-exported)  #90 (line in Coconut source)
from prelude.Hedgehog.Internal.State import Action  # NOQA (re-exported)  #91 (line in Coconut source)
from prelude.Hedgehog.Internal.State import Callback  # NOQA (re-exported)  #91 (line in Coconut source)
from prelude.Hedgehog.Internal.State import Command  # NOQA (re-exported)  #91 (line in Coconut source)
from prelude.Hedgehog.Internal.State import Concrete  # NOQA (re-exported)  #91 (line in Coconut source)
from prelude.Hedgehog.Internal.State import Ensure  # NOQA (re-exported)  #91 (line in Coconut source)
from prelude.Hedgehog.Internal.State import Opaque  # NOQA (re-exported)  #91 (line in Coconut source)
from prelude.Hedgehog.Internal.State import Parallel  # NOQA (re-exported)  #91 (line in Coconut source)
from prelude.Hedgehog.Internal.State import Require  # NOQA (re-exported)  #91 (line in Coconut source)
from prelude.Hedgehog.Internal.State import Sequential  # NOQA (re-exported)  #91 (line in Coconut source)
from prelude.Hedgehog.Internal.State import Symbolic  # NOQA (re-exported)  #91 (line in Coconut source)
from prelude.Hedgehog.Internal.State import Update  # NOQA (re-exported)  #91 (line in Coconut source)
from prelude.Hedgehog.Internal.State import Var  # NOQA (re-exported)  #91 (line in Coconut source)
from prelude.Hedgehog.Internal.State import concrete  # NOQA (re-exported)  #91 (line in Coconut source)
from prelude.Hedgehog.Internal.State import executeParallel  # NOQA (re-exported)  #91 (line in Coconut source)
from prelude.Hedgehog.Internal.State import executeSequential  # NOQA (re-exported)  #91 (line in Coconut source)
from prelude.Hedgehog.Internal.State import opaque  # NOQA (re-exported)  #91 (line in Coconut source)
from prelude.Hedgehog.Internal.Tripping import tripping  # NOQA (re-exported)  #95 (line in Coconut source)
from prelude.Hedgehog.Main import defaultMain  # NOQA (re-exported)  #96 (line in Coconut source)


@_coconut_tco  #99 (line in Coconut source)
def _group(prefix: str, names: T.Mapping[str, T.Any]) -> Group:  #99 (line in Coconut source)
    return _coconut_tail_call_of(Group)(names.get("__name__", "?"), [  #100 (line in Coconut source)
        (name, prop)  #101 (line in Coconut source)
        for name, prop in names.items()  #102 (line in Coconut source)
        if name.startswith(prefix) and (isinstance)(prop, Property)])  #103 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_group)  #99 (line in Coconut source)


def _callers_names() -> T.Mapping[str, T.Any]:  #107 (line in Coconut source)
    _coconut_where_frame_0 = _calling_frame("prelude.Hedgehog", _sys._getframe(1))  #109 (line in Coconut source)


    return {} if _coconut_where_frame_0 is None else _coconut_where_frame_0.f_globals  #108 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_callers_names)  #107 (line in Coconut source)


@_coconut_tco  #112 (line in Coconut source)
def discover(module: _coconut.typing.Optional[_types.ModuleType]=None) -> Group:  #112 (line in Coconut source)
    """
    discover :: TExpQ Group
    -- the properties in a module (by default, the one that this is called
    --  in, up to there) whose names start with prop_, in order
    """  #117 (line in Coconut source)
    found = _callers_names() if module is None else vars(module)  #118 (line in Coconut source)
    return _coconut_tail_call_of(_group)("prop_", found)  #119 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(discover)  #112 (line in Coconut source)


@_coconut_tco  #122 (line in Coconut source)
def discoverPrefix(prefix: str, module: _coconut.typing.Optional[_types.ModuleType]=None) -> Group:  #122 (line in Coconut source)
    """
    discoverPrefix :: String -> TExpQ Group
    """  #125 (line in Coconut source)
    found = _callers_names() if module is None else vars(module)  #126 (line in Coconut source)
    return _coconut_tail_call_of(_group)(prefix, found)  #127 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(discoverPrefix)  #122 (line in Coconut source)


__all__ = [  #130 (line in Coconut source)
    "Gen",  #131 (line in Coconut source)
    "Range",  #132 (line in Coconut source)
    "GenT",  #133 (line in Coconut source)
    "eval",  #134 (line in Coconut source)
    "property",  #135 (line in Coconut source)
    "Group",  #136 (line in Coconut source)
    "Property",  #137 (line in Coconut source)
    "PropertyT",  #138 (line in Coconut source)
    "Skip",  #139 (line in Coconut source)
    "SkipNothing",  #140 (line in Coconut source)
    "SkipToShrink",  #141 (line in Coconut source)
    "SkipToTest",  #142 (line in Coconut source)
    "Test",  #143 (line in Coconut source)
    "TestT",  #144 (line in Coconut source)
    "annotate",  #145 (line in Coconut source)
    "annotateShow",  #146 (line in Coconut source)
    "assert_",  #147 (line in Coconut source)
    "classify",  #148 (line in Coconut source)
    "collect",  #149 (line in Coconut source)
    "cover",  #150 (line in Coconut source)
    "diff",  #151 (line in Coconut source)
    "discard",  #152 (line in Coconut source)
    "evalEither",  #153 (line in Coconut source)
    "evalEitherM",  #154 (line in Coconut source)
    "evalExceptT",  #155 (line in Coconut source)
    "evalIO",  #156 (line in Coconut source)
    "evalM",  #157 (line in Coconut source)
    "evalMaybe",  #158 (line in Coconut source)
    "evalMaybeM",  #159 (line in Coconut source)
    "evalNF",  #160 (line in Coconut source)
    "failure",  #161 (line in Coconut source)
    "footnote",  #162 (line in Coconut source)
    "footnoteShow",  #163 (line in Coconut source)
    "forAll",  #164 (line in Coconut source)
    "forAllT",  #165 (line in Coconut source)
    "forAllWith",  #166 (line in Coconut source)
    "forAllWithT",  #167 (line in Coconut source)
    "label",  #168 (line in Coconut source)
    "success",  #169 (line in Coconut source)
    "test",  #170 (line in Coconut source)
    "verifiedTermination",  #171 (line in Coconut source)
    "withConfidence",  #172 (line in Coconut source)
    "withDiscards",  #173 (line in Coconut source)
    "withRetries",  #174 (line in Coconut source)
    "withShrinks",  #175 (line in Coconut source)
    "withSkip",  #176 (line in Coconut source)
    "withTests",  #177 (line in Coconut source)
    "check",  #178 (line in Coconut source)
    "checkParallel",  #179 (line in Coconut source)
    "checkSequential",  #180 (line in Coconut source)
    "recheck",  #181 (line in Coconut source)
    "recheckAt",  #182 (line in Coconut source)
    "Seed",  #183 (line in Coconut source)
    "Action",  #184 (line in Coconut source)
    "Callback",  #185 (line in Coconut source)
    "Command",  #186 (line in Coconut source)
    "Concrete",  #187 (line in Coconut source)
    "Ensure",  #188 (line in Coconut source)
    "Opaque",  #189 (line in Coconut source)
    "Parallel",  #190 (line in Coconut source)
    "Require",  #191 (line in Coconut source)
    "Sequential",  #192 (line in Coconut source)
    "Symbolic",  #193 (line in Coconut source)
    "Update",  #194 (line in Coconut source)
    "Var",  #195 (line in Coconut source)
    "concrete",  #196 (line in Coconut source)
    "executeParallel",  #197 (line in Coconut source)
    "executeSequential",  #198 (line in Coconut source)
    "opaque",  #199 (line in Coconut source)
    "tripping",  #200 (line in Coconut source)
    "defaultMain",  #201 (line in Coconut source)
    "discover",  #202 (line in Coconut source)
    "discoverPrefix", "_coconut_op_U3d_U3d_U3d", "_coconut_op_U2f_U3d_U3d"]  #203 (line in Coconut source)
