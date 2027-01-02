#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x9f358d6a

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../../prelude-source/Text/Ginger/Run/__init__.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Text.Ginger.Run: running templates.

Haskell finds out which type of output to make from the type of the result.
Here, easyRender and easyRenderM take it first: Html, where every value is
escaped unless it's HTML already, or str, where none are. Any other Monoid can
define a static __encodeGVal__(g).
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev144', '39', True)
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



if TYPE_CHECKING:  #10 (line in Coconut source)
    import typing as T  #10 (line in Coconut source)
else:  #10 (line in Coconut source)
    try:  #10 (line in Coconut source)
        T = _coconut.typing  #10 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #10 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #10 (line in Coconut source)

import prelude.Text.Ginger.Run.FuncUtils  # NOQA (so that its name is the module's)  #12 (line in Coconut source)
from prelude.base.classes import asTypeOf  #13 (line in Coconut source)
from prelude.base.classes import fmap  #13 (line in Coconut source)
from prelude.base.types import Either  #14 (line in Coconut source)
from prelude.base.types import Just  #14 (line in Coconut source)
from prelude.base.types import Left  #14 (line in Coconut source)
from prelude.base.types import Maybe  #14 (line in Coconut source)
from prelude.base.types import maybe  #14 (line in Coconut source)
from prelude.base.types import nothing  #14 (line in Coconut source)
from prelude.base.types import Right  #14 (line in Coconut source)
from prelude.Control.Monad.Writer import execWriter  #15 (line in Coconut source)
from prelude.Control.Monad.Writer import tell  #15 (line in Coconut source)
from prelude.Data.Maybe import fromMaybe  #16 (line in Coconut source)
from prelude.Text.Ginger.AST import annotation  #17 (line in Coconut source)
from prelude.Text.Ginger.AST import Block  #17 (line in Coconut source)
from prelude.Text.Ginger.AST import BlockRefS  #17 (line in Coconut source)
from prelude.Text.Ginger.AST import BoolLiteralE  #17 (line in Coconut source)
from prelude.Text.Ginger.AST import CallE  #17 (line in Coconut source)
from prelude.Text.Ginger.AST import CatchBlock  #17 (line in Coconut source)
from prelude.Text.Ginger.AST import DefMacroS  #17 (line in Coconut source)
from prelude.Text.Ginger.AST import DoE  #17 (line in Coconut source)
from prelude.Text.Ginger.AST import Expression  #17 (line in Coconut source)
from prelude.Text.Ginger.AST import ExpressionS  #17 (line in Coconut source)
from prelude.Text.Ginger.AST import ForS  #17 (line in Coconut source)
from prelude.Text.Ginger.AST import IfS  #17 (line in Coconut source)
from prelude.Text.Ginger.AST import IndentS  #17 (line in Coconut source)
from prelude.Text.Ginger.AST import InterpolationS  #17 (line in Coconut source)
from prelude.Text.Ginger.AST import LambdaE  #17 (line in Coconut source)
from prelude.Text.Ginger.AST import ListE  #17 (line in Coconut source)
from prelude.Text.Ginger.AST import LiteralS  #17 (line in Coconut source)
from prelude.Text.Ginger.AST import Macro  #17 (line in Coconut source)
from prelude.Text.Ginger.AST import MemberLookupE  #17 (line in Coconut source)
from prelude.Text.Ginger.AST import MultiS  #17 (line in Coconut source)
from prelude.Text.Ginger.AST import NullLiteralE  #17 (line in Coconut source)
from prelude.Text.Ginger.AST import NullS  #17 (line in Coconut source)
from prelude.Text.Ginger.AST import NumberLiteralE  #17 (line in Coconut source)
from prelude.Text.Ginger.AST import ObjectE  #17 (line in Coconut source)
from prelude.Text.Ginger.AST import PreprocessedIncludeS  #17 (line in Coconut source)
from prelude.Text.Ginger.AST import ScopedS  #17 (line in Coconut source)
from prelude.Text.Ginger.AST import SetVarS  #17 (line in Coconut source)
from prelude.Text.Ginger.AST import Statement  #17 (line in Coconut source)
from prelude.Text.Ginger.AST import StringLiteralE  #17 (line in Coconut source)
from prelude.Text.Ginger.AST import SwitchS  #17 (line in Coconut source)
from prelude.Text.Ginger.AST import Template  #17 (line in Coconut source)
from prelude.Text.Ginger.AST import TernaryE  #17 (line in Coconut source)
from prelude.Text.Ginger.AST import TryCatchS  #17 (line in Coconut source)
from prelude.Text.Ginger.AST import VarE  #17 (line in Coconut source)
from prelude.Text.Ginger.GVal import _from_dict  # NOQA (private)  # NOQA (private)  #24 (line in Coconut source)
from prelude.Text.Ginger.GVal import _from_list  # NOQA (private)  # NOQA (private)  #24 (line in Coconut source)
from prelude.Text.Ginger.GVal import Arguments  # NOQA (private)  # NOQA (private)  #24 (line in Coconut source)
from prelude.Text.Ginger.GVal import fromFunction  # NOQA (private)  # NOQA (private)  #24 (line in Coconut source)
from prelude.Text.Ginger.GVal import GVal  # NOQA (private)  # NOQA (private)  #24 (line in Coconut source)
from prelude.Text.Ginger.GVal import lookupLoose  # NOQA (private)  # NOQA (private)  #24 (line in Coconut source)
from prelude.Text.Ginger.GVal import lookupLooseDef  # NOQA (private)  # NOQA (private)  #24 (line in Coconut source)
from prelude.Text.Ginger.GVal import matchFuncArgs  # NOQA (private)  # NOQA (private)  #24 (line in Coconut source)
from prelude.Text.Ginger.GVal import null  # NOQA (private)  # NOQA (private)  #24 (line in Coconut source)
from prelude.Text.Ginger.GVal import toGVal  # NOQA (private)  # NOQA (private)  #24 (line in Coconut source)
from prelude.Text.Ginger.Parse import parseGinger  #36 (line in Coconut source)
from prelude.Text.Ginger.Run.Builtins import _with_args  # NOQA (private)  #37 (line in Coconut source)
from prelude.Text.Ginger.Run.Builtins import builtins_  # NOQA (private)  #37 (line in Coconut source)
from prelude.Text.Ginger.Run.Builtins import looseEquals  # NOQA (private)  #37 (line in Coconut source)
from prelude.Text.Ginger.Run.FuncUtils import extractArgs  #42 (line in Coconut source)
from prelude.Text.Ginger.Run.FuncUtils import extractArgsDefL  #42 (line in Coconut source)
from prelude.Text.Ginger.Run.FuncUtils import extractArgsL  #42 (line in Coconut source)
from prelude.Text.Ginger.Run.FuncUtils import extractArgsT  #42 (line in Coconut source)
from prelude.Text.Ginger.Run.Type import _Choosing  # NOQA (private)  # NOQA (private)  # NOQA (private)  # NOQA (private)  # NOQA (private)  #45 (line in Coconut source)
from prelude.Text.Ginger.Run.Type import _gets  # NOQA (private)  # NOQA (private)  # NOQA (private)  # NOQA (private)  # NOQA (private)  #45 (line in Coconut source)
from prelude.Text.Ginger.Run.Type import _Pure  # NOQA (private)  # NOQA (private)  # NOQA (private)  # NOQA (private)  # NOQA (private)  #45 (line in Coconut source)
from prelude.Text.Ginger.Run.Type import _Stating  # NOQA (private)  # NOQA (private)  # NOQA (private)  # NOQA (private)  # NOQA (private)  #45 (line in Coconut source)
from prelude.Text.Ginger.Run.Type import _Within  # NOQA (private)  # NOQA (private)  # NOQA (private)  # NOQA (private)  # NOQA (private)  #45 (line in Coconut source)
from prelude.Text.Ginger.Run.Type import AnyRuntimeError  # NOQA (private)  # NOQA (private)  # NOQA (private)  # NOQA (private)  # NOQA (private)  #45 (line in Coconut source)
from prelude.Text.Ginger.Run.Type import ArgumentsError  # NOQA (private)  # NOQA (private)  # NOQA (private)  # NOQA (private)  # NOQA (private)  #45 (line in Coconut source)
from prelude.Text.Ginger.Run.Type import easyContext  # NOQA (private)  # NOQA (private)  # NOQA (private)  # NOQA (private)  # NOQA (private)  #45 (line in Coconut source)
from prelude.Text.Ginger.Run.Type import easyContextEx  # NOQA (private)  # NOQA (private)  # NOQA (private)  # NOQA (private)  # NOQA (private)  #45 (line in Coconut source)
from prelude.Text.Ginger.Run.Type import encode  # NOQA (private)  # NOQA (private)  # NOQA (private)  # NOQA (private)  # NOQA (private)  #45 (line in Coconut source)
from prelude.Text.Ginger.Run.Type import EvalParseError  # NOQA (private)  # NOQA (private)  # NOQA (private)  # NOQA (private)  # NOQA (private)  #45 (line in Coconut source)
from prelude.Text.Ginger.Run.Type import GingerContext  # NOQA (private)  # NOQA (private)  # NOQA (private)  # NOQA (private)  # NOQA (private)  #45 (line in Coconut source)
from prelude.Text.Ginger.Run.Type import hoistContext  # NOQA (private)  # NOQA (private)  # NOQA (private)  # NOQA (private)  # NOQA (private)  #45 (line in Coconut source)
from prelude.Text.Ginger.Run.Type import hoistNewlines  # NOQA (private)  # NOQA (private)  # NOQA (private)  # NOQA (private)  # NOQA (private)  #45 (line in Coconut source)
from prelude.Text.Ginger.Run.Type import hoistRun  # NOQA (private)  # NOQA (private)  # NOQA (private)  # NOQA (private)  # NOQA (private)  #45 (line in Coconut source)
from prelude.Text.Ginger.Run.Type import hoistRunState  # NOQA (private)  # NOQA (private)  # NOQA (private)  # NOQA (private)  # NOQA (private)  #45 (line in Coconut source)
from prelude.Text.Ginger.Run.Type import IndexError_  # NOQA (private)  # NOQA (private)  # NOQA (private)  # NOQA (private)  # NOQA (private)  #45 (line in Coconut source)
from prelude.Text.Ginger.Run.Type import liftRun  # NOQA (private)  # NOQA (private)  # NOQA (private)  # NOQA (private)  # NOQA (private)  #45 (line in Coconut source)
from prelude.Text.Ginger.Run.Type import liftRun2  # NOQA (private)  # NOQA (private)  # NOQA (private)  # NOQA (private)  # NOQA (private)  #45 (line in Coconut source)
from prelude.Text.Ginger.Run.Type import makeContext  # NOQA (private)  # NOQA (private)  # NOQA (private)  # NOQA (private)  # NOQA (private)  #45 (line in Coconut source)
from prelude.Text.Ginger.Run.Type import makeContext_  # NOQA (private)  # NOQA (private)  # NOQA (private)  # NOQA (private)  # NOQA (private)  #45 (line in Coconut source)
from prelude.Text.Ginger.Run.Type import makeContextExM_  # NOQA (private)  # NOQA (private)  # NOQA (private)  # NOQA (private)  # NOQA (private)  #45 (line in Coconut source)
from prelude.Text.Ginger.Run.Type import makeContextHtml  # NOQA (private)  # NOQA (private)  # NOQA (private)  # NOQA (private)  # NOQA (private)  #45 (line in Coconut source)
from prelude.Text.Ginger.Run.Type import makeContextHtmlExM  # NOQA (private)  # NOQA (private)  # NOQA (private)  # NOQA (private)  # NOQA (private)  #45 (line in Coconut source)
from prelude.Text.Ginger.Run.Type import makeContextHtmlM  # NOQA (private)  # NOQA (private)  # NOQA (private)  # NOQA (private)  # NOQA (private)  #45 (line in Coconut source)
from prelude.Text.Ginger.Run.Type import makeContextM  # NOQA (private)  # NOQA (private)  # NOQA (private)  # NOQA (private)  # NOQA (private)  #45 (line in Coconut source)
from prelude.Text.Ginger.Run.Type import makeContextM_  # NOQA (private)  # NOQA (private)  # NOQA (private)  # NOQA (private)  # NOQA (private)  #45 (line in Coconut source)
from prelude.Text.Ginger.Run.Type import makeContextText  # NOQA (private)  # NOQA (private)  # NOQA (private)  # NOQA (private)  # NOQA (private)  #45 (line in Coconut source)
from prelude.Text.Ginger.Run.Type import makeContextTextExM  # NOQA (private)  # NOQA (private)  # NOQA (private)  # NOQA (private)  # NOQA (private)  #45 (line in Coconut source)
from prelude.Text.Ginger.Run.Type import makeContextTextM  # NOQA (private)  # NOQA (private)  # NOQA (private)  # NOQA (private)  # NOQA (private)  #45 (line in Coconut source)
from prelude.Text.Ginger.Run.Type import NotAFunctionError  # NOQA (private)  # NOQA (private)  # NOQA (private)  # NOQA (private)  # NOQA (private)  #45 (line in Coconut source)
from prelude.Text.Ginger.Run.Type import Run  # NOQA (private)  # NOQA (private)  # NOQA (private)  # NOQA (private)  # NOQA (private)  #45 (line in Coconut source)
from prelude.Text.Ginger.Run.Type import runRun  # NOQA (private)  # NOQA (private)  # NOQA (private)  # NOQA (private)  # NOQA (private)  #45 (line in Coconut source)
from prelude.Text.Ginger.Run.Type import runtimeErrorMessage  # NOQA (private)  # NOQA (private)  # NOQA (private)  # NOQA (private)  # NOQA (private)  #45 (line in Coconut source)
from prelude.Text.Ginger.Run.Type import runtimeErrorWhat  # NOQA (private)  # NOQA (private)  # NOQA (private)  # NOQA (private)  # NOQA (private)  #45 (line in Coconut source)
from prelude.Text.Ginger.Run.Type import runtimeErrorWhere  # NOQA (private)  # NOQA (private)  # NOQA (private)  # NOQA (private)  # NOQA (private)  #45 (line in Coconut source)
from prelude.Text.Ginger.Run.Type import RuntimeError_  # NOQA (private)  # NOQA (private)  # NOQA (private)  # NOQA (private)  # NOQA (private)  #45 (line in Coconut source)
from prelude.Text.Ginger.Run.Type import RuntimeErrorAt  # NOQA (private)  # NOQA (private)  # NOQA (private)  # NOQA (private)  # NOQA (private)  #45 (line in Coconut source)
from prelude.Text.Ginger.Run.Type import RunState  # NOQA (private)  # NOQA (private)  # NOQA (private)  # NOQA (private)  # NOQA (private)  #45 (line in Coconut source)
from prelude.Text.Ginger.Run.Type import throwHere  # NOQA (private)  # NOQA (private)  # NOQA (private)  # NOQA (private)  # NOQA (private)  #45 (line in Coconut source)
from prelude.Text.Ginger.Run.Type import TypeError_  # NOQA (private)  # NOQA (private)  # NOQA (private)  # NOQA (private)  # NOQA (private)  #45 (line in Coconut source)
from prelude.Text.Ginger.Run.Type import UndefinedBlockError  # NOQA (private)  # NOQA (private)  # NOQA (private)  # NOQA (private)  # NOQA (private)  #45 (line in Coconut source)
from prelude.Text.Ginger.Run.Type import warn  # NOQA (private)  # NOQA (private)  # NOQA (private)  # NOQA (private)  # NOQA (private)  #45 (line in Coconut source)
from prelude.Text.Ginger.Run.Type import warnFromMaybe  # NOQA (private)  # NOQA (private)  # NOQA (private)  # NOQA (private)  # NOQA (private)  #45 (line in Coconut source)
from prelude.Text.Ginger.Run.Type import withSourcePos  # NOQA (private)  # NOQA (private)  # NOQA (private)  # NOQA (private)  # NOQA (private)  #45 (line in Coconut source)
from prelude.Text.Ginger.Run.VM import _as_before  # NOQA (private)  #92 (line in Coconut source)
from prelude.Text.Ginger.Run.VM import capturing  # NOQA (private)  #92 (line in Coconut source)
from prelude.Text.Ginger.Run.VM import getVar  # NOQA (private)  #92 (line in Coconut source)
from prelude.Text.Ginger.Run.VM import setVar  # NOQA (private)  #92 (line in Coconut source)
from prelude.Text.Ginger.Run.VM import setVars  # NOQA (private)  #92 (line in Coconut source)
from prelude.Text.Ginger.Run.VM import withLocalScope  # NOQA (private)  #92 (line in Coconut source)
from prelude.Text.Ginger.Run.VM import withLocalState  # NOQA (private)  #92 (line in Coconut source)
from prelude.base.show import show  #96 (line in Coconut source)

if TYPE_CHECKING:  #98 (line in Coconut source)
    _Result = _coconut.TypeAliasType("_Result", 'Run[GVal]')  # type: _coconut.typing.TypeAlias  #98 (line in Coconut source)
else:  #98 (line in Coconut source)
    _Result = _coconut_type_alias('_Result', 'Run[GVal]', _coconut.globals())  #98 (line in Coconut source)

if TYPE_CHECKING:  #99 (line in Coconut source)
    _Expr = _coconut.TypeAliasType("_Expr", 'Expression[T.Any]')  # type: _coconut.typing.TypeAlias  #99 (line in Coconut source)
else:  #99 (line in Coconut source)
    _Expr = _coconut_type_alias('_Expr', 'Expression[T.Any]', _coconut.globals())  #99 (line in Coconut source)

if TYPE_CHECKING:  #100 (line in Coconut source)
    _Stmt = _coconut.TypeAliasType("_Stmt", 'Statement[T.Any]')  # type: _coconut.typing.TypeAlias  #100 (line in Coconut source)
else:  #100 (line in Coconut source)
    _Stmt = _coconut_type_alias('_Stmt', 'Statement[T.Any]', _coconut.globals())  #100 (line in Coconut source)



@_coconut_tco  #103 (line in Coconut source)
def easyRenderM(  #103 (line in Coconut source)
    tp: T.Any,  #104 (line in Coconut source)
    emit: _coconut.typing.Callable[[T.Any], T.Any],  #105 (line in Coconut source)
    context: T.Any,  #106 (line in Coconut source)
    template: Template[T.Any]  #107 (line in Coconut source)
    ) -> T.Any:  #108 (line in Coconut source)
    """
    easyRenderM :: (Monad m, ContextEncodable h, Monoid h, …) => (h -> m ()) -> v -> Template p -> m (Either (RuntimeError p) (GVal (Run p m h)))
    -- render a template, whose variables are what's in a dict or a record,
    --  with an action that writes each piece of its output
    """  #113 (line in Coconut source)
    return _coconut_tail_call_of(runGingerT)(easyContext(tp, emit, context), template)  #114 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(easyRenderM)  #103 (line in Coconut source)


@_coconut_tco  #117 (line in Coconut source)
def easyRender(tp: T.Any, context: T.Any, template: Template[T.Any]) -> T.Any:  #117 (line in Coconut source)
    """
    easyRender :: (ContextEncodable h, Monoid h, …) => v -> Template p -> h
    -- a template's output; if it has an error, that's what came before it
    """  #121 (line in Coconut source)
    return _coconut_tail_call_of(runGinger)(easyContext(tp, tell, context), template)  #122 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(easyRender)  #117 (line in Coconut source)


@_coconut_tco  #125 (line in Coconut source)
def runGinger(context: GingerContext[T.Any], template: Template[T.Any]) -> T.Any:  #125 (line in Coconut source)
    """
    runGinger :: (Monoid h, …) => GingerContext p (Writer h) h -> Template p -> h
    """  #128 (line in Coconut source)
    return _coconut_tail_call_of((asTypeOf))(execWriter(runGingerT(context, template)), context.contextEncode(null))  #129 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runGinger)  #125 (line in Coconut source)


@_coconut_tco  #132 (line in Coconut source)
def runGingerT(context: GingerContext[T.Any], template: Template[T.Any]) -> T.Any:  #132 (line in Coconut source)
    """
    runGingerT :: (Monoid h, Monad m, …) => GingerContext p m h -> Template p -> m (Either (RuntimeError p) (GVal (Run p m h)))
    """  #135 (line in Coconut source)
    return _coconut_tail_call_of(runRun(  #136 (line in Coconut source)
        runTemplate(template), _starting(template)._replace(rsContext=context)  #137 (line in Coconut source)
        ).__fmap__)(_coconut.operator.itemgetter((0)))  #138 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runGingerT)  #132 (line in Coconut source)


@_coconut_tco  #141 (line in Coconut source)
def _starting(template: Template[T.Any]) -> RunState:  #141 (line in Coconut source)
    return _coconut_tail_call_of(RunState)(  #141 (line in Coconut source)
        rsScope=_SCOPE,  #142 (line in Coconut source)
        rsCapture=None,  #143 (line in Coconut source)
        rsCurrentTemplate=template,  #144 (line in Coconut source)
        rsCurrentBlockName=nothing,  #145 (line in Coconut source)
        rsIndentation=nothing,  #146 (line in Coconut source)
        rsAtLineStart=True,  #147 (line in Coconut source)
        rsCurrentSourcePos=annotation(template),  #148 (line in Coconut source)
        rsContext=T.cast(T.Any, None))  #149 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_starting)  #141 (line in Coconut source)


if TYPE_CHECKING:  #153 (line in Coconut source)
    @_coconut_tco  #153 (line in Coconut source)
    def baseTemplate(template: Template[T.Any]) -> Template[T.Any]:  #153 (line in Coconut source)
        """The template at the end of a chain of {% extends %}."""  #153 (line in Coconut source)

        _coconut_case_fields_0 = _coconut_match_fields(None, Template, 'Template', 3)  # type: _coconut_matched_fields  #156 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #156 (line in Coconut source)
        if _coconut.isinstance(template, Template) and _coconut.bool():  #156 (line in Coconut source)
            _coconut_case_item_0 = _coconut.data_fields_tuple(_coconut.fields_of(Template)(template))[2]  #156 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_0, Just)  #156 (line in Coconut source)
            parent = _coconut.data_fields_tuple(_coconut.fields_of(Just)(_coconut_case_item_0))[0]  #156 (line in Coconut source)
            return baseTemplate(parent)  #156 (line in Coconut source)
        _coconut_case_template_0 = _coconut_sentinel  #157 (line in Coconut source)
        return _coconut_case_template_0  #157 (line in Coconut source)


else:  #153 (line in Coconut source)
    @_coconut_tco  #153 (line in Coconut source)
    @_coconut_match_params('0 template', {"template": 'Template[T.Any]', "return": 'Template[T.Any]'})  #153 (line in Coconut source)
    def baseTemplate(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #153 (line in Coconut source)
        """The template at the end of a chain of {% extends %}."""  #153 (line in Coconut source)
        while True:  #153 (line in Coconut source)

            _coconut_match_check_0 = False  # type: _coconut.bool  #153 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #153 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #153 (line in Coconut source)
            if not _coconut_match_check_0:  #156 (line in Coconut source)
                if _coconut_match_args_len == 1:  #156 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_match_args[0]  #156 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_0, Template if TYPE_CHECKING or _coconut_type(Template) is _coconut_type else _coconut_checkable(Template)):  #156 (line in Coconut source)
                        _coconut_match_temp_1 = _coconut_match_fields(_coconut_match_temp_0, Template, 'Template', 3)  # type: _coconut_matched_fields  #156 (line in Coconut source)
                        if _coconut_match_temp_1 is not None:  #156 (line in Coconut source)
                            _coconut_match_temp_2 = _coconut_match_temp_1[2]  #156 (line in Coconut source)
                            if _coconut.isinstance(_coconut_match_temp_2, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #156 (line in Coconut source)
                                _coconut_match_temp_3 = _coconut_match_fields(_coconut_match_temp_2, Just, 'Just', 1)  # type: _coconut_matched_fields  #156 (line in Coconut source)
                                if _coconut_match_temp_3 is not None:  #156 (line in Coconut source)
                                    _coconut_match_set_name_parent = _coconut_match_temp_3[0]  #156 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #156 (line in Coconut source)
                                        _coconut_match_check_0 = True  #156 (line in Coconut source)
                                elif not TYPE_CHECKING and _coconut_match_temp_3 is None:  #156 (line in Coconut source)
                                    _coconut_match_check_0 = None  #156 (line in Coconut source)
                                    _coconut_match_left_out_0 = (_coconut_match_temp_2, Just, 'Just', 1, ())  #156 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_1 is None:  #156 (line in Coconut source)
                            _coconut_match_check_0 = None  #156 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_0, Template, 'Template', 3, ())  #156 (line in Coconut source)
                if _coconut_match_check_0:  #156 (line in Coconut source)
                    parent = _coconut_match_set_name_parent  #156 (line in Coconut source)

                    try:  #156 (line in Coconut source)
                        _coconut_tre_check_0 = baseTemplate is _coconut_recursive_func_0  #156 (line in Coconut source)
                    except _coconut.NameError:  #156 (line in Coconut source)
                        _coconut_tre_check_0 = False  #156 (line in Coconut source)
                    if not TYPE_CHECKING and _coconut_tre_check_0:  #156 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = (parent,), {}  #156 (line in Coconut source)
                        continue  #156 (line in Coconut source)
                    else:  #156 (line in Coconut source)
                        return _coconut_tail_call_of(baseTemplate)(parent)  #156 (line in Coconut source)


            if not _coconut_match_check_0:  #157 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("template" in _coconut_match_kwargs)):  #157 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("template")  #157 (line in Coconut source)
                    _coconut_match_set_name_template = _coconut_match_temp_4  #157 (line in Coconut source)
                    if not _coconut_match_kwargs:  #157 (line in Coconut source)
                        _coconut_match_check_0 = True  #157 (line in Coconut source)
                if _coconut_match_check_0:  #157 (line in Coconut source)
                    template = _coconut_match_set_name_template  #157 (line in Coconut source)

                    return template  #157 (line in Coconut source)



            if not _coconut_match_check_0:  #153 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def baseTemplate', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #153 (line in Coconut source)
            return None  #153 (line in Coconut source)

    _coconut_recursive_func_0 = baseTemplate  #153 (line in Coconut source)



@_coconut_tco  #160 (line in Coconut source)
def runTemplate(template: Template[T.Any]) -> _Result:  #160 (line in Coconut source)
    """
    runTemplate :: … => Template p -> Run p m h (GVal (Run p m h))
    """  #163 (line in Coconut source)
    return _coconut_tail_call_of(runStatement)(baseTemplate(template).templateBody)  #164 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runTemplate)  #160 (line in Coconut source)


@_coconut_tco  #167 (line in Coconut source)
def _including(template: Template[T.Any]) -> _Result:  #167 (line in Coconut source)
    """Another template, which has its own blocks, but not its own variables."""  #168 (line in Coconut source)
    return _coconut_tail_call_of(_Within)(  #169 (line in Coconut source)
        _coconut.operator.methodcaller("_replace", rsCurrentTemplate=template, rsCurrentBlockName=nothing),  #170 (line in Coconut source)
        withSourcePos(annotation(template), runTemplate(template)),  #171 (line in Coconut source)
        lambda outside, inside: inside._replace(  #172 (line in Coconut source)
            rsCurrentTemplate=outside.rsCurrentTemplate,  #173 (line in Coconut source)
            rsCurrentBlockName=outside.rsCurrentBlockName))  #174 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_including)  #167 (line in Coconut source)


@_coconut_tco  #179 (line in Coconut source)
def _run_block(name: str) -> _Result:  #179 (line in Coconut source)
    return _coconut_tail_call_of(_Choosing)(lambda st: maybe(  #180 (line in Coconut source)
        throwHere(UndefinedBlockError(name)),  #181 (line in Coconut source)
        lambda block: _Within(  #182 (line in Coconut source)
            _coconut.operator.methodcaller("_replace", rsCurrentBlockName=Just(name)),  #183 (line in Coconut source)
            runStatement(block.blockBody),  #184 (line in Coconut source)
            lambda outside, inside: inside._replace(  #185 (line in Coconut source)
                rsCurrentBlockName=outside.rsCurrentBlockName)),  #186 (line in Coconut source)
        _block_in(name, st.rsCurrentTemplate)))  #189 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_run_block)  #179 (line in Coconut source)


@_coconut_tco  #193 (line in Coconut source)
def _block_in(name: str, template: Template[T.Any]) -> Maybe[Block[T.Any]]:  #193 (line in Coconut source)
    if name in template.templateBlocks:  #194 (line in Coconut source)
        return _coconut_tail_call_of(Just)(template.templateBlocks[name])  #194 (line in Coconut source)
    return _coconut_tail_call_of(template.templateParent.__bind__)(_coconut_partial(_block_in, name))  #195 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_block_in)  #193 (line in Coconut source)


@_coconut_tco  #199 (line in Coconut source)
def runStatement(statement: _Stmt) -> _Result:  #199 (line in Coconut source)
    """
    runStatement :: … => Statement p -> Run p m h (GVal (Run p m h))
    """  #202 (line in Coconut source)
    return _coconut_tail_call_of(withSourcePos)(statement.at, _statement(statement))  #203 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runStatement)  #199 (line in Coconut source)


if TYPE_CHECKING:  #206 (line in Coconut source)
    @_coconut_tco  #206 (line in Coconut source)
    def _statement(statement: _Stmt) -> _Result:  #206 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #206 (line in Coconut source)
            if _coconut.isinstance(statement, _coconut.unhandled_data_type(NullS, 1)[0] or NullS) or _coconut.isinstance(statement, _coconut.unhandled_data_type(MultiS, 2)[0] or MultiS) or _coconut.isinstance(statement, _coconut.unhandled_data_type(LiteralS, 2)[0] or LiteralS) or _coconut.isinstance(statement, _coconut.unhandled_data_type(InterpolationS, 2)[0] or InterpolationS) or _coconut.isinstance(statement, _coconut.unhandled_data_type(ExpressionS, 2)[0] or ExpressionS) or _coconut.isinstance(statement, _coconut.unhandled_data_type(IfS, 4)[0] or IfS) or _coconut.isinstance(statement, _coconut.unhandled_data_type(SwitchS, 4)[0] or SwitchS) or _coconut.isinstance(statement, _coconut.unhandled_data_type(ForS, 5)[0] or ForS) or _coconut.isinstance(statement, _coconut.unhandled_data_type(SetVarS, 3)[0] or SetVarS) or _coconut.isinstance(statement, _coconut.unhandled_data_type(DefMacroS, 3)[0] or DefMacroS) or _coconut.isinstance(statement, _coconut.unhandled_data_type(BlockRefS, 2)[0] or BlockRefS) or _coconut.isinstance(statement, _coconut.unhandled_data_type(ScopedS, 2)[0] or ScopedS) or _coconut.isinstance(statement, _coconut.unhandled_data_type(IndentS, 3)[0] or IndentS) or _coconut.isinstance(statement, _coconut.unhandled_data_type(PreprocessedIncludeS, 2)[0] or PreprocessedIncludeS) or _coconut.isinstance(statement, _coconut.unhandled_data_type(TryCatchS, 4)[0] or TryCatchS):  #206 (line in Coconut source)
                pass  #206 (line in Coconut source)
            else:  #206 (line in Coconut source)
                _coconut.match_must_be_total(statement)  #206 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, NullS, 'NullS', 1)  # type: _coconut_matched_fields  #208 (line in Coconut source)
        _coconut_case_fields_3 = _coconut_match_fields(None, MultiS, 'MultiS', 2)  # type: _coconut_matched_fields  #209 (line in Coconut source)
        _coconut_case_fields_4 = _coconut_match_fields(None, LiteralS, 'LiteralS', 2)  # type: _coconut_matched_fields  #210 (line in Coconut source)
        _coconut_case_fields_5 = _coconut_match_fields(None, InterpolationS, 'InterpolationS', 2)  # type: _coconut_matched_fields  #211 (line in Coconut source)
        _coconut_case_fields_6 = _coconut_match_fields(None, ExpressionS, 'ExpressionS', 2)  # type: _coconut_matched_fields  #212 (line in Coconut source)
        _coconut_case_fields_7 = _coconut_match_fields(None, IfS, 'IfS', 4)  # type: _coconut_matched_fields  #213 (line in Coconut source)
        _coconut_case_fields_8 = _coconut_match_fields(None, SwitchS, 'SwitchS', 4)  # type: _coconut_matched_fields  #216 (line in Coconut source)
        _coconut_case_fields_9 = _coconut_match_fields(None, ForS, 'ForS', 5)  # type: _coconut_matched_fields  #219 (line in Coconut source)
        _coconut_case_fields_10 = _coconut_match_fields(None, SetVarS, 'SetVarS', 3)  # type: _coconut_matched_fields  #222 (line in Coconut source)
        _coconut_case_fields_11 = _coconut_match_fields(None, DefMacroS, 'DefMacroS', 3)  # type: _coconut_matched_fields  #225 (line in Coconut source)
        _coconut_case_fields_12 = _coconut_match_fields(None, BlockRefS, 'BlockRefS', 2)  # type: _coconut_matched_fields  #228 (line in Coconut source)
        _coconut_case_fields_13 = _coconut_match_fields(None, ScopedS, 'ScopedS', 2)  # type: _coconut_matched_fields  #229 (line in Coconut source)
        _coconut_case_fields_14 = _coconut_match_fields(None, IndentS, 'IndentS', 3)  # type: _coconut_matched_fields  #230 (line in Coconut source)
        _coconut_case_fields_15 = _coconut_match_fields(None, PreprocessedIncludeS, 'PreprocessedIncludeS', 2)  # type: _coconut_matched_fields  #233 (line in Coconut source)
        _coconut_case_fields_16 = _coconut_match_fields(None, TryCatchS, 'TryCatchS', 4)  # type: _coconut_matched_fields  #234 (line in Coconut source)
        if _coconut.isinstance(statement, NullS):  #208 (line in Coconut source)
            return _Pure(null)  #208 (line in Coconut source)
        if _coconut.isinstance(statement, MultiS):  #209 (line in Coconut source)
            statements = _coconut.data_fields_tuple(_coconut.fields_of(MultiS)(statement))[1]  #209 (line in Coconut source)
            return _each(runStatement, statements, 0)  #209 (line in Coconut source)
        if _coconut.isinstance(statement, LiteralS):  #210 (line in Coconut source)
            text = _coconut.data_fields_tuple(_coconut.fields_of(LiteralS)(statement))[1]  #210 (line in Coconut source)
            return _echo(toGVal(text))  #210 (line in Coconut source)
        if _coconut.isinstance(statement, InterpolationS):  #211 (line in Coconut source)
            _coconut_case_expr_0 = _coconut.data_fields_tuple(_coconut.fields_of(InterpolationS)(statement))[1]  #211 (line in Coconut source)
            return runExpression(_coconut_case_expr_0).__bind__(_echo)  #211 (line in Coconut source)
        if _coconut.isinstance(statement, ExpressionS):  #212 (line in Coconut source)
            _coconut_case_expr_1 = _coconut.data_fields_tuple(_coconut.fields_of(ExpressionS)(statement))[1]  #212 (line in Coconut source)
            return runExpression(_coconut_case_expr_1)  #212 (line in Coconut source)
        if _coconut.isinstance(statement, IfS):  #213 (line in Coconut source)
            condition = _coconut.data_fields_tuple(_coconut.fields_of(IfS)(statement))[1]  #213 (line in Coconut source)
            yes = _coconut.data_fields_tuple(_coconut.fields_of(IfS)(statement))[2]  #213 (line in Coconut source)
            no = _coconut.data_fields_tuple(_coconut.fields_of(IfS)(statement))[3]  #213 (line in Coconut source)
            return runExpression(condition).__bind__(  #213 (line in Coconut source)
                lambda x: runStatement(yes if x.asBoolean else no))  #214 (line in Coconut source)
        if _coconut.isinstance(statement, SwitchS):  #216 (line in Coconut source)
            pivot = _coconut.data_fields_tuple(_coconut.fields_of(SwitchS)(statement))[1]  #216 (line in Coconut source)
            cases = _coconut.data_fields_tuple(_coconut.fields_of(SwitchS)(statement))[2]  #216 (line in Coconut source)
            default = _coconut.data_fields_tuple(_coconut.fields_of(SwitchS)(statement))[3]  #216 (line in Coconut source)
            return runExpression(pivot).__bind__(  #216 (line in Coconut source)
                lambda x: _switch(x, cases, default, 0))  #217 (line in Coconut source)
        if _coconut.isinstance(statement, ForS):  #219 (line in Coconut source)
            index = _coconut.data_fields_tuple(_coconut.fields_of(ForS)(statement))[1]  #219 (line in Coconut source)
            _coconut_case_name_0 = _coconut.data_fields_tuple(_coconut.fields_of(ForS)(statement))[2]  #219 (line in Coconut source)
            iteree = _coconut.data_fields_tuple(_coconut.fields_of(ForS)(statement))[3]  #219 (line in Coconut source)
            _coconut_case_body_0 = _coconut.data_fields_tuple(_coconut.fields_of(ForS)(statement))[4]  #219 (line in Coconut source)
            return runExpression(iteree).__bind__(  #219 (line in Coconut source)
                _coconut_partial(_loop, index, _coconut_case_name_0, _coconut_case_body_0, 0))  #220 (line in Coconut source)
        if _coconut.isinstance(statement, SetVarS):  #222 (line in Coconut source)
            _coconut_case_name_1 = _coconut.data_fields_tuple(_coconut.fields_of(SetVarS)(statement))[1]  #222 (line in Coconut source)
            value = _coconut.data_fields_tuple(_coconut.fields_of(SetVarS)(statement))[2]  #222 (line in Coconut source)
            return runExpression(value).__bind__(  #222 (line in Coconut source)
                lambda x: setVar(_coconut_case_name_1, x).__bind__(_nothing))  #223 (line in Coconut source)
        if _coconut.isinstance(statement, DefMacroS):  #225 (line in Coconut source)
            _coconut_case_name_2 = _coconut.data_fields_tuple(_coconut.fields_of(DefMacroS)(statement))[1]  #225 (line in Coconut source)
            macro = _coconut.data_fields_tuple(_coconut.fields_of(DefMacroS)(statement))[2]  #225 (line in Coconut source)
            return setVar(_coconut_case_name_2, macroToGVal(macro)).__bind__(  #225 (line in Coconut source)
                _nothing)  #226 (line in Coconut source)
        if _coconut.isinstance(statement, BlockRefS):  #228 (line in Coconut source)
            _coconut_case_name_3 = _coconut.data_fields_tuple(_coconut.fields_of(BlockRefS)(statement))[1]  #228 (line in Coconut source)
            return _run_block(_coconut_case_name_3)  #228 (line in Coconut source)
        if _coconut.isinstance(statement, ScopedS):  #229 (line in Coconut source)
            _coconut_case_body_1 = _coconut.data_fields_tuple(_coconut.fields_of(ScopedS)(statement))[1]  #229 (line in Coconut source)
            return withLocalScope(runStatement(_coconut_case_body_1))  #229 (line in Coconut source)
        if _coconut.isinstance(statement, IndentS):  #230 (line in Coconut source)
            indentation = _coconut.data_fields_tuple(_coconut.fields_of(IndentS)(statement))[1]  #230 (line in Coconut source)
            _coconut_case_body_2 = _coconut.data_fields_tuple(_coconut.fields_of(IndentS)(statement))[2]  #230 (line in Coconut source)
            return runExpression(indentation).__bind__(  #230 (line in Coconut source)
                lambda x: _indented(x, runStatement(_coconut_case_body_2)))  #231 (line in Coconut source)
        if _coconut.isinstance(statement, PreprocessedIncludeS):  #233 (line in Coconut source)
            template = _coconut.data_fields_tuple(_coconut.fields_of(PreprocessedIncludeS)(statement))[1]  #233 (line in Coconut source)
            return _including(template)  #233 (line in Coconut source)
        if _coconut.isinstance(statement, TryCatchS):  #234 (line in Coconut source)
            tried = _coconut.data_fields_tuple(_coconut.fields_of(TryCatchS)(statement))[1]  #234 (line in Coconut source)
            catches = _coconut.data_fields_tuple(_coconut.fields_of(TryCatchS)(statement))[2]  #234 (line in Coconut source)
            last = _coconut.data_fields_tuple(_coconut.fields_of(TryCatchS)(statement))[3]  #234 (line in Coconut source)
            return (runStatement(tried).__catchError__(_coconut_partial(_caught, catches)).__bind__(  #235 (line in Coconut source)
                    lambda x: runStatement(last).__bind__(lambda _: _Pure(x))))  #236 (line in Coconut source)


        raise _coconut.NotImplementedError  #206 (line in Coconut source)
else:  #206 (line in Coconut source)
    @_coconut_tco  #206 (line in Coconut source)
    @_coconut_match_params('1 statement', {"statement": '_Stmt', "return": '_Result'})  #206 (line in Coconut source)
    def _statement(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #206 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #206 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #206 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #206 (line in Coconut source)
        if not _coconut_match_check_1:  #208 (line in Coconut source)
            if _coconut_match_args_len == 1:  #208 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[0]  #208 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_5, NullS if TYPE_CHECKING or _coconut_type(NullS) is _coconut_type else _coconut_checkable(NullS)):  #208 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_fields(_coconut_match_temp_5, NullS, 'NullS', 1)  # type: _coconut_matched_fields  #208 (line in Coconut source)
                    if _coconut_match_temp_6 is not None:  #208 (line in Coconut source)
                        if not _coconut_match_kwargs:  #208 (line in Coconut source)
                            _coconut_match_check_1 = True  #208 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_6 is None:  #208 (line in Coconut source)
                        _coconut_match_check_1 = None  #208 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_5, NullS, 'NullS', 1, ())  #208 (line in Coconut source)
            if _coconut_match_check_1:  #208 (line in Coconut source)

                return _coconut_tail_call_of(_Pure)(null)  #208 (line in Coconut source)

        if not _coconut_match_check_1:  #209 (line in Coconut source)
            if _coconut_match_args_len == 1:  #209 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[0]  #209 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_7, MultiS if TYPE_CHECKING or _coconut_type(MultiS) is _coconut_type else _coconut_checkable(MultiS)):  #209 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_fields(_coconut_match_temp_7, MultiS, 'MultiS', 2)  # type: _coconut_matched_fields  #209 (line in Coconut source)
                    if _coconut_match_temp_8 is not None:  #209 (line in Coconut source)
                        _coconut_match_set_name_statements = _coconut_match_temp_8[1]  #209 (line in Coconut source)
                        if not _coconut_match_kwargs:  #209 (line in Coconut source)
                            _coconut_match_check_1 = True  #209 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_8 is None:  #209 (line in Coconut source)
                        _coconut_match_check_1 = None  #209 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_7, MultiS, 'MultiS', 2, ())  #209 (line in Coconut source)
            if _coconut_match_check_1:  #209 (line in Coconut source)
                statements = _coconut_match_set_name_statements  #209 (line in Coconut source)

                return _coconut_tail_call_of(_each)(runStatement, statements, 0)  #209 (line in Coconut source)

        if not _coconut_match_check_1:  #210 (line in Coconut source)
            if _coconut_match_args_len == 1:  #210 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[0]  #210 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_9, LiteralS if TYPE_CHECKING or _coconut_type(LiteralS) is _coconut_type else _coconut_checkable(LiteralS)):  #210 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_fields(_coconut_match_temp_9, LiteralS, 'LiteralS', 2)  # type: _coconut_matched_fields  #210 (line in Coconut source)
                    if _coconut_match_temp_10 is not None:  #210 (line in Coconut source)
                        _coconut_match_set_name_text = _coconut_match_temp_10[1]  #210 (line in Coconut source)
                        if not _coconut_match_kwargs:  #210 (line in Coconut source)
                            _coconut_match_check_1 = True  #210 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_10 is None:  #210 (line in Coconut source)
                        _coconut_match_check_1 = None  #210 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_9, LiteralS, 'LiteralS', 2, ())  #210 (line in Coconut source)
            if _coconut_match_check_1:  #210 (line in Coconut source)
                text = _coconut_match_set_name_text  #210 (line in Coconut source)

                return _coconut_tail_call_of(_echo)(toGVal(text))  #210 (line in Coconut source)

        if not _coconut_match_check_1:  #211 (line in Coconut source)
            if _coconut_match_args_len == 1:  #211 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[0]  #211 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_11, InterpolationS if TYPE_CHECKING or _coconut_type(InterpolationS) is _coconut_type else _coconut_checkable(InterpolationS)):  #211 (line in Coconut source)
                    _coconut_match_temp_12 = _coconut_match_fields(_coconut_match_temp_11, InterpolationS, 'InterpolationS', 2)  # type: _coconut_matched_fields  #211 (line in Coconut source)
                    if _coconut_match_temp_12 is not None:  #211 (line in Coconut source)
                        _coconut_match_set_name_expr = _coconut_match_temp_12[1]  #211 (line in Coconut source)
                        if not _coconut_match_kwargs:  #211 (line in Coconut source)
                            _coconut_match_check_1 = True  #211 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_12 is None:  #211 (line in Coconut source)
                        _coconut_match_check_1 = None  #211 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_11, InterpolationS, 'InterpolationS', 2, ())  #211 (line in Coconut source)
            if _coconut_match_check_1:  #211 (line in Coconut source)
                expr = _coconut_match_set_name_expr  #211 (line in Coconut source)

                return _coconut_tail_call_of(runExpression(expr).__bind__)(_echo)  #211 (line in Coconut source)

        if not _coconut_match_check_1:  #212 (line in Coconut source)
            if _coconut_match_args_len == 1:  #212 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[0]  #212 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_13, ExpressionS if TYPE_CHECKING or _coconut_type(ExpressionS) is _coconut_type else _coconut_checkable(ExpressionS)):  #212 (line in Coconut source)
                    _coconut_match_temp_14 = _coconut_match_fields(_coconut_match_temp_13, ExpressionS, 'ExpressionS', 2)  # type: _coconut_matched_fields  #212 (line in Coconut source)
                    if _coconut_match_temp_14 is not None:  #212 (line in Coconut source)
                        _coconut_match_set_name_expr = _coconut_match_temp_14[1]  #212 (line in Coconut source)
                        if not _coconut_match_kwargs:  #212 (line in Coconut source)
                            _coconut_match_check_1 = True  #212 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_14 is None:  #212 (line in Coconut source)
                        _coconut_match_check_1 = None  #212 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_13, ExpressionS, 'ExpressionS', 2, ())  #212 (line in Coconut source)
            if _coconut_match_check_1:  #212 (line in Coconut source)
                expr = _coconut_match_set_name_expr  #212 (line in Coconut source)

                return _coconut_tail_call_of(runExpression)(expr)  #212 (line in Coconut source)

        if not _coconut_match_check_1:  #213 (line in Coconut source)
            if _coconut_match_args_len == 1:  #213 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_match_args[0]  #213 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_15, IfS if TYPE_CHECKING or _coconut_type(IfS) is _coconut_type else _coconut_checkable(IfS)):  #213 (line in Coconut source)
                    _coconut_match_temp_16 = _coconut_match_fields(_coconut_match_temp_15, IfS, 'IfS', 4)  # type: _coconut_matched_fields  #213 (line in Coconut source)
                    if _coconut_match_temp_16 is not None:  #213 (line in Coconut source)
                        _coconut_match_set_name_condition = _coconut_match_temp_16[1]  #213 (line in Coconut source)
                        _coconut_match_set_name_yes = _coconut_match_temp_16[2]  #213 (line in Coconut source)
                        _coconut_match_set_name_no = _coconut_match_temp_16[3]  #213 (line in Coconut source)
                        if not _coconut_match_kwargs:  #213 (line in Coconut source)
                            _coconut_match_check_1 = True  #213 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_16 is None:  #213 (line in Coconut source)
                        _coconut_match_check_1 = None  #213 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_15, IfS, 'IfS', 4, ())  #213 (line in Coconut source)
            if _coconut_match_check_1:  #213 (line in Coconut source)
                condition = _coconut_match_set_name_condition  #213 (line in Coconut source)
                yes = _coconut_match_set_name_yes  #213 (line in Coconut source)
                no = _coconut_match_set_name_no  #213 (line in Coconut source)

                return _coconut_tail_call_of(runExpression(condition).__bind__)(  #213 (line in Coconut source)
                    lambda x: runStatement(yes if x.asBoolean else no))  #214 (line in Coconut source)

        if not _coconut_match_check_1:  #216 (line in Coconut source)
            if _coconut_match_args_len == 1:  #216 (line in Coconut source)
                _coconut_match_temp_17 = _coconut_match_args[0]  #216 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_17, SwitchS if TYPE_CHECKING or _coconut_type(SwitchS) is _coconut_type else _coconut_checkable(SwitchS)):  #216 (line in Coconut source)
                    _coconut_match_temp_18 = _coconut_match_fields(_coconut_match_temp_17, SwitchS, 'SwitchS', 4)  # type: _coconut_matched_fields  #216 (line in Coconut source)
                    if _coconut_match_temp_18 is not None:  #216 (line in Coconut source)
                        _coconut_match_set_name_pivot = _coconut_match_temp_18[1]  #216 (line in Coconut source)
                        _coconut_match_set_name_cases = _coconut_match_temp_18[2]  #216 (line in Coconut source)
                        _coconut_match_set_name_default = _coconut_match_temp_18[3]  #216 (line in Coconut source)
                        if not _coconut_match_kwargs:  #216 (line in Coconut source)
                            _coconut_match_check_1 = True  #216 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_18 is None:  #216 (line in Coconut source)
                        _coconut_match_check_1 = None  #216 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_17, SwitchS, 'SwitchS', 4, ())  #216 (line in Coconut source)
            if _coconut_match_check_1:  #216 (line in Coconut source)
                pivot = _coconut_match_set_name_pivot  #216 (line in Coconut source)
                cases = _coconut_match_set_name_cases  #216 (line in Coconut source)
                default = _coconut_match_set_name_default  #216 (line in Coconut source)

                return _coconut_tail_call_of(runExpression(pivot).__bind__)(  #216 (line in Coconut source)
                    lambda x: _switch(x, cases, default, 0))  #217 (line in Coconut source)

        if not _coconut_match_check_1:  #219 (line in Coconut source)
            if _coconut_match_args_len == 1:  #219 (line in Coconut source)
                _coconut_match_temp_19 = _coconut_match_args[0]  #219 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_19, ForS if TYPE_CHECKING or _coconut_type(ForS) is _coconut_type else _coconut_checkable(ForS)):  #219 (line in Coconut source)
                    _coconut_match_temp_20 = _coconut_match_fields(_coconut_match_temp_19, ForS, 'ForS', 5)  # type: _coconut_matched_fields  #219 (line in Coconut source)
                    if _coconut_match_temp_20 is not None:  #219 (line in Coconut source)
                        _coconut_match_set_name_index = _coconut_match_temp_20[1]  #219 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_20[2]  #219 (line in Coconut source)
                        _coconut_match_set_name_iteree = _coconut_match_temp_20[3]  #219 (line in Coconut source)
                        _coconut_match_set_name_body = _coconut_match_temp_20[4]  #219 (line in Coconut source)
                        if not _coconut_match_kwargs:  #219 (line in Coconut source)
                            _coconut_match_check_1 = True  #219 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_20 is None:  #219 (line in Coconut source)
                        _coconut_match_check_1 = None  #219 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_19, ForS, 'ForS', 5, ())  #219 (line in Coconut source)
            if _coconut_match_check_1:  #219 (line in Coconut source)
                index = _coconut_match_set_name_index  #219 (line in Coconut source)
                name = _coconut_match_set_name_name  #219 (line in Coconut source)
                iteree = _coconut_match_set_name_iteree  #219 (line in Coconut source)
                body = _coconut_match_set_name_body  #219 (line in Coconut source)

                return _coconut_tail_call_of(runExpression(iteree).__bind__)(_coconut_partial(  #219 (line in Coconut source)
                    _loop, index, name, body, 0))  #220 (line in Coconut source)

        if not _coconut_match_check_1:  #222 (line in Coconut source)
            if _coconut_match_args_len == 1:  #222 (line in Coconut source)
                _coconut_match_temp_21 = _coconut_match_args[0]  #222 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_21, SetVarS if TYPE_CHECKING or _coconut_type(SetVarS) is _coconut_type else _coconut_checkable(SetVarS)):  #222 (line in Coconut source)
                    _coconut_match_temp_22 = _coconut_match_fields(_coconut_match_temp_21, SetVarS, 'SetVarS', 3)  # type: _coconut_matched_fields  #222 (line in Coconut source)
                    if _coconut_match_temp_22 is not None:  #222 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_22[1]  #222 (line in Coconut source)
                        _coconut_match_set_name_value = _coconut_match_temp_22[2]  #222 (line in Coconut source)
                        if not _coconut_match_kwargs:  #222 (line in Coconut source)
                            _coconut_match_check_1 = True  #222 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_22 is None:  #222 (line in Coconut source)
                        _coconut_match_check_1 = None  #222 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_21, SetVarS, 'SetVarS', 3, ())  #222 (line in Coconut source)
            if _coconut_match_check_1:  #222 (line in Coconut source)
                name = _coconut_match_set_name_name  #222 (line in Coconut source)
                value = _coconut_match_set_name_value  #222 (line in Coconut source)

                return _coconut_tail_call_of(runExpression(value).__bind__)(  #222 (line in Coconut source)
                    lambda x: setVar(name, x).__bind__(_nothing))  #223 (line in Coconut source)

        if not _coconut_match_check_1:  #225 (line in Coconut source)
            if _coconut_match_args_len == 1:  #225 (line in Coconut source)
                _coconut_match_temp_23 = _coconut_match_args[0]  #225 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_23, DefMacroS if TYPE_CHECKING or _coconut_type(DefMacroS) is _coconut_type else _coconut_checkable(DefMacroS)):  #225 (line in Coconut source)
                    _coconut_match_temp_24 = _coconut_match_fields(_coconut_match_temp_23, DefMacroS, 'DefMacroS', 3)  # type: _coconut_matched_fields  #225 (line in Coconut source)
                    if _coconut_match_temp_24 is not None:  #225 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_24[1]  #225 (line in Coconut source)
                        _coconut_match_set_name_macro = _coconut_match_temp_24[2]  #225 (line in Coconut source)
                        if not _coconut_match_kwargs:  #225 (line in Coconut source)
                            _coconut_match_check_1 = True  #225 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_24 is None:  #225 (line in Coconut source)
                        _coconut_match_check_1 = None  #225 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_23, DefMacroS, 'DefMacroS', 3, ())  #225 (line in Coconut source)
            if _coconut_match_check_1:  #225 (line in Coconut source)
                name = _coconut_match_set_name_name  #225 (line in Coconut source)
                macro = _coconut_match_set_name_macro  #225 (line in Coconut source)

                return _coconut_tail_call_of(setVar(name, macroToGVal(macro)).__bind__)(  #225 (line in Coconut source)
                    _nothing)  #226 (line in Coconut source)

        if not _coconut_match_check_1:  #228 (line in Coconut source)
            if _coconut_match_args_len == 1:  #228 (line in Coconut source)
                _coconut_match_temp_25 = _coconut_match_args[0]  #228 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_25, BlockRefS if TYPE_CHECKING or _coconut_type(BlockRefS) is _coconut_type else _coconut_checkable(BlockRefS)):  #228 (line in Coconut source)
                    _coconut_match_temp_26 = _coconut_match_fields(_coconut_match_temp_25, BlockRefS, 'BlockRefS', 2)  # type: _coconut_matched_fields  #228 (line in Coconut source)
                    if _coconut_match_temp_26 is not None:  #228 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_26[1]  #228 (line in Coconut source)
                        if not _coconut_match_kwargs:  #228 (line in Coconut source)
                            _coconut_match_check_1 = True  #228 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_26 is None:  #228 (line in Coconut source)
                        _coconut_match_check_1 = None  #228 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_25, BlockRefS, 'BlockRefS', 2, ())  #228 (line in Coconut source)
            if _coconut_match_check_1:  #228 (line in Coconut source)
                name = _coconut_match_set_name_name  #228 (line in Coconut source)

                return _coconut_tail_call_of(_run_block)(name)  #228 (line in Coconut source)

        if not _coconut_match_check_1:  #229 (line in Coconut source)
            if _coconut_match_args_len == 1:  #229 (line in Coconut source)
                _coconut_match_temp_27 = _coconut_match_args[0]  #229 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_27, ScopedS if TYPE_CHECKING or _coconut_type(ScopedS) is _coconut_type else _coconut_checkable(ScopedS)):  #229 (line in Coconut source)
                    _coconut_match_temp_28 = _coconut_match_fields(_coconut_match_temp_27, ScopedS, 'ScopedS', 2)  # type: _coconut_matched_fields  #229 (line in Coconut source)
                    if _coconut_match_temp_28 is not None:  #229 (line in Coconut source)
                        _coconut_match_set_name_body = _coconut_match_temp_28[1]  #229 (line in Coconut source)
                        if not _coconut_match_kwargs:  #229 (line in Coconut source)
                            _coconut_match_check_1 = True  #229 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_28 is None:  #229 (line in Coconut source)
                        _coconut_match_check_1 = None  #229 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_27, ScopedS, 'ScopedS', 2, ())  #229 (line in Coconut source)
            if _coconut_match_check_1:  #229 (line in Coconut source)
                body = _coconut_match_set_name_body  #229 (line in Coconut source)

                return _coconut_tail_call_of(withLocalScope)(runStatement(body))  #229 (line in Coconut source)

        if not _coconut_match_check_1:  #230 (line in Coconut source)
            if _coconut_match_args_len == 1:  #230 (line in Coconut source)
                _coconut_match_temp_29 = _coconut_match_args[0]  #230 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_29, IndentS if TYPE_CHECKING or _coconut_type(IndentS) is _coconut_type else _coconut_checkable(IndentS)):  #230 (line in Coconut source)
                    _coconut_match_temp_30 = _coconut_match_fields(_coconut_match_temp_29, IndentS, 'IndentS', 3)  # type: _coconut_matched_fields  #230 (line in Coconut source)
                    if _coconut_match_temp_30 is not None:  #230 (line in Coconut source)
                        _coconut_match_set_name_indentation = _coconut_match_temp_30[1]  #230 (line in Coconut source)
                        _coconut_match_set_name_body = _coconut_match_temp_30[2]  #230 (line in Coconut source)
                        if not _coconut_match_kwargs:  #230 (line in Coconut source)
                            _coconut_match_check_1 = True  #230 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_30 is None:  #230 (line in Coconut source)
                        _coconut_match_check_1 = None  #230 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_29, IndentS, 'IndentS', 3, ())  #230 (line in Coconut source)
            if _coconut_match_check_1:  #230 (line in Coconut source)
                indentation = _coconut_match_set_name_indentation  #230 (line in Coconut source)
                body = _coconut_match_set_name_body  #230 (line in Coconut source)

                return _coconut_tail_call_of(runExpression(indentation).__bind__)(  #230 (line in Coconut source)
                    lambda x: _indented(x, runStatement(body)))  #231 (line in Coconut source)

        if not _coconut_match_check_1:  #233 (line in Coconut source)
            if _coconut_match_args_len == 1:  #233 (line in Coconut source)
                _coconut_match_temp_31 = _coconut_match_args[0]  #233 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_31, PreprocessedIncludeS if TYPE_CHECKING or _coconut_type(PreprocessedIncludeS) is _coconut_type else _coconut_checkable(PreprocessedIncludeS)):  #233 (line in Coconut source)
                    _coconut_match_temp_32 = _coconut_match_fields(_coconut_match_temp_31, PreprocessedIncludeS, 'PreprocessedIncludeS', 2)  # type: _coconut_matched_fields  #233 (line in Coconut source)
                    if _coconut_match_temp_32 is not None:  #233 (line in Coconut source)
                        _coconut_match_set_name_template = _coconut_match_temp_32[1]  #233 (line in Coconut source)
                        if not _coconut_match_kwargs:  #233 (line in Coconut source)
                            _coconut_match_check_1 = True  #233 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_32 is None:  #233 (line in Coconut source)
                        _coconut_match_check_1 = None  #233 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_31, PreprocessedIncludeS, 'PreprocessedIncludeS', 2, ())  #233 (line in Coconut source)
            if _coconut_match_check_1:  #233 (line in Coconut source)
                template = _coconut_match_set_name_template  #233 (line in Coconut source)

                return _coconut_tail_call_of(_including)(template)  #233 (line in Coconut source)

        if not _coconut_match_check_1:  #234 (line in Coconut source)
            if _coconut_match_args_len == 1:  #234 (line in Coconut source)
                _coconut_match_temp_33 = _coconut_match_args[0]  #234 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_33, TryCatchS if TYPE_CHECKING or _coconut_type(TryCatchS) is _coconut_type else _coconut_checkable(TryCatchS)):  #234 (line in Coconut source)
                    _coconut_match_temp_34 = _coconut_match_fields(_coconut_match_temp_33, TryCatchS, 'TryCatchS', 4)  # type: _coconut_matched_fields  #234 (line in Coconut source)
                    if _coconut_match_temp_34 is not None:  #234 (line in Coconut source)
                        _coconut_match_set_name_tried = _coconut_match_temp_34[1]  #234 (line in Coconut source)
                        _coconut_match_set_name_catches = _coconut_match_temp_34[2]  #234 (line in Coconut source)
                        _coconut_match_set_name_last = _coconut_match_temp_34[3]  #234 (line in Coconut source)
                        if not _coconut_match_kwargs:  #234 (line in Coconut source)
                            _coconut_match_check_1 = True  #234 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_34 is None:  #234 (line in Coconut source)
                        _coconut_match_check_1 = None  #234 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_33, TryCatchS, 'TryCatchS', 4, ())  #234 (line in Coconut source)
            if _coconut_match_check_1:  #234 (line in Coconut source)
                tried = _coconut_match_set_name_tried  #234 (line in Coconut source)
                catches = _coconut_match_set_name_catches  #234 (line in Coconut source)
                last = _coconut_match_set_name_last  #234 (line in Coconut source)

                return _coconut_tail_call_of(runStatement(tried).__catchError__(_coconut_partial(_caught, catches)).__bind__)(  #235 (line in Coconut source)
                        lambda x: runStatement(last).__bind__(lambda _: _Pure(x)))  #236 (line in Coconut source)



        if not _coconut_match_check_1:  #206 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _statement', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_1 is None and _coconut_match_left_out_1)  #206 (line in Coconut source)




@_coconut_tco  #241 (line in Coconut source)
def _nothing(_: T.Any) -> _Result:  #241 (line in Coconut source)
    return _coconut_tail_call_of(_Pure)(null)  #241 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_nothing)  #241 (line in Coconut source)


@_coconut_tco  #244 (line in Coconut source)
def _each(func: _coconut.typing.Callable[[T.Any], _Result], xs: _coconut.typing.Sequence[T.Any], i: int) -> _Result:  #244 (line in Coconut source)
    """All of them, one after the other, for the result of the last one."""  #245 (line in Coconut source)
    if i == len(xs):  #246 (line in Coconut source)
        return _coconut_tail_call_of(_Pure)(null)  #246 (line in Coconut source)
    return _coconut_tail_call_of(func(xs[i]).__bind__)(  #246 (line in Coconut source)
        lambda x: _Pure(x) if i == len(xs) - 1 else _each(func, xs, i + 1))  #247 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_each)  #244 (line in Coconut source)


@_coconut_tco  #251 (line in Coconut source)
def _switch(  #251 (line in Coconut source)
    pivot: GVal,  #252 (line in Coconut source)
    cases: _coconut.typing.Sequence[(_coconut.typing.Tuple[_Expr, _Stmt])],  #253 (line in Coconut source)
    default: _Stmt,  #254 (line in Coconut source)
    i: int  #255 (line in Coconut source)
    ) -> _Result:  #256 (line in Coconut source)
    if i == len(cases):  #257 (line in Coconut source)
        return _coconut_tail_call_of(runStatement)(default)  #258 (line in Coconut source)
    value, body = cases[i]  #259 (line in Coconut source)
    return _coconut_tail_call_of(runExpression(value).__bind__)(lambda x: (  #260 (line in Coconut source)
        runStatement(body) if looseEquals(pivot, x)  #261 (line in Coconut source)
        else _switch(pivot, cases, default, i + 1)))  #262 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_switch)  #251 (line in Coconut source)


if TYPE_CHECKING:  #266 (line in Coconut source)
    @_coconut_tco  #266 (line in Coconut source)
    def _caught(catches: _coconut.typing.Sequence[CatchBlock[T.Any]], err: AnyRuntimeError[T.Any]) -> _Result:  #266 (line in Coconut source)
        """The first {% catch %} that fits the error."""  #266 (line in Coconut source)

        _coconut_case_fields_17 = _coconut_match_fields(None, CatchBlock, 'CatchBlock', 3)  # type: _coconut_matched_fields  #270 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((catches,)))  #269 (line in Coconut source)
        if _coconut.isinstance(catches, _coconut.abc.Sequence) and not _coconut.isinstance(catches, (_coconut.str, _coconut.bytes)) and _coconut.len(catches) == 0:  #269 (line in Coconut source)
            return _Pure(null)  #269 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((catches,)))  #270 (line in Coconut source)
        _coconut_case_item_1 = catches  #270 (line in Coconut source)
        if _coconut.bool():  #270 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_1, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_1, (_coconut.str, _coconut.bytes))  #270 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_1) >= 1  #270 (line in Coconut source)
            _coconut_case_item_2 = _coconut_case_item_1[0]  # pyright: ignore[reportGeneralTypeIssues]  #270 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_2, CatchBlock)  #271 (line in Coconut source)
            what = _coconut.data_fields_tuple(_coconut.fields_of(CatchBlock)(_coconut_case_item_2))[0]  #271 (line in Coconut source)
            name = _coconut.data_fields_tuple(_coconut.fields_of(CatchBlock)(_coconut_case_item_2))[1]  #271 (line in Coconut source)
            body = _coconut.data_fields_tuple(_coconut.fields_of(CatchBlock)(_coconut_case_item_2))[2]  #271 (line in Coconut source)
            if what in (nothing, Just(runtimeErrorWhat(err))):  #273 (line in Coconut source)
                return withLocalScope(  #274 (line in Coconut source)
                    maybe(_Pure(()), lambda n: setVar(n, toGVal(err)), name)  #275 (line in Coconut source)
                    .__bind__(lambda _: runStatement(body)))  #276 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((catches,)))  #278 (line in Coconut source)
        _coconut_case_item_3 = catches  #278 (line in Coconut source)
        if _coconut.bool():  #278 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_3, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_3, (_coconut.str, _coconut.bytes))  #278 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_3) >= 1  #278 (line in Coconut source)
            rest = _coconut.list(_coconut_case_item_3)[1:]  #278 (line in Coconut source)
            return _caught(rest, err)  #278 (line in Coconut source)


        raise _coconut.NotImplementedError  #266 (line in Coconut source)
else:  #266 (line in Coconut source)
    @_coconut_tco  #266 (line in Coconut source)
    @_coconut_match_params('1 catches, err', {"catches": '_coconut.typing.Sequence[CatchBlock[T.Any]]', "err": 'AnyRuntimeError[T.Any]', "return": '_Result'})  #266 (line in Coconut source)
    def _caught(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #266 (line in Coconut source)
        """The first {% catch %} that fits the error."""  #266 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #266 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #266 (line in Coconut source)

        _coconut_match_iterators_0 = _coconut_match_iterators()  #266 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #266 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #266 (line in Coconut source)
        if not _coconut_match_check_2:  #269 (line in Coconut source)
            if _coconut_match_args_len == 2:  #269 (line in Coconut source)
                _coconut_match_temp_35 = _coconut_match_args[0]  #269 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_35, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_35, _coconut.list) or _coconut.isinstance(_coconut_match_temp_35, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_35, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_35) == 0):  #269 (line in Coconut source)
                    if not _coconut_match_kwargs:  #269 (line in Coconut source)
                        _coconut_match_check_2 = True  #269 (line in Coconut source)
            if _coconut_match_check_2:  #269 (line in Coconut source)
                if _coconut_match_iterators_0 and not TYPE_CHECKING:  #269 (line in Coconut source)
                    _coconut_match_iterators_0.clear()  #269 (line in Coconut source)
                if _coconut_match_check_2 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_35, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_35, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_35, _coconut.str_like_types)):  #269 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case([], _)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #269 (line in Coconut source)

                return _coconut_tail_call_of(_Pure)(null)  #269 (line in Coconut source)

        if not _coconut_match_check_2:  #270 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #270 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("err" in _coconut_match_kwargs)):  #270 (line in Coconut source)
                if (not TYPE_CHECKING and _coconut_type(_coconut_match_args[0]) in _coconut_iterable_types or _coconut.isinstance(_coconut_match_args[0], _coconut.abc.Iterable) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_args[0], "ndim", 1) != 0)):  #270 (line in Coconut source)
                    _coconut_match_temp_36 = _coconut.list(_coconut_match_iterators_0.take(_coconut.iter(_coconut_match_args[0]), _coconut_match_args[0])) if TYPE_CHECKING or _coconut_type(_coconut_match_args[0]) is not _coconut.list else _coconut_match_args[0]  #270 (line in Coconut source)
                    _coconut_match_temp_37 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("err")  #270 (line in Coconut source)
                    if _coconut.len(_coconut_match_temp_36) >= 1:  #270 (line in Coconut source)
                        _coconut_match_temp_38 = _coconut_match_temp_36[0]  #270 (line in Coconut source)
                        _coconut_match_set_name_err = _coconut_match_temp_37  #270 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_38, CatchBlock if TYPE_CHECKING or _coconut_type(CatchBlock) is _coconut_type else _coconut_checkable(CatchBlock)):  #270 (line in Coconut source)
                            _coconut_match_temp_39 = _coconut_match_fields(_coconut_match_temp_38, CatchBlock, 'CatchBlock', 3)  # type: _coconut_matched_fields  #270 (line in Coconut source)
                            if _coconut_match_temp_39 is not None:  #270 (line in Coconut source)
                                _coconut_match_set_name_what = _coconut_match_temp_39[0]  #270 (line in Coconut source)
                                _coconut_match_set_name_name = _coconut_match_temp_39[1]  #270 (line in Coconut source)
                                _coconut_match_set_name_body = _coconut_match_temp_39[2]  #270 (line in Coconut source)
                                if not _coconut_match_kwargs:  #270 (line in Coconut source)
                                    _coconut_match_check_2 = True  #270 (line in Coconut source)
                            elif not TYPE_CHECKING and _coconut_match_temp_39 is None:  #270 (line in Coconut source)
                                _coconut_match_check_2 = None  #270 (line in Coconut source)
                                _coconut_match_left_out_2 = (_coconut_match_temp_38, CatchBlock, 'CatchBlock', 3, ())  #270 (line in Coconut source)
            if _coconut_match_check_2:  #270 (line in Coconut source)
                what = _coconut_match_set_name_what  #270 (line in Coconut source)
                name = _coconut_match_set_name_name  #270 (line in Coconut source)
                body = _coconut_match_set_name_body  #270 (line in Coconut source)
                err = _coconut_match_set_name_err  #270 (line in Coconut source)
                if what in (nothing, Just(runtimeErrorWhat(err))):  #273 (line in Coconut source)
                    if _coconut_match_iterators_0 and not TYPE_CHECKING:  #270 (line in Coconut source)
                        _coconut_match_iterators_0.clear()  #270 (line in Coconut source)
                    if _coconut_match_check_2 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_args[0], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[0], _coconut.list)) and (not _coconut.isinstance(_coconut_match_args[0], _coconut.abc.Sequence) or _coconut.isinstance(_coconut_match_args[0], _coconut.str_like_types))):  #270 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case([CatchBlock(what, name, body), *_], err, if what in (nothing, Just(runtimeErrorWhat(err))))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #270 (line in Coconut source)

                    return _coconut_tail_call_of(withLocalScope)(  #274 (line in Coconut source)
                        maybe(_Pure(()), lambda n: setVar(n, toGVal(err)), name)  #275 (line in Coconut source)
                        .__bind__(lambda _: runStatement(body)))  #276 (line in Coconut source)
                else:  #273 (line in Coconut source)
                    _coconut_match_check_2 = False  #270 (line in Coconut source)

        if not _coconut_match_check_2:  #278 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #278 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("err" in _coconut_match_kwargs)):  #278 (line in Coconut source)
                if (not TYPE_CHECKING and _coconut_type(_coconut_match_args[0]) in _coconut_iterable_types or _coconut.isinstance(_coconut_match_args[0], _coconut.abc.Iterable) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_args[0], "ndim", 1) != 0)):  #278 (line in Coconut source)
                    _coconut_match_temp_40 = _coconut.list(_coconut_match_iterators_0.take(_coconut.iter(_coconut_match_args[0]), _coconut_match_args[0])) if TYPE_CHECKING or _coconut_type(_coconut_match_args[0]) is not _coconut.list else _coconut_match_args[0]  #278 (line in Coconut source)
                    _coconut_match_temp_41 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("err")  #278 (line in Coconut source)
                    if _coconut.len(_coconut_match_temp_40) >= 1:  #278 (line in Coconut source)
                        _coconut_match_set_name_err = _coconut_match_temp_41  #278 (line in Coconut source)
                        _coconut_match_temp_42 = _coconut_match_temp_40[1:]  #278 (line in Coconut source)
                        _coconut_match_set_name_rest = _coconut_match_temp_42  #278 (line in Coconut source)
                        if not _coconut_match_kwargs:  #278 (line in Coconut source)
                            _coconut_match_check_2 = True  #278 (line in Coconut source)
            if _coconut_match_check_2:  #278 (line in Coconut source)
                rest = _coconut_match_set_name_rest  #278 (line in Coconut source)
                err = _coconut_match_set_name_err  #278 (line in Coconut source)
                if _coconut_match_iterators_0 and not TYPE_CHECKING:  #278 (line in Coconut source)
                    _coconut_match_iterators_0.clear()  #278 (line in Coconut source)
                if _coconut_match_check_2 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_args[0], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[0], _coconut.list)) and (not _coconut.isinstance(_coconut_match_args[0], _coconut.abc.Sequence) or _coconut.isinstance(_coconut_match_args[0], _coconut.str_like_types))):  #278 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case([_, *rest], err)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #278 (line in Coconut source)

                return _coconut_tail_call_of(_caught)(rest, err)  #278 (line in Coconut source)



        if not _coconut_match_check_2:  #266 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _caught', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_2 is None and _coconut_match_left_out_2)  #266 (line in Coconut source)




@_coconut_tco  #281 (line in Coconut source)
def _loop(  #281 (line in Coconut source)
    index: Maybe[str],  #282 (line in Coconut source)
    name: str,  #283 (line in Coconut source)
    body: _Stmt,  #284 (line in Coconut source)
    depth: int,  #285 (line in Coconut source)
    iteree: GVal  #286 (line in Coconut source)
    ) -> _Result:  #287 (line in Coconut source)
    """{% for index, name in iteree %}body{% endfor %}, inside of depth others"""  #288 (line in Coconut source)
    return _coconut_tail_call_of(_items_of(iteree).__bind__)(lambda items: withLocalScope(_each(  #289 (line in Coconut source)
        lambda i_item: _iteration(  #290 (line in Coconut source)
            index, name, body, depth, len(items), i_item[0], *i_item[1]),  #291 (line in Coconut source)
        list(enumerate(items)),  #293 (line in Coconut source)
        0)))  #294 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_loop)  #281 (line in Coconut source)


@_coconut_tco  #298 (line in Coconut source)
def _items_of(iteree: GVal) -> Run[T.List[(_coconut.typing.Tuple[GVal, GVal])]]:  #298 (line in Coconut source)
    if (isinstance)(iteree.asDictItems, Just):  #299 (line in Coconut source)
        return _coconut_tail_call_of(_Pure)([(toGVal(key), x) for key, x in iteree.asDictItems.x])  #299 (line in Coconut source)
    if (isinstance)(iteree.asList, Just):  #301 (line in Coconut source)
        return _coconut_tail_call_of(_Pure)([(toGVal(i), x) for i, x in enumerate(iteree.asList.x)])  #301 (line in Coconut source)
    return _coconut_tail_call_of(warn(  #303 (line in Coconut source)
            TypeError_(["list", "dictionary"], Just(show(iteree)))  #304 (line in Coconut source)
        ).__bind__)(lambda _: _Pure([]))  #305 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_items_of)  #298 (line in Coconut source)


@_coconut_tco  #309 (line in Coconut source)
def _iteration(  #309 (line in Coconut source)
    index: Maybe[str],  #310 (line in Coconut source)
    name: str,  #311 (line in Coconut source)
    body: _Stmt,  #312 (line in Coconut source)
    depth: int,  #313 (line in Coconut source)
    count_: int,  #314 (line in Coconut source)
    i: int,  #315 (line in Coconut source)
    key: GVal,  #316 (line in Coconut source)
    x: GVal  #317 (line in Coconut source)
    ) -> _Result:  #318 (line in Coconut source)
    return _coconut_tail_call_of(setVars({  #319 (line in Coconut source)
        name: x,  #320 (line in Coconut source)
        "loop": _loop_variable(_coconut_partial(_loop, index, name, body, depth + 1), depth, count_, i),  #321 (line in Coconut source)
        **maybe({}, lambda n: {n: key}, index)  #322 (line in Coconut source)
        }).__bind__)(lambda _: runStatement(body))  #323 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_iteration)  #309 (line in Coconut source)


@_coconut_tco  #326 (line in Coconut source)
def _loop_variable(again: _coconut.typing.Callable[[GVal], _Result], depth: int, count_: int, i: int) -> GVal:  #326 (line in Coconut source)
    """
    The loop variable, which says where a loop is, and can be called to go on
    with the same loop over something inside of this.
    """  #330 (line in Coconut source)
    return _coconut_tail_call_of(_from_dict([  #331 (line in Coconut source)
        ("index", i + 1),  #332 (line in Coconut source)
        ("index0", i),  #333 (line in Coconut source)
        ("revindex", count_ - i),  #334 (line in Coconut source)
        ("revindex0", count_ - i - 1),  #335 (line in Coconut source)
        ("depth", depth + 1),  #336 (line in Coconut source)
        ("depth0", depth),  #337 (line in Coconut source)
        ("first", i == 0),  #338 (line in Coconut source)
        ("last", i + 1 == count_),  #339 (line in Coconut source)
        ("length", count_),  #340 (line in Coconut source)
        ("cycle", fromFunction(  #341 (line in Coconut source)
            lambda args: _Pure(args[i % len(args)][1] if args else null)))  #342 (line in Coconut source)
        ])._replace)(asFunction=Just(lambda args: (  #344 (line in Coconut source)
        again(args[0][1]) if args  #345 (line in Coconut source)
        else throwHere(  #346 (line in Coconut source)
            ArgumentsError(Just("loop"), "at least one argument is required")))))  #347 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_loop_variable)  #326 (line in Coconut source)


@_coconut_tco  #352 (line in Coconut source)
def macroToGVal(macro: Macro[T.Any]) -> GVal:  #352 (line in Coconut source)
    """
    macroToGVal :: … => Macro p -> GVal (Run p m h)
    -- a function whose result is what the macro writes
    """  #356 (line in Coconut source)
    @_coconut_tco  #357 (line in Coconut source)
    def _coconut_where_call_macro_0(args: Arguments) -> _Result:  #357 (line in Coconut source)
        _coconut_where_matched_0, _coconut_where_positional_0, _coconut_where_named_0 = matchFuncArgs(macro.macroArgs, args)  #367 (line in Coconut source)


        return _coconut_tail_call_of(capturing(  #359 (line in Coconut source)
                setVars({  #360 (line in Coconut source)
                    **_coconut_where_matched_0,  #361 (line in Coconut source)
                    "varargs": toGVal(_coconut_where_positional_0),  #362 (line in Coconut source)
                    "kwargs": toGVal(_coconut_where_named_0)  #363 (line in Coconut source)
                }).__bind__(lambda _: runStatement(macro.macroBody))  #364 (line in Coconut source)
            ).__bind__)(_captured_value)  #365 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_where_call_macro_0, None, lambda: {"Arguments": lambda: Arguments, "_Result": lambda: _Result})  #358 (line in Coconut source)


    return _coconut_tail_call_of(fromFunction)(_coconut_where_call_macro_0)  #357 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(macroToGVal)  #352 (line in Coconut source)


@_coconut_tco  #370 (line in Coconut source)
def _captured_value(x: T.Any) -> _Result:  #370 (line in Coconut source)
    """What was captured, even if that's nothing at all."""  #371 (line in Coconut source)
    return _coconut_tail_call_of(_gets)(  #372 (line in Coconut source)
        lambda st: toGVal((asTypeOf)(x, st.rsContext.contextEncode(null))))  #373 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_captured_value)  #370 (line in Coconut source)


@_coconut_tco  #377 (line in Coconut source)
def runExpression(expr: _Expr) -> _Result:  #377 (line in Coconut source)
    """
    runExpression :: … => Expression p -> Run p m h (GVal (Run p m h))
    """  #380 (line in Coconut source)
    if (isinstance)(expr, _SIMPLE):  #381 (line in Coconut source)
        return _coconut_tail_call_of(_expression)(expr)  #381 (line in Coconut source)
    return _coconut_tail_call_of(withSourcePos)(expr.at, _expression(expr))  #382 (line in Coconut source)


#: what can't have an error
if not TYPE_CHECKING: _coconut_lazy_annotate_def(runExpression)  #377 (line in Coconut source)


_SIMPLE = (  #387 (line in Coconut source)
    StringLiteralE, NumberLiteralE, BoolLiteralE, NullLiteralE, LambdaE)  #388 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #392 (line in Coconut source)

@_coconut_tco  #393 (line in Coconut source)
def _all_of(func: _coconut.typing.Callable[[T.Any], Run[_coconut_typevar_A_0]], xs: _coconut.typing.Sequence[T.Any]) -> Run[T.List[_coconut_typevar_A_0]]:  #392 (line in Coconut source)
    """traverse, for Run"""  #393 (line in Coconut source)
    @_coconut_tco  #394 (line in Coconut source)
    def _coconut_where_go_0(i: int, done: T.Any) -> Run[T.List[_coconut_typevar_A_0]]:  #395 (line in Coconut source)
        if i == len(xs):  #396 (line in Coconut source)
            return _coconut_tail_call_of(_Pure)(list(done))  #396 (line in Coconut source)
        return _coconut_tail_call_of(func(xs[i]).__bind__)(  #396 (line in Coconut source)
            lambda x: _coconut_where_go_0(i + 1, (*done, x)))  #397 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_where_go_0, None, lambda: {"int": lambda: int, "T": lambda: T, "Run": lambda: Run, "_coconut_typevar_A_0": lambda: _coconut_typevar_A_0})  #395 (line in Coconut source)


    return _coconut_tail_call_of(_coconut_where_go_0)(0, ())  #394 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_all_of)  #392 (line in Coconut source)


if TYPE_CHECKING:  #401 (line in Coconut source)
    @_coconut_tco  #401 (line in Coconut source)
    def _expression(expr: _Expr) -> _Result:  #401 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_1() -> None:  #401 (line in Coconut source)
            if _coconut.isinstance(expr, _coconut.unhandled_data_type(StringLiteralE, 2)[0] or StringLiteralE) or _coconut.isinstance(expr, _coconut.unhandled_data_type(NumberLiteralE, 2)[0] or NumberLiteralE) or _coconut.isinstance(expr, _coconut.unhandled_data_type(BoolLiteralE, 2)[0] or BoolLiteralE) or _coconut.isinstance(expr, _coconut.unhandled_data_type(NullLiteralE, 1)[0] or NullLiteralE) or _coconut.isinstance(expr, _coconut.unhandled_data_type(VarE, 2)[0] or VarE) or _coconut.isinstance(expr, _coconut.unhandled_data_type(ListE, 2)[0] or ListE) or _coconut.isinstance(expr, _coconut.unhandled_data_type(ObjectE, 2)[0] or ObjectE) or _coconut.isinstance(expr, _coconut.unhandled_data_type(MemberLookupE, 3)[0] or MemberLookupE) or _coconut.isinstance(expr, _coconut.unhandled_data_type(CallE, 3)[0] or CallE) or _coconut.isinstance(expr, _coconut.unhandled_data_type(LambdaE, 3)[0] or LambdaE) or _coconut.isinstance(expr, _coconut.unhandled_data_type(TernaryE, 4)[0] or TernaryE) or _coconut.isinstance(expr, _coconut.unhandled_data_type(DoE, 2)[0] or DoE):  #401 (line in Coconut source)
                pass  #401 (line in Coconut source)
            else:  #401 (line in Coconut source)
                _coconut.match_must_be_total(expr)  #401 (line in Coconut source)
        _coconut_case_fields_18 = _coconut_match_fields(None, StringLiteralE, 'StringLiteralE', 2)  # type: _coconut_matched_fields  #403 (line in Coconut source)
        _coconut_case_fields_19 = _coconut_match_fields(None, NumberLiteralE, 'NumberLiteralE', 2)  # type: _coconut_matched_fields  #404 (line in Coconut source)
        _coconut_case_fields_20 = _coconut_match_fields(None, BoolLiteralE, 'BoolLiteralE', 2)  # type: _coconut_matched_fields  #405 (line in Coconut source)
        _coconut_case_fields_21 = _coconut_match_fields(None, NullLiteralE, 'NullLiteralE', 1)  # type: _coconut_matched_fields  #406 (line in Coconut source)
        _coconut_case_fields_22 = _coconut_match_fields(None, VarE, 'VarE', 2)  # type: _coconut_matched_fields  #407 (line in Coconut source)
        _coconut_case_fields_23 = _coconut_match_fields(None, ListE, 'ListE', 2)  # type: _coconut_matched_fields  #408 (line in Coconut source)
        _coconut_case_fields_24 = _coconut_match_fields(None, ObjectE, 'ObjectE', 2)  # type: _coconut_matched_fields  #409 (line in Coconut source)
        _coconut_case_fields_25 = _coconut_match_fields(None, MemberLookupE, 'MemberLookupE', 3)  # type: _coconut_matched_fields  #412 (line in Coconut source)
        _coconut_case_fields_26 = _coconut_match_fields(None, CallE, 'CallE', 3)  # type: _coconut_matched_fields  #419 (line in Coconut source)
        _coconut_case_fields_27 = _coconut_match_fields(None, LambdaE, 'LambdaE', 3)  # type: _coconut_matched_fields  #425 (line in Coconut source)
        _coconut_case_fields_28 = _coconut_match_fields(None, TernaryE, 'TernaryE', 4)  # type: _coconut_matched_fields  #431 (line in Coconut source)
        _coconut_case_fields_29 = _coconut_match_fields(None, DoE, 'DoE', 2)  # type: _coconut_matched_fields  #434 (line in Coconut source)
        if _coconut.isinstance(expr, StringLiteralE):  #403 (line in Coconut source)
            text = _coconut.data_fields_tuple(_coconut.fields_of(StringLiteralE)(expr))[1]  #403 (line in Coconut source)
            return _Pure(toGVal(text))  #403 (line in Coconut source)
        if _coconut.isinstance(expr, NumberLiteralE):  #404 (line in Coconut source)
            number = _coconut.data_fields_tuple(_coconut.fields_of(NumberLiteralE)(expr))[1]  #404 (line in Coconut source)
            return _Pure(toGVal(number))  #404 (line in Coconut source)
        if _coconut.isinstance(expr, BoolLiteralE):  #405 (line in Coconut source)
            truth = _coconut.data_fields_tuple(_coconut.fields_of(BoolLiteralE)(expr))[1]  #405 (line in Coconut source)
            return _Pure(toGVal(truth))  #405 (line in Coconut source)
        if _coconut.isinstance(expr, NullLiteralE):  #406 (line in Coconut source)
            return _Pure(null)  #406 (line in Coconut source)
        if _coconut.isinstance(expr, VarE):  #407 (line in Coconut source)
            name = _coconut.data_fields_tuple(_coconut.fields_of(VarE)(expr))[1]  #407 (line in Coconut source)
            return getVar(name)  #407 (line in Coconut source)
        if _coconut.isinstance(expr, ListE):  #408 (line in Coconut source)
            _coconut_case_items_0 = _coconut.data_fields_tuple(_coconut.fields_of(ListE)(expr))[1]  #408 (line in Coconut source)
            return _all_of(runExpression, _coconut_case_items_0).__fmap__(_from_list)  #408 (line in Coconut source)
        if _coconut.isinstance(expr, ObjectE):  #409 (line in Coconut source)
            pairs = _coconut.data_fields_tuple(_coconut.fields_of(ObjectE)(expr))[1]  #409 (line in Coconut source)
            return _all_of(_pair, pairs).__fmap__(  #409 (line in Coconut source)
                lambda items: _from_dict([*dict(items).items(),]))  #410 (line in Coconut source)
        if _coconut.isinstance(expr, MemberLookupE):  #412 (line in Coconut source)
            base = _coconut.data_fields_tuple(_coconut.fields_of(MemberLookupE)(expr))[1]  #412 (line in Coconut source)
            member = _coconut.data_fields_tuple(_coconut.fields_of(MemberLookupE)(expr))[2]  #412 (line in Coconut source)
            return runExpression(base).__bind__(  #412 (line in Coconut source)
                lambda x: runExpression(member).__bind__(  #413 (line in Coconut source)
                    lambda key: warnFromMaybe(  #414 (line in Coconut source)
                        IndexError_(show(key.asText)), null, lookupLoose(key, x))))  #415 (line in Coconut source)
        if _coconut.isinstance(expr, CallE):  #419 (line in Coconut source)
            func = _coconut.data_fields_tuple(_coconut.fields_of(CallE)(expr))[1]  #419 (line in Coconut source)
            _coconut_case_args_0 = _coconut.data_fields_tuple(_coconut.fields_of(CallE)(expr))[2]  #419 (line in Coconut source)
            return _all_of(_argument, _coconut_case_args_0).__bind__(  #419 (line in Coconut source)
                lambda xs: runExpression(func).__bind__(lambda f: (  #420 (line in Coconut source)
                    f.asFunction.x(xs) if (isinstance)(f.asFunction, Just)  #421 (line in Coconut source)
                    else warn(NotAFunctionError()).__bind__(_nothing))))  #422 (line in Coconut source)
        if _coconut.isinstance(expr, LambdaE):  #425 (line in Coconut source)
            params = _coconut.data_fields_tuple(_coconut.fields_of(LambdaE)(expr))[1]  #425 (line in Coconut source)
            body = _coconut.data_fields_tuple(_coconut.fields_of(LambdaE)(expr))[2]  #425 (line in Coconut source)
            return _Pure(fromFunction(  #425 (line in Coconut source)
                lambda args: withLocalScope(  #426 (line in Coconut source)
                    setVars({param: x for param, (_, x) in zip(params, args)})  #427 (line in Coconut source)
                    .__bind__(lambda _: runExpression(body)))))  #428 (line in Coconut source)
        if _coconut.isinstance(expr, TernaryE):  #431 (line in Coconut source)
            condition = _coconut.data_fields_tuple(_coconut.fields_of(TernaryE)(expr))[1]  #431 (line in Coconut source)
            yes = _coconut.data_fields_tuple(_coconut.fields_of(TernaryE)(expr))[2]  #431 (line in Coconut source)
            no = _coconut.data_fields_tuple(_coconut.fields_of(TernaryE)(expr))[3]  #431 (line in Coconut source)
            return runExpression(condition).__bind__(  #431 (line in Coconut source)
                lambda x: runExpression(yes if x.asBoolean else no))  #432 (line in Coconut source)
        if _coconut.isinstance(expr, DoE):  #434 (line in Coconut source)
            statement = _coconut.data_fields_tuple(_coconut.fields_of(DoE)(expr))[1]  #434 (line in Coconut source)
            return runStatement(statement)  #434 (line in Coconut source)


        raise _coconut.NotImplementedError  #401 (line in Coconut source)
else:  #401 (line in Coconut source)
    @_coconut_tco  #401 (line in Coconut source)
    @_coconut_match_params('1 expr', {"expr": '_Expr', "return": '_Result'})  #401 (line in Coconut source)
    def _expression(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #401 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #401 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #401 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #401 (line in Coconut source)
        if not _coconut_match_check_3:  #403 (line in Coconut source)
            if _coconut_match_args_len == 1:  #403 (line in Coconut source)
                _coconut_match_temp_43 = _coconut_match_args[0]  #403 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_43, StringLiteralE if TYPE_CHECKING or _coconut_type(StringLiteralE) is _coconut_type else _coconut_checkable(StringLiteralE)):  #403 (line in Coconut source)
                    _coconut_match_temp_44 = _coconut_match_fields(_coconut_match_temp_43, StringLiteralE, 'StringLiteralE', 2)  # type: _coconut_matched_fields  #403 (line in Coconut source)
                    if _coconut_match_temp_44 is not None:  #403 (line in Coconut source)
                        _coconut_match_set_name_text = _coconut_match_temp_44[1]  #403 (line in Coconut source)
                        if not _coconut_match_kwargs:  #403 (line in Coconut source)
                            _coconut_match_check_3 = True  #403 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_44 is None:  #403 (line in Coconut source)
                        _coconut_match_check_3 = None  #403 (line in Coconut source)
                        _coconut_match_left_out_3 = (_coconut_match_temp_43, StringLiteralE, 'StringLiteralE', 2, ())  #403 (line in Coconut source)
            if _coconut_match_check_3:  #403 (line in Coconut source)
                text = _coconut_match_set_name_text  #403 (line in Coconut source)

                return _coconut_tail_call_of(_Pure)(toGVal(text))  #403 (line in Coconut source)

        if not _coconut_match_check_3:  #404 (line in Coconut source)
            if _coconut_match_args_len == 1:  #404 (line in Coconut source)
                _coconut_match_temp_45 = _coconut_match_args[0]  #404 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_45, NumberLiteralE if TYPE_CHECKING or _coconut_type(NumberLiteralE) is _coconut_type else _coconut_checkable(NumberLiteralE)):  #404 (line in Coconut source)
                    _coconut_match_temp_46 = _coconut_match_fields(_coconut_match_temp_45, NumberLiteralE, 'NumberLiteralE', 2)  # type: _coconut_matched_fields  #404 (line in Coconut source)
                    if _coconut_match_temp_46 is not None:  #404 (line in Coconut source)
                        _coconut_match_set_name_number = _coconut_match_temp_46[1]  #404 (line in Coconut source)
                        if not _coconut_match_kwargs:  #404 (line in Coconut source)
                            _coconut_match_check_3 = True  #404 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_46 is None:  #404 (line in Coconut source)
                        _coconut_match_check_3 = None  #404 (line in Coconut source)
                        _coconut_match_left_out_3 = (_coconut_match_temp_45, NumberLiteralE, 'NumberLiteralE', 2, ())  #404 (line in Coconut source)
            if _coconut_match_check_3:  #404 (line in Coconut source)
                number = _coconut_match_set_name_number  #404 (line in Coconut source)

                return _coconut_tail_call_of(_Pure)(toGVal(number))  #404 (line in Coconut source)

        if not _coconut_match_check_3:  #405 (line in Coconut source)
            if _coconut_match_args_len == 1:  #405 (line in Coconut source)
                _coconut_match_temp_47 = _coconut_match_args[0]  #405 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_47, BoolLiteralE if TYPE_CHECKING or _coconut_type(BoolLiteralE) is _coconut_type else _coconut_checkable(BoolLiteralE)):  #405 (line in Coconut source)
                    _coconut_match_temp_48 = _coconut_match_fields(_coconut_match_temp_47, BoolLiteralE, 'BoolLiteralE', 2)  # type: _coconut_matched_fields  #405 (line in Coconut source)
                    if _coconut_match_temp_48 is not None:  #405 (line in Coconut source)
                        _coconut_match_set_name_truth = _coconut_match_temp_48[1]  #405 (line in Coconut source)
                        if not _coconut_match_kwargs:  #405 (line in Coconut source)
                            _coconut_match_check_3 = True  #405 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_48 is None:  #405 (line in Coconut source)
                        _coconut_match_check_3 = None  #405 (line in Coconut source)
                        _coconut_match_left_out_3 = (_coconut_match_temp_47, BoolLiteralE, 'BoolLiteralE', 2, ())  #405 (line in Coconut source)
            if _coconut_match_check_3:  #405 (line in Coconut source)
                truth = _coconut_match_set_name_truth  #405 (line in Coconut source)

                return _coconut_tail_call_of(_Pure)(toGVal(truth))  #405 (line in Coconut source)

        if not _coconut_match_check_3:  #406 (line in Coconut source)
            if _coconut_match_args_len == 1:  #406 (line in Coconut source)
                _coconut_match_temp_49 = _coconut_match_args[0]  #406 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_49, NullLiteralE if TYPE_CHECKING or _coconut_type(NullLiteralE) is _coconut_type else _coconut_checkable(NullLiteralE)):  #406 (line in Coconut source)
                    _coconut_match_temp_50 = _coconut_match_fields(_coconut_match_temp_49, NullLiteralE, 'NullLiteralE', 1)  # type: _coconut_matched_fields  #406 (line in Coconut source)
                    if _coconut_match_temp_50 is not None:  #406 (line in Coconut source)
                        if not _coconut_match_kwargs:  #406 (line in Coconut source)
                            _coconut_match_check_3 = True  #406 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_50 is None:  #406 (line in Coconut source)
                        _coconut_match_check_3 = None  #406 (line in Coconut source)
                        _coconut_match_left_out_3 = (_coconut_match_temp_49, NullLiteralE, 'NullLiteralE', 1, ())  #406 (line in Coconut source)
            if _coconut_match_check_3:  #406 (line in Coconut source)

                return _coconut_tail_call_of(_Pure)(null)  #406 (line in Coconut source)

        if not _coconut_match_check_3:  #407 (line in Coconut source)
            if _coconut_match_args_len == 1:  #407 (line in Coconut source)
                _coconut_match_temp_51 = _coconut_match_args[0]  #407 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_51, VarE if TYPE_CHECKING or _coconut_type(VarE) is _coconut_type else _coconut_checkable(VarE)):  #407 (line in Coconut source)
                    _coconut_match_temp_52 = _coconut_match_fields(_coconut_match_temp_51, VarE, 'VarE', 2)  # type: _coconut_matched_fields  #407 (line in Coconut source)
                    if _coconut_match_temp_52 is not None:  #407 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_52[1]  #407 (line in Coconut source)
                        if not _coconut_match_kwargs:  #407 (line in Coconut source)
                            _coconut_match_check_3 = True  #407 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_52 is None:  #407 (line in Coconut source)
                        _coconut_match_check_3 = None  #407 (line in Coconut source)
                        _coconut_match_left_out_3 = (_coconut_match_temp_51, VarE, 'VarE', 2, ())  #407 (line in Coconut source)
            if _coconut_match_check_3:  #407 (line in Coconut source)
                name = _coconut_match_set_name_name  #407 (line in Coconut source)

                return _coconut_tail_call_of(getVar)(name)  #407 (line in Coconut source)

        if not _coconut_match_check_3:  #408 (line in Coconut source)
            if _coconut_match_args_len == 1:  #408 (line in Coconut source)
                _coconut_match_temp_53 = _coconut_match_args[0]  #408 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_53, ListE if TYPE_CHECKING or _coconut_type(ListE) is _coconut_type else _coconut_checkable(ListE)):  #408 (line in Coconut source)
                    _coconut_match_temp_54 = _coconut_match_fields(_coconut_match_temp_53, ListE, 'ListE', 2)  # type: _coconut_matched_fields  #408 (line in Coconut source)
                    if _coconut_match_temp_54 is not None:  #408 (line in Coconut source)
                        _coconut_match_set_name_items = _coconut_match_temp_54[1]  #408 (line in Coconut source)
                        if not _coconut_match_kwargs:  #408 (line in Coconut source)
                            _coconut_match_check_3 = True  #408 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_54 is None:  #408 (line in Coconut source)
                        _coconut_match_check_3 = None  #408 (line in Coconut source)
                        _coconut_match_left_out_3 = (_coconut_match_temp_53, ListE, 'ListE', 2, ())  #408 (line in Coconut source)
            if _coconut_match_check_3:  #408 (line in Coconut source)
                items = _coconut_match_set_name_items  #408 (line in Coconut source)

                return _coconut_tail_call_of(_all_of(runExpression, items).__fmap__)(_from_list)  #408 (line in Coconut source)

        if not _coconut_match_check_3:  #409 (line in Coconut source)
            if _coconut_match_args_len == 1:  #409 (line in Coconut source)
                _coconut_match_temp_55 = _coconut_match_args[0]  #409 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_55, ObjectE if TYPE_CHECKING or _coconut_type(ObjectE) is _coconut_type else _coconut_checkable(ObjectE)):  #409 (line in Coconut source)
                    _coconut_match_temp_56 = _coconut_match_fields(_coconut_match_temp_55, ObjectE, 'ObjectE', 2)  # type: _coconut_matched_fields  #409 (line in Coconut source)
                    if _coconut_match_temp_56 is not None:  #409 (line in Coconut source)
                        _coconut_match_set_name_pairs = _coconut_match_temp_56[1]  #409 (line in Coconut source)
                        if not _coconut_match_kwargs:  #409 (line in Coconut source)
                            _coconut_match_check_3 = True  #409 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_56 is None:  #409 (line in Coconut source)
                        _coconut_match_check_3 = None  #409 (line in Coconut source)
                        _coconut_match_left_out_3 = (_coconut_match_temp_55, ObjectE, 'ObjectE', 2, ())  #409 (line in Coconut source)
            if _coconut_match_check_3:  #409 (line in Coconut source)
                pairs = _coconut_match_set_name_pairs  #409 (line in Coconut source)

                return _coconut_tail_call_of(_all_of(_pair, pairs).__fmap__)(  #409 (line in Coconut source)
                    lambda items: _from_dict([*dict(items).items(),]))  #410 (line in Coconut source)

        if not _coconut_match_check_3:  #412 (line in Coconut source)
            if _coconut_match_args_len == 1:  #412 (line in Coconut source)
                _coconut_match_temp_57 = _coconut_match_args[0]  #412 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_57, MemberLookupE if TYPE_CHECKING or _coconut_type(MemberLookupE) is _coconut_type else _coconut_checkable(MemberLookupE)):  #412 (line in Coconut source)
                    _coconut_match_temp_58 = _coconut_match_fields(_coconut_match_temp_57, MemberLookupE, 'MemberLookupE', 3)  # type: _coconut_matched_fields  #412 (line in Coconut source)
                    if _coconut_match_temp_58 is not None:  #412 (line in Coconut source)
                        _coconut_match_set_name_base = _coconut_match_temp_58[1]  #412 (line in Coconut source)
                        _coconut_match_set_name_member = _coconut_match_temp_58[2]  #412 (line in Coconut source)
                        if not _coconut_match_kwargs:  #412 (line in Coconut source)
                            _coconut_match_check_3 = True  #412 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_58 is None:  #412 (line in Coconut source)
                        _coconut_match_check_3 = None  #412 (line in Coconut source)
                        _coconut_match_left_out_3 = (_coconut_match_temp_57, MemberLookupE, 'MemberLookupE', 3, ())  #412 (line in Coconut source)
            if _coconut_match_check_3:  #412 (line in Coconut source)
                base = _coconut_match_set_name_base  #412 (line in Coconut source)
                member = _coconut_match_set_name_member  #412 (line in Coconut source)

                return _coconut_tail_call_of(runExpression(base).__bind__)(  #412 (line in Coconut source)
                    lambda x: runExpression(member).__bind__(  #413 (line in Coconut source)
                        lambda key: warnFromMaybe(  #414 (line in Coconut source)
                            IndexError_(show(key.asText)), null, lookupLoose(key, x))))  #415 (line in Coconut source)

        if not _coconut_match_check_3:  #419 (line in Coconut source)
            if _coconut_match_args_len == 1:  #419 (line in Coconut source)
                _coconut_match_temp_59 = _coconut_match_args[0]  #419 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_59, CallE if TYPE_CHECKING or _coconut_type(CallE) is _coconut_type else _coconut_checkable(CallE)):  #419 (line in Coconut source)
                    _coconut_match_temp_60 = _coconut_match_fields(_coconut_match_temp_59, CallE, 'CallE', 3)  # type: _coconut_matched_fields  #419 (line in Coconut source)
                    if _coconut_match_temp_60 is not None:  #419 (line in Coconut source)
                        _coconut_match_set_name_func = _coconut_match_temp_60[1]  #419 (line in Coconut source)
                        _coconut_match_set_name_args = _coconut_match_temp_60[2]  #419 (line in Coconut source)
                        if not _coconut_match_kwargs:  #419 (line in Coconut source)
                            _coconut_match_check_3 = True  #419 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_60 is None:  #419 (line in Coconut source)
                        _coconut_match_check_3 = None  #419 (line in Coconut source)
                        _coconut_match_left_out_3 = (_coconut_match_temp_59, CallE, 'CallE', 3, ())  #419 (line in Coconut source)
            if _coconut_match_check_3:  #419 (line in Coconut source)
                func = _coconut_match_set_name_func  #419 (line in Coconut source)
                args = _coconut_match_set_name_args  #419 (line in Coconut source)

                return _coconut_tail_call_of(_all_of(_argument, args).__bind__)(  #419 (line in Coconut source)
                    lambda xs: runExpression(func).__bind__(lambda f: (  #420 (line in Coconut source)
                        f.asFunction.x(xs) if (isinstance)(f.asFunction, Just)  #421 (line in Coconut source)
                        else warn(NotAFunctionError()).__bind__(_nothing))))  #422 (line in Coconut source)

        if not _coconut_match_check_3:  #425 (line in Coconut source)
            if _coconut_match_args_len == 1:  #425 (line in Coconut source)
                _coconut_match_temp_61 = _coconut_match_args[0]  #425 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_61, LambdaE if TYPE_CHECKING or _coconut_type(LambdaE) is _coconut_type else _coconut_checkable(LambdaE)):  #425 (line in Coconut source)
                    _coconut_match_temp_62 = _coconut_match_fields(_coconut_match_temp_61, LambdaE, 'LambdaE', 3)  # type: _coconut_matched_fields  #425 (line in Coconut source)
                    if _coconut_match_temp_62 is not None:  #425 (line in Coconut source)
                        _coconut_match_set_name_params = _coconut_match_temp_62[1]  #425 (line in Coconut source)
                        _coconut_match_set_name_body = _coconut_match_temp_62[2]  #425 (line in Coconut source)
                        if not _coconut_match_kwargs:  #425 (line in Coconut source)
                            _coconut_match_check_3 = True  #425 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_62 is None:  #425 (line in Coconut source)
                        _coconut_match_check_3 = None  #425 (line in Coconut source)
                        _coconut_match_left_out_3 = (_coconut_match_temp_61, LambdaE, 'LambdaE', 3, ())  #425 (line in Coconut source)
            if _coconut_match_check_3:  #425 (line in Coconut source)
                params = _coconut_match_set_name_params  #425 (line in Coconut source)
                body = _coconut_match_set_name_body  #425 (line in Coconut source)

                return _coconut_tail_call_of(_Pure)(fromFunction(  #425 (line in Coconut source)
                    lambda args: withLocalScope(  #426 (line in Coconut source)
                        setVars({param: x for param, (_, x) in zip(params, args)})  #427 (line in Coconut source)
                        .__bind__(lambda _: runExpression(body)))))  #428 (line in Coconut source)

        if not _coconut_match_check_3:  #431 (line in Coconut source)
            if _coconut_match_args_len == 1:  #431 (line in Coconut source)
                _coconut_match_temp_63 = _coconut_match_args[0]  #431 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_63, TernaryE if TYPE_CHECKING or _coconut_type(TernaryE) is _coconut_type else _coconut_checkable(TernaryE)):  #431 (line in Coconut source)
                    _coconut_match_temp_64 = _coconut_match_fields(_coconut_match_temp_63, TernaryE, 'TernaryE', 4)  # type: _coconut_matched_fields  #431 (line in Coconut source)
                    if _coconut_match_temp_64 is not None:  #431 (line in Coconut source)
                        _coconut_match_set_name_condition = _coconut_match_temp_64[1]  #431 (line in Coconut source)
                        _coconut_match_set_name_yes = _coconut_match_temp_64[2]  #431 (line in Coconut source)
                        _coconut_match_set_name_no = _coconut_match_temp_64[3]  #431 (line in Coconut source)
                        if not _coconut_match_kwargs:  #431 (line in Coconut source)
                            _coconut_match_check_3 = True  #431 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_64 is None:  #431 (line in Coconut source)
                        _coconut_match_check_3 = None  #431 (line in Coconut source)
                        _coconut_match_left_out_3 = (_coconut_match_temp_63, TernaryE, 'TernaryE', 4, ())  #431 (line in Coconut source)
            if _coconut_match_check_3:  #431 (line in Coconut source)
                condition = _coconut_match_set_name_condition  #431 (line in Coconut source)
                yes = _coconut_match_set_name_yes  #431 (line in Coconut source)
                no = _coconut_match_set_name_no  #431 (line in Coconut source)

                return _coconut_tail_call_of(runExpression(condition).__bind__)(  #431 (line in Coconut source)
                    lambda x: runExpression(yes if x.asBoolean else no))  #432 (line in Coconut source)

        if not _coconut_match_check_3:  #434 (line in Coconut source)
            if _coconut_match_args_len == 1:  #434 (line in Coconut source)
                _coconut_match_temp_65 = _coconut_match_args[0]  #434 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_65, DoE if TYPE_CHECKING or _coconut_type(DoE) is _coconut_type else _coconut_checkable(DoE)):  #434 (line in Coconut source)
                    _coconut_match_temp_66 = _coconut_match_fields(_coconut_match_temp_65, DoE, 'DoE', 2)  # type: _coconut_matched_fields  #434 (line in Coconut source)
                    if _coconut_match_temp_66 is not None:  #434 (line in Coconut source)
                        _coconut_match_set_name_statement = _coconut_match_temp_66[1]  #434 (line in Coconut source)
                        if not _coconut_match_kwargs:  #434 (line in Coconut source)
                            _coconut_match_check_3 = True  #434 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_66 is None:  #434 (line in Coconut source)
                        _coconut_match_check_3 = None  #434 (line in Coconut source)
                        _coconut_match_left_out_3 = (_coconut_match_temp_65, DoE, 'DoE', 2, ())  #434 (line in Coconut source)
            if _coconut_match_check_3:  #434 (line in Coconut source)
                statement = _coconut_match_set_name_statement  #434 (line in Coconut source)

                return _coconut_tail_call_of(runStatement)(statement)  #434 (line in Coconut source)



        if not _coconut_match_check_3:  #401 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _expression', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_3 is None and _coconut_match_left_out_3)  #401 (line in Coconut source)




@_coconut_tco  #437 (line in Coconut source)
def _pair(pair: (_coconut.typing.Tuple[_Expr, _Expr])) -> Run[(_coconut.typing.Tuple[str, GVal])]:  #437 (line in Coconut source)
    return _coconut_tail_call_of(runExpression(pair[0]).__bind__)(  #438 (line in Coconut source)
        lambda key: runExpression(pair[1]).__fmap__(_coconut_partial((_coconut_comma_op), key.asText)))  #439 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_pair)  #437 (line in Coconut source)


@_coconut_tco  #443 (line in Coconut source)
def _argument(arg: (_coconut.typing.Tuple[Maybe[str], _Expr])) -> Run[(_coconut.typing.Tuple[Maybe[str], GVal])]:  #443 (line in Coconut source)
    return _coconut_tail_call_of(runExpression(arg[1]).__fmap__)(_coconut_partial((_coconut_comma_op), arg[0]))  #444 (line in Coconut source)


# Output:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_argument)  #443 (line in Coconut source)


@_coconut_tco  #450 (line in Coconut source)
def _echo(x: GVal) -> _Result:  #450 (line in Coconut source)
    """Write a value, with the indentation at the start of each line."""  #451 (line in Coconut source)
    return _coconut_tail_call_of(_Choosing)(lambda st: _write(st, st.rsContext, st.rsContext.contextEncode(x)))  #452 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_echo)  #450 (line in Coconut source)


@_coconut_tco  #455 (line in Coconut source)
def _write(state: RunState, context: GingerContext[T.Any], text: T.Any) -> _Result:  #455 (line in Coconut source)
    if not (isinstance)(context.contextNewlines, Just):  #456 (line in Coconut source)
        return _coconut_tail_call_of(context.contextWrite(text).__bind__)(_nothing)  #457 (line in Coconut source)
    newlines = context.contextNewlines.x  #458 (line in Coconut source)
    lines = newlines.splitLines(text)  #459 (line in Coconut source)
    if not lines:  #460 (line in Coconut source)
        return _coconut_tail_call_of(_Pure)(null)  #461 (line in Coconut source)
    indentation = fromMaybe([], state.rsIndentation)  #462 (line in Coconut source)
    before = newlines.joinLines([*indentation[::-1],])  #463 (line in Coconut source)
    indented = text if not indentation else newlines.joinLines([  #464 (line in Coconut source)
        piece  #465 (line in Coconut source)
        for i, line in enumerate(lines)  #466 (line in Coconut source)
        for piece in ((before, line) if i or state.rsAtLineStart else (line,))])  #467 (line in Coconut source)
    at_end = newlines.endsWithNewline(lines[-1])  #469 (line in Coconut source)
    written = context.contextWrite(indented)  #470 (line in Coconut source)
    return _coconut_tail_call_of(written.__bind__)(  #471 (line in Coconut source)
        _nothing if at_end == state.rsAtLineStart  #472 (line in Coconut source)
        else lambda _: _Stating(lambda st: (null, st._replace(rsAtLineStart=at_end))))  #473 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_write)  #455 (line in Coconut source)


@_coconut_tco  #477 (line in Coconut source)
def _indented(x: GVal, action: _Result) -> _Result:  #477 (line in Coconut source)
    """
    An action whose lines are indented by x, and by what's outside of it. The
    outermost indentation is none at all.
    """  #481 (line in Coconut source)
    return _coconut_tail_call_of(_Within)(  #482 (line in Coconut source)
        lambda st: st._replace(rsIndentation=Just(maybe(  #483 (line in Coconut source)
            [], lambda xs: [st.rsContext.contextEncode(x), *xs], st.rsIndentation))),  #484 (line in Coconut source)
        action,  #486 (line in Coconut source)
        lambda outside, inside: inside._replace(rsIndentation=outside.rsIndentation))  #487 (line in Coconut source)


# Running templates in templates:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_indented)  #477 (line in Coconut source)


@_coconut_tco  #494 (line in Coconut source)
def _eval(source: GVal, context: GVal) -> _Result:  #494 (line in Coconut source)
    """eval(source, context): what a template writes, with only its own variables"""  #495 (line in Coconut source)
    return _coconut_tail_call_of(_gets(((lambda _coconut_obj: _coconut_obj.rsCurrentSourcePos) if TYPE_CHECKING else _coconut.operator.attrgetter("rsCurrentSourcePos"))).__bind__)(lambda place: parseGinger(  #496 (line in Coconut source)
        lambda _: _Pure(nothing), nothing, source.asText  #497 (line in Coconut source)
        ).__bind__(lambda either_template: _evaluated(  #498 (line in Coconut source)
        context, either_template.__fmap__(lambda t: fmap(const(place), t)))))  #499 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_eval)  #494 (line in Coconut source)


if TYPE_CHECKING:  #503 (line in Coconut source)
    @_coconut_tco  #503 (line in Coconut source)
    def _evaluated(context: GVal, parsed: Either[T.Any, Template[T.Any]]) -> _Result:  #503 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_2() -> None:  #503 (line in Coconut source)
            if _coconut.isinstance(parsed, _coconut.unhandled_data_type(Left, 1)[0] or Left) or _coconut.isinstance(parsed, _coconut.unhandled_data_type(Right, 1)[0] or Right):  #503 (line in Coconut source)
                pass  #503 (line in Coconut source)
            else:  #503 (line in Coconut source)
                _coconut.match_must_be_total(parsed)  #503 (line in Coconut source)
        _coconut_case_fields_30 = _coconut_match_fields(None, Left, 'Left', 1)  # type: _coconut_matched_fields  #505 (line in Coconut source)
        _coconut_case_fields_31 = _coconut_match_fields(None, Right, 'Right', 1)  # type: _coconut_matched_fields  #506 (line in Coconut source)
        if _coconut.isinstance(parsed, Left):  #505 (line in Coconut source)
            err = _coconut.data_fields_tuple(_coconut.fields_of(Left)(parsed))[0]  #505 (line in Coconut source)
            return throwHere(EvalParseError(err))  #505 (line in Coconut source)
        if _coconut.isinstance(parsed, Right):  #506 (line in Coconut source)
            template = _coconut.data_fields_tuple(_coconut.fields_of(Right)(parsed))[0]  #506 (line in Coconut source)
            return withLocalState(_Within(  #506 (line in Coconut source)
                lambda outside: _starting(template)._replace(  #507 (line in Coconut source)
                    rsContext=outside.rsContext._replace(  #508 (line in Coconut source)
                        contextLookup=lambda name: _Pure(  #509 (line in Coconut source)
                            lookupLooseDef(null, toGVal(name), context)))),  #510 (line in Coconut source)
                capturing(runTemplate(template)).__bind__(_captured_value),  #514 (line in Coconut source)
                _as_before))  #515 (line in Coconut source)


        #: the variables of every template. What a template writes with eval is HTML
        #: already, if that's what it's for.
        raise _coconut.NotImplementedError  #503 (line in Coconut source)
else:  #503 (line in Coconut source)
    @_coconut_tco  #503 (line in Coconut source)
    @_coconut_match_params('2 context, parsed', {"context": 'GVal', "parsed": 'Either[T.Any, Template[T.Any]]', "return": '_Result'})  #503 (line in Coconut source)
    def _evaluated(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #503 (line in Coconut source)

        _coconut_match_check_4 = False  # type: _coconut.bool  #503 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #503 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #503 (line in Coconut source)
        if not _coconut_match_check_4:  #505 (line in Coconut source)
            if _coconut_match_args_len == 2:  #505 (line in Coconut source)
                _coconut_match_temp_67 = _coconut_match_args[1]  #505 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_67, Left if TYPE_CHECKING or _coconut_type(Left) is _coconut_type else _coconut_checkable(Left)):  #505 (line in Coconut source)
                    _coconut_match_temp_68 = _coconut_match_fields(_coconut_match_temp_67, Left, 'Left', 1)  # type: _coconut_matched_fields  #505 (line in Coconut source)
                    if _coconut_match_temp_68 is not None:  #505 (line in Coconut source)
                        _coconut_match_set_name_err = _coconut_match_temp_68[0]  #505 (line in Coconut source)
                        if not _coconut_match_kwargs:  #505 (line in Coconut source)
                            _coconut_match_check_4 = True  #505 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_68 is None:  #505 (line in Coconut source)
                        _coconut_match_check_4 = None  #505 (line in Coconut source)
                        _coconut_match_left_out_4 = (_coconut_match_temp_67, Left, 'Left', 1, ())  #505 (line in Coconut source)
            if _coconut_match_check_4:  #505 (line in Coconut source)
                err = _coconut_match_set_name_err  #505 (line in Coconut source)

                return _coconut_tail_call_of(throwHere)(EvalParseError(err))  #505 (line in Coconut source)

        if not _coconut_match_check_4:  #506 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("context" not in _coconut_match_kwargs):  #506 (line in Coconut source)
                _coconut_match_set_name_context = _coconut_match_args[0]  #506 (line in Coconut source)
                _coconut_match_temp_69 = _coconut_match_args[1]  #506 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_69, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right)):  #506 (line in Coconut source)
                    _coconut_match_temp_70 = _coconut_match_fields(_coconut_match_temp_69, Right, 'Right', 1)  # type: _coconut_matched_fields  #506 (line in Coconut source)
                    if _coconut_match_temp_70 is not None:  #506 (line in Coconut source)
                        _coconut_match_set_name_template = _coconut_match_temp_70[0]  #506 (line in Coconut source)
                        if not _coconut_match_kwargs:  #506 (line in Coconut source)
                            _coconut_match_check_4 = True  #506 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_70 is None:  #506 (line in Coconut source)
                        _coconut_match_check_4 = None  #506 (line in Coconut source)
                        _coconut_match_left_out_4 = (_coconut_match_temp_69, Right, 'Right', 1, ())  #506 (line in Coconut source)
            if _coconut_match_check_4:  #506 (line in Coconut source)
                context = _coconut_match_set_name_context  #506 (line in Coconut source)
                template = _coconut_match_set_name_template  #506 (line in Coconut source)

                return _coconut_tail_call_of(withLocalState)(_Within(  #506 (line in Coconut source)
                    lambda outside: _starting(template)._replace(  #507 (line in Coconut source)
                        rsContext=outside.rsContext._replace(  #508 (line in Coconut source)
                            contextLookup=lambda name: _Pure(  #509 (line in Coconut source)
                                lookupLooseDef(null, toGVal(name), context)))),  #510 (line in Coconut source)
                    capturing(runTemplate(template)).__bind__(_captured_value),  #514 (line in Coconut source)
                    _as_before))  #515 (line in Coconut source)





        if not _coconut_match_check_4:  #503 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _evaluated', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_4 is None and _coconut_match_left_out_4)  #503 (line in Coconut source)




_SCOPE: frozendict[str, GVal] = builtins_ | {  #521 (line in Coconut source)
    "eval": fromFunction(_coconut_partial(_with_args,  #522 (line in Coconut source)
        "eval", "expected: (src, context)", [("src", null), ("context", null)], _eval))}  #523 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #521 (line in Coconut source)


def defaultScope() -> frozendict[str, GVal]:  #528 (line in Coconut source)
    """
    defaultScope :: [(Text, GVal (Run p m h))]
    """  #531 (line in Coconut source)
    return _SCOPE  #532 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(defaultScope)  #528 (line in Coconut source)


__all__ = [  #535 (line in Coconut source)
    "AnyRuntimeError",  #536 (line in Coconut source)
    "ArgumentsError",  #537 (line in Coconut source)
    "baseTemplate",  #538 (line in Coconut source)
    "defaultScope",  #539 (line in Coconut source)
    "easyContext",  #540 (line in Coconut source)
    "easyContextEx",  #541 (line in Coconut source)
    "easyRender",  #542 (line in Coconut source)
    "easyRenderM",  #543 (line in Coconut source)
    "encode",  #544 (line in Coconut source)
    "EvalParseError",  #545 (line in Coconut source)
    "extractArgs",  #546 (line in Coconut source)
    "extractArgsDefL",  #547 (line in Coconut source)
    "extractArgsL",  #548 (line in Coconut source)
    "extractArgsT",  #549 (line in Coconut source)
    "GingerContext",  #550 (line in Coconut source)
    "hoistContext",  #551 (line in Coconut source)
    "hoistNewlines",  #552 (line in Coconut source)
    "hoistRun",  #553 (line in Coconut source)
    "hoistRunState",  #554 (line in Coconut source)
    "IndexError_",  #555 (line in Coconut source)
    "liftRun",  #556 (line in Coconut source)
    "liftRun2",  #557 (line in Coconut source)
    "macroToGVal",  #558 (line in Coconut source)
    "makeContext",  #559 (line in Coconut source)
    "makeContext_",  #560 (line in Coconut source)
    "makeContextExM_",  #561 (line in Coconut source)
    "makeContextHtml",  #562 (line in Coconut source)
    "makeContextHtmlExM",  #563 (line in Coconut source)
    "makeContextHtmlM",  #564 (line in Coconut source)
    "makeContextM",  #565 (line in Coconut source)
    "makeContextM_",  #566 (line in Coconut source)
    "makeContextText",  #567 (line in Coconut source)
    "makeContextTextExM",  #568 (line in Coconut source)
    "makeContextTextM",  #569 (line in Coconut source)
    "NotAFunctionError",  #570 (line in Coconut source)
    "Run",  #571 (line in Coconut source)
    "runExpression",  #572 (line in Coconut source)
    "runGinger",  #573 (line in Coconut source)
    "runGingerT",  #574 (line in Coconut source)
    "RunState",  #575 (line in Coconut source)
    "runStatement",  #576 (line in Coconut source)
    "runTemplate",  #577 (line in Coconut source)
    "RuntimeError_",  #578 (line in Coconut source)
    "RuntimeErrorAt",  #579 (line in Coconut source)
    "runtimeErrorMessage",  #580 (line in Coconut source)
    "runtimeErrorWhat",  #581 (line in Coconut source)
    "runtimeErrorWhere",  #582 (line in Coconut source)
    "TypeError_",  #583 (line in Coconut source)
    "UndefinedBlockError"]  #584 (line in Coconut source)
