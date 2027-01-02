#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xf8e71936

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../prelude-source/Data/Express/__init__.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.Express: Haskell expressions that are values (the express package), which
can be looked into, matched, and evaluated.

An expression is a constant with a name, a variable, or a function applied to
an argument. They all have types, which are checked when they're put together,
and are shown as in Haskell:

    plus = value("+", (+), type (int, int) -> int)
    x = var("x", int)
    show(plus(val(1), x)) == "1 + x :: Integer"
    evaluate(plus(val(1), val(2)), int) == Just(3)

Calling an expression applies it (Haskell's :$). Where Haskell writes e //-
bindings and e // bindings, these are substituteValues and substituteSubexprs,
and bindings are a dict. Lists of letters, such as "ab", are strs.

    - Core has Expr, Hole variables and holes, and Fold what puts several
      expressions in one
    - Map and Match change expressions, and find what has the form of others
    - Canon gives variables the same names in the order that they appear
    - Instances says how values are compared and variables named, and Name
      what each type's variables are called
    - Express has expr, which finds the expression for a value
    - Triexpr finds the patterns that an expression matches, among many
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev144', '39', True)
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



_coconut_star_import_0 = _coconut_star_import(_coconut.globals(), "prelude.Data.Express.Core")  # NOQA (re-exported)  #28 (line in Coconut source)
from prelude.Data.Express.Core import *  # NOQA (re-exported)  #28 (line in Coconut source)
_coconut_star_import_0.finish()  # NOQA (re-exported)  #28 (line in Coconut source)
_coconut_star_import_1 = _coconut_star_import(_coconut.globals(), "prelude.Data.Express.Map")  # NOQA (re-exported)  #29 (line in Coconut source)
from prelude.Data.Express.Map import *  # NOQA (re-exported)  #29 (line in Coconut source)
_coconut_star_import_1.finish()  # NOQA (re-exported)  #29 (line in Coconut source)
_coconut_star_import_2 = _coconut_star_import(_coconut.globals(), "prelude.Data.Express.Fold")  # NOQA (re-exported)  #30 (line in Coconut source)
from prelude.Data.Express.Fold import *  # NOQA (re-exported)  #30 (line in Coconut source)
_coconut_star_import_2.finish()  # NOQA (re-exported)  #30 (line in Coconut source)
_coconut_star_import_3 = _coconut_star_import(_coconut.globals(), "prelude.Data.Express.Hole")  # NOQA (re-exported)  #31 (line in Coconut source)
from prelude.Data.Express.Hole import *  # NOQA (re-exported)  #31 (line in Coconut source)
_coconut_star_import_3.finish()  # NOQA (re-exported)  #31 (line in Coconut source)
_coconut_star_import_4 = _coconut_star_import(_coconut.globals(), "prelude.Data.Express.Match")  # NOQA (re-exported)  #32 (line in Coconut source)
from prelude.Data.Express.Match import *  # NOQA (re-exported)  #32 (line in Coconut source)
_coconut_star_import_4.finish()  # NOQA (re-exported)  #32 (line in Coconut source)
_coconut_star_import_5 = _coconut_star_import(_coconut.globals(), "prelude.Data.Express.Name")  # NOQA (re-exported)  #33 (line in Coconut source)
from prelude.Data.Express.Name import *  # NOQA (re-exported)  #33 (line in Coconut source)
_coconut_star_import_5.finish()  # NOQA (re-exported)  #33 (line in Coconut source)
_coconut_star_import_6 = _coconut_star_import(_coconut.globals(), "prelude.Data.Express.Instances")  # NOQA (re-exported)  #34 (line in Coconut source)
from prelude.Data.Express.Instances import *  # NOQA (re-exported)  #34 (line in Coconut source)
_coconut_star_import_6.finish()  # NOQA (re-exported)  #34 (line in Coconut source)
_coconut_star_import_7 = _coconut_star_import(_coconut.globals(), "prelude.Data.Express.Canon")  # NOQA (re-exported)  #35 (line in Coconut source)
from prelude.Data.Express.Canon import *  # NOQA (re-exported)  #35 (line in Coconut source)
_coconut_star_import_7.finish()  # NOQA (re-exported)  #35 (line in Coconut source)
_coconut_star_import_8 = _coconut_star_import(_coconut.globals(), "prelude.Data.Express.Express")  # NOQA (re-exported)  #36 (line in Coconut source)
from prelude.Data.Express.Express import *  # NOQA (re-exported)  #36 (line in Coconut source)
_coconut_star_import_8.finish()  # NOQA (re-exported)  #36 (line in Coconut source)


__all__ = [  #39 (line in Coconut source)
    "App",  #40 (line in Coconut source)
    "applied",  #41 (line in Coconut source)
    "applyAll",  #42 (line in Coconut source)
    "arity",  #43 (line in Coconut source)
    "Bindings",  #44 (line in Coconut source)
    "canonicalization",  #45 (line in Coconut source)
    "canonicalizationWith",  #46 (line in Coconut source)
    "canonicalize",  #47 (line in Coconut source)
    "canonicalizeWith",  #48 (line in Coconut source)
    "canonicalVariations",  #49 (line in Coconut source)
    "complexityKey",  #50 (line in Coconut source)
    "consts",  #51 (line in Coconut source)
    "depth",  #52 (line in Coconut source)
    "encompasses",  #53 (line in Coconut source)
    "eval",  #54 (line in Coconut source)
    "evaluate",  #55 (line in Coconut source)
    "evl",  #56 (line in Coconut source)
    "Expr",  #57 (line in Coconut source)
    "expr",  #58 (line in Coconut source)
    "exprKey",  #59 (line in Coconut source)
    "fastCanonicalVariations",  #60 (line in Coconut source)
    "fastMostGeneralVariation",  #61 (line in Coconut source)
    "fastMostSpecificVariation",  #62 (line in Coconut source)
    "fill",  #63 (line in Coconut source)
    "findValidApp",  #64 (line in Coconut source)
    "fold",  #65 (line in Coconut source)
    "foldApp",  #66 (line in Coconut source)
    "Folded",  #67 (line in Coconut source)
    "foldPair",  #68 (line in Coconut source)
    "foldTrio",  #69 (line in Coconut source)
    "hasHole",  #70 (line in Coconut source)
    "hasInstanceOf",  #71 (line in Coconut source)
    "hasVar",  #72 (line in Coconut source)
    "height",  #73 (line in Coconut source)
    "hole",  #74 (line in Coconut source)
    "holeAsTypeOf",  #75 (line in Coconut source)
    "holes",  #76 (line in Coconut source)
    "Instances",  #77 (line in Coconut source)
    "isApp",  #78 (line in Coconut source)
    "isCanonical",  #79 (line in Coconut source)
    "isCanonicalWith",  #80 (line in Coconut source)
    "isComplete",  #81 (line in Coconut source)
    "isConst",  #82 (line in Coconut source)
    "isEq",  #83 (line in Coconut source)
    "isEqOrd",  #84 (line in Coconut source)
    "isEqOrdT",  #85 (line in Coconut source)
    "isEqT",  #86 (line in Coconut source)
    "isFun",  #87 (line in Coconut source)
    "isGround",  #88 (line in Coconut source)
    "isHole",  #89 (line in Coconut source)
    "isIllTyped",  #90 (line in Coconut source)
    "isInstanceOf",  #91 (line in Coconut source)
    "isOrd",  #92 (line in Coconut source)
    "isOrdT",  #93 (line in Coconut source)
    "isSubexprOf",  #94 (line in Coconut source)
    "isValue",  #95 (line in Coconut source)
    "isVar",  #96 (line in Coconut source)
    "isWellTyped",  #97 (line in Coconut source)
    "listVars",  #98 (line in Coconut source)
    "listVarsAsTypeOf",  #99 (line in Coconut source)
    "listVarsWith",  #100 (line in Coconut source)
    "lookupComparison",  #101 (line in Coconut source)
    "lookupName",  #102 (line in Coconut source)
    "lookupNames",  #103 (line in Coconut source)
    "mapConsts",  #104 (line in Coconut source)
    "mapSubexprs",  #105 (line in Coconut source)
    "mapValues",  #106 (line in Coconut source)
    "mapVars",  #107 (line in Coconut source)
    "match_",  #108 (line in Coconut source)
    "matching",  #109 (line in Coconut source)
    "matchWith",  #110 (line in Coconut source)
    "mkComparison",  #111 (line in Coconut source)
    "mkComparisonLE",  #112 (line in Coconut source)
    "mkComparisonLT",  #113 (line in Coconut source)
    "mkEq",  #114 (line in Coconut source)
    "mkEquation",  #115 (line in Coconut source)
    "mkNameWith",  #116 (line in Coconut source)
    "mkOrd",  #117 (line in Coconut source)
    "mkOrdLessEqual",  #118 (line in Coconut source)
    "mostGeneralCanonicalVariation",  #119 (line in Coconut source)
    "mostSpecificCanonicalVariation",  #120 (line in Coconut source)
    "mtyp",  #121 (line in Coconut source)
    "name",  #122 (line in Coconut source)
    "names",  #123 (line in Coconut source)
    "nubConsts",  #124 (line in Coconut source)
    "nubHoles",  #125 (line in Coconut source)
    "nubSubexprs",  #126 (line in Coconut source)
    "nubValues",  #127 (line in Coconut source)
    "nubVars",  #128 (line in Coconut source)
    "reifyEq",  #129 (line in Coconut source)
    "reifyEqOrd",  #130 (line in Coconut source)
    "reifyName",  #131 (line in Coconut source)
    "reifyOrd",  #132 (line in Coconut source)
    "renameVarsBy",  #133 (line in Coconut source)
    "showExpr",  #134 (line in Coconut source)
    "showOpExpr",  #135 (line in Coconut source)
    "showPrecExpr",  #136 (line in Coconut source)
    "size",  #137 (line in Coconut source)
    "subexprs",  #138 (line in Coconut source)
    "substituteSubexprs",  #139 (line in Coconut source)
    "substituteValues",  #140 (line in Coconut source)
    "typ",  #141 (line in Coconut source)
    "undefinedVar",  #142 (line in Coconut source)
    "unfold",  #143 (line in Coconut source)
    "unfoldApp",  #144 (line in Coconut source)
    "unfoldPair",  #145 (line in Coconut source)
    "unfoldTrio",  #146 (line in Coconut source)
    "val",  #147 (line in Coconut source)
    "validApps",  #148 (line in Coconut source)
    "Value",  #149 (line in Coconut source)
    "value",  #150 (line in Coconut source)
    "values",  #151 (line in Coconut source)
    "var",  #152 (line in Coconut source)
    "varAsTypeOf",  #153 (line in Coconut source)
    "variableNamesFromTemplate",  #154 (line in Coconut source)
    "vars"]  #155 (line in Coconut source)
