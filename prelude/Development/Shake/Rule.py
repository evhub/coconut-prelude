#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xc50b3aab

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../../prelude-source/Development/Shake/Rule.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Development.Shake.Rule: new kinds of rules, for things that aren't files.

A key is a data type whose base class says what its values are, as in
data Package(name: str) from RuleResult[str]. addBuiltinRule says what to do for
one that's needed (which can depend on rules that addUserRule adds), and
apply1 needs one.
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



if TYPE_CHECKING:  #10 (line in Coconut source)
    import typing as T  #10 (line in Coconut source)
else:  #10 (line in Coconut source)
    try:  #10 (line in Coconut source)
        T = _coconut.typing  #10 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #10 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #10 (line in Coconut source)

from prelude.base.io import IO  #12 (line in Coconut source)
from prelude.base.types import Unit  #13 (line in Coconut source)
from prelude.base.types import Maybe  #13 (line in Coconut source)
from prelude.Data.Binary import decode  #14 (line in Coconut source)
from prelude.Data.Binary import encode  #14 (line in Coconut source)
from prelude.Development.Shake.Internal.Core import BinaryOp  #15 (line in Coconut source)
from prelude.Development.Shake.Internal.Core import Rules  #15 (line in Coconut source)
from prelude.Development.Shake.Internal.Core import RunMode  #15 (line in Coconut source)
from prelude.Development.Shake.Internal.Core import RunResult  #15 (line in Coconut source)
from prelude.Development.Shake.Internal.Core import addBuiltinRuleAt  #15 (line in Coconut source)
from prelude.Development.Shake.Internal.Core import ruleLocation  #15 (line in Coconut source)
from prelude.Development.Shake.Internal.Monad import Action  #23 (line in Coconut source)
from prelude.Development.Shake.Internal.Action import lintTrackAllow  # NOQA (re-exported)  #24 (line in Coconut source)
from prelude.Development.Shake.Internal.Action import lintTrackRead  # NOQA (re-exported)  #24 (line in Coconut source)
from prelude.Development.Shake.Internal.Action import lintTrackWrite  # NOQA (re-exported)  #24 (line in Coconut source)
from prelude.Development.Shake.Internal.Core import ChangedNothing  # NOQA (re-exported)  #29 (line in Coconut source)
from prelude.Development.Shake.Internal.Core import ChangedRecomputeDiff  # NOQA (re-exported)  #29 (line in Coconut source)
from prelude.Development.Shake.Internal.Core import ChangedRecomputeSame  # NOQA (re-exported)  #29 (line in Coconut source)
from prelude.Development.Shake.Internal.Core import ChangedStore  # NOQA (re-exported)  #29 (line in Coconut source)
from prelude.Development.Shake.Internal.Core import RuleResult  # NOQA (re-exported)  #29 (line in Coconut source)
from prelude.Development.Shake.Internal.Core import RunChanged  # NOQA (re-exported)  #29 (line in Coconut source)
from prelude.Development.Shake.Internal.Core import RunDependenciesChanged  # NOQA (re-exported)  #29 (line in Coconut source)
from prelude.Development.Shake.Internal.Core import RunDependenciesSame  # NOQA (re-exported)  #29 (line in Coconut source)
from prelude.Development.Shake.Internal.Core import apply  # NOQA (re-exported)  #29 (line in Coconut source)
from prelude.Development.Shake.Internal.Core import addUserRule  # NOQA (re-exported)  #29 (line in Coconut source)
from prelude.Development.Shake.Internal.Core import apply1  # NOQA (re-exported)  #29 (line in Coconut source)
from prelude.Development.Shake.Internal.Core import getUserRuleList  # NOQA (re-exported)  #29 (line in Coconut source)
from prelude.Development.Shake.Internal.Core import getUserRuleMaybe  # NOQA (re-exported)  #29 (line in Coconut source)
from prelude.Development.Shake.Internal.Core import getUserRuleOne  # NOQA (re-exported)  #29 (line in Coconut source)
from prelude.Development.Shake.Internal.Core import noIdentity  # NOQA (re-exported)  #29 (line in Coconut source)
from prelude.Development.Shake.Internal.Core import noLint  # NOQA (re-exported)  #29 (line in Coconut source)
from prelude.Development.Shake.Internal.History import historyIsEnabled  # NOQA (re-exported)  #47 (line in Coconut source)
from prelude.Development.Shake.Internal.History import historyLoad  # NOQA (re-exported)  #47 (line in Coconut source)
from prelude.Development.Shake.Internal.History import historySave  # NOQA (re-exported)  #47 (line in Coconut source)


#: type BuiltinLint key value = key -> value -> IO (Maybe String)
#: -- whether a value is still right: if not, what it is now
if TYPE_CHECKING:  #56 (line in Coconut source)
    BuiltinLint = _coconut.TypeAliasType("BuiltinLint", '_coconut.typing.Callable[[T.Any, T.Any], IO[Maybe[str]]]')  # type: _coconut.typing.TypeAlias  #56 (line in Coconut source)
else:  #56 (line in Coconut source)
    BuiltinLint = _coconut_type_alias('BuiltinLint', '_coconut.typing.Callable[[T.Any, T.Any], IO[Maybe[str]]]', _coconut.globals())  #56 (line in Coconut source)


#: type BuiltinIdentity key value = key -> value -> Maybe ByteString
#: -- something that's different for different values, if they can be shared
if TYPE_CHECKING:  #60 (line in Coconut source)
    BuiltinIdentity = _coconut.TypeAliasType("BuiltinIdentity", '_coconut.typing.Callable[[T.Any, T.Any], Maybe[bytes]]')  # type: _coconut.typing.TypeAlias  #60 (line in Coconut source)
else:  #60 (line in Coconut source)
    BuiltinIdentity = _coconut_type_alias('BuiltinIdentity', '_coconut.typing.Callable[[T.Any, T.Any], Maybe[bytes]]', _coconut.globals())  #60 (line in Coconut source)


#: type BuiltinRun key value = key -> Maybe ByteString -> RunMode -> Action (RunResult value)
#: -- what to do, given what the last RunResult's runStore was, and whether what
#: --  the rule depended on has changed
if TYPE_CHECKING:  #65 (line in Coconut source)
    BuiltinRun = _coconut.TypeAliasType("BuiltinRun", '_coconut.typing.Callable[[T.Any, Maybe[bytes], RunMode], Action[RunResult[T.Any]]]')  # type: _coconut.typing.TypeAlias  #65 (line in Coconut source)
else:  #65 (line in Coconut source)
    BuiltinRun = _coconut_type_alias('BuiltinRun', '_coconut.typing.Callable[[T.Any, Maybe[bytes], RunMode], Action[RunResult[T.Any]]]', _coconut.globals())  #65 (line in Coconut source)



@_coconut_tco  #68 (line in Coconut source)
def addBuiltinRule(  #68 (line in Coconut source)
    tp: type,  #69 (line in Coconut source)
    lint: BuiltinLint,  #70 (line in Coconut source)
    identity: BuiltinIdentity,  #71 (line in Coconut source)
    run: BuiltinRun  #72 (line in Coconut source)
    ) -> Rules[Unit]:  #73 (line in Coconut source)
    """
    addBuiltinRule :: (RuleResult key ~ value, ShakeValue key, ...) => BuiltinLint key value -> BuiltinIdentity key value -> BuiltinRun key value -> Rules ()
    -- what to do for keys of type tp
    """  #77 (line in Coconut source)
    return _coconut_tail_call_of(addBuiltinRuleAt)(  #78 (line in Coconut source)
        ruleLocation(), tp, BinaryOp(encode, _coconut_partial(decode, tp)), lint, identity, run)  #79 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(addBuiltinRule)  #68 (line in Coconut source)


__all__ = [  #83 (line in Coconut source)
    "BuiltinLint",  #84 (line in Coconut source)
    "BuiltinIdentity",  #85 (line in Coconut source)
    "BuiltinRun",  #86 (line in Coconut source)
    "addBuiltinRule",  #87 (line in Coconut source)
    "RunMode",  #88 (line in Coconut source)
    "RunResult",  #89 (line in Coconut source)
    "lintTrackAllow",  #90 (line in Coconut source)
    "lintTrackRead",  #91 (line in Coconut source)
    "lintTrackWrite",  #92 (line in Coconut source)
    "ChangedNothing",  #93 (line in Coconut source)
    "ChangedRecomputeDiff",  #94 (line in Coconut source)
    "ChangedRecomputeSame",  #95 (line in Coconut source)
    "ChangedStore",  #96 (line in Coconut source)
    "RuleResult",  #97 (line in Coconut source)
    "RunChanged",  #98 (line in Coconut source)
    "RunDependenciesChanged",  #99 (line in Coconut source)
    "RunDependenciesSame",  #100 (line in Coconut source)
    "apply",  #101 (line in Coconut source)
    "addUserRule",  #102 (line in Coconut source)
    "apply1",  #103 (line in Coconut source)
    "getUserRuleList",  #104 (line in Coconut source)
    "getUserRuleMaybe",  #105 (line in Coconut source)
    "getUserRuleOne",  #106 (line in Coconut source)
    "noIdentity",  #107 (line in Coconut source)
    "noLint",  #108 (line in Coconut source)
    "historyIsEnabled",  #109 (line in Coconut source)
    "historyLoad",  #110 (line in Coconut source)
    "historySave"]  #111 (line in Coconut source)
