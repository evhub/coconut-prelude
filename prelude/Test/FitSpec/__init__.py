#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xb81f2109

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../prelude-source/Test/FitSpec/__init__.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Test.FitSpec: says whether properties specify a function completely, and
which of them aren't needed, by testing them with mutants of it (the fitspec
package).

    def properties(sort) = [
        property(def (xs: Word2[]) => ordered(sort(xs))),
        property(def (xs: Word2[]) => len(sort(xs)) == len(xs)),
        property(def (x: Word2, xs: Word2[]) => (x in sort(xs)) == (x in xs)),
    ]

    mainWith(Args(names=["sort xs"]), sorted, properties, type Word2[] -> Word2[])

prints something like

    Apparent incomplete and non-minimal specification based on
    4000 test cases for each of properties 1, 2, 3, 4 and 5
    for each of 4000 mutant variations.

    3 survivors (99% killed), smallest:
      \\xs -> case xs of
               [0,0,1] -> [0,1,1]
               _ -> sort xs

    apparent minimal property subsets:  {1,2,3} {1,2,4}
    conjectures:  {3}    =  {4}     96% killed (weak)
                  {1,3} ==> {5}     98% killed (weak)

so a property is missing, which should say how often each element is there,
and two of these follow from others. Several functions are tested together in
a tuple, whose type is such as type (int -> int; bool -> bool).

The values are those of Test.LeanCheck. The type of a function can be left
out if its parameters and its result have annotations.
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



import prelude.Test.LeanCheck as _LeanCheck  #37 (line in Coconut source)
_coconut_star_import_0 = _coconut_star_import(_coconut.globals(), "prelude.Test.LeanCheck")  # NOQA (re-exported)  #38 (line in Coconut source)
from prelude.Test.LeanCheck import *  # NOQA (re-exported)  #38 (line in Coconut source)
_coconut_star_import_0.finish()  # NOQA (re-exported)  #38 (line in Coconut source)
from prelude.Test.FitSpec.Engine import Properties  #39 (line in Coconut source)
from prelude.Test.FitSpec.Engine import Property  #39 (line in Coconut source)
from prelude.Test.FitSpec.Engine import property  #39 (line in Coconut source)
from prelude.Test.FitSpec.Main import args  #40 (line in Coconut source)
from prelude.Test.FitSpec.Main import Args  #40 (line in Coconut source)
from prelude.Test.FitSpec.Main import Bindings  #40 (line in Coconut source)
from prelude.Test.FitSpec.Main import defaultMain  #40 (line in Coconut source)
from prelude.Test.FitSpec.Main import Definition  #40 (line in Coconut source)
from prelude.Test.FitSpec.Main import fixargs  #40 (line in Coconut source)
from prelude.Test.FitSpec.Main import getArgs  #40 (line in Coconut source)
from prelude.Test.FitSpec.Main import getArgsWith  #40 (line in Coconut source)
from prelude.Test.FitSpec.Main import mainWith  #40 (line in Coconut source)
from prelude.Test.FitSpec.Main import NestedTuple  #40 (line in Coconut source)
from prelude.Test.FitSpec.Main import report  #40 (line in Coconut source)
from prelude.Test.FitSpec.Main import reportWith  #40 (line in Coconut source)
from prelude.Test.FitSpec.Main import reportWithExtra  #40 (line in Coconut source)
from prelude.Test.FitSpec.Main import ShowMutantAs  #40 (line in Coconut source)
from prelude.Test.FitSpec.Main import Tuple  #40 (line in Coconut source)
from prelude.Test.FitSpec.Mutable import mutants  #57 (line in Coconut source)
from prelude.Test.FitSpec.Mutable import mutiers  #57 (line in Coconut source)
from prelude.Test.FitSpec.Mutable import mutiersEq  #57 (line in Coconut source)
from prelude.Test.FitSpec.ShowMutable import mutantS  #58 (line in Coconut source)
from prelude.Test.FitSpec.ShowMutable import mutantSEq  #58 (line in Coconut source)
from prelude.Test.FitSpec.ShowMutable import showMutantAsTuple  #58 (line in Coconut source)
from prelude.Test.FitSpec.ShowMutable import showMutantBindings  #58 (line in Coconut source)
from prelude.Test.FitSpec.ShowMutable import showMutantDefinition  #58 (line in Coconut source)
from prelude.Test.FitSpec.ShowMutable import showMutantNested  #58 (line in Coconut source)
from prelude.Test.LeanCheck.Utils.Types import Int1  #66 (line in Coconut source)
from prelude.Test.LeanCheck.Utils.Types import Int2  #66 (line in Coconut source)
from prelude.Test.LeanCheck.Utils.Types import Int3  #66 (line in Coconut source)
from prelude.Test.LeanCheck.Utils.Types import Int4  #66 (line in Coconut source)
from prelude.Test.LeanCheck.Utils.Types import Nat  #66 (line in Coconut source)
from prelude.Test.LeanCheck.Utils.Types import Word1  #66 (line in Coconut source)
from prelude.Test.LeanCheck.Utils.Types import Word2  #66 (line in Coconut source)
from prelude.Test.LeanCheck.Utils.Types import Word3  #66 (line in Coconut source)
from prelude.Test.LeanCheck.Utils.Types import Word4  #66 (line in Coconut source)


__all__ = [  #79 (line in Coconut source)
    "args",  #80 (line in Coconut source)
    "Args",  #81 (line in Coconut source)
    "Bindings",  #82 (line in Coconut source)
    "defaultMain",  #83 (line in Coconut source)
    "Definition",  #84 (line in Coconut source)
    "fixargs",  #85 (line in Coconut source)
    "getArgs",  #86 (line in Coconut source)
    "getArgsWith",  #87 (line in Coconut source)
    "Int1",  #88 (line in Coconut source)
    "Int2",  #89 (line in Coconut source)
    "Int3",  #90 (line in Coconut source)
    "Int4",  #91 (line in Coconut source)
    "mainWith",  #92 (line in Coconut source)
    "mutants",  #93 (line in Coconut source)
    "mutantS",  #94 (line in Coconut source)
    "mutantSEq",  #95 (line in Coconut source)
    "mutiers",  #96 (line in Coconut source)
    "mutiersEq",  #97 (line in Coconut source)
    "Nat",  #98 (line in Coconut source)
    "NestedTuple",  #99 (line in Coconut source)
    "Properties",  #100 (line in Coconut source)
    "Property",  #101 (line in Coconut source)
    "property",  #102 (line in Coconut source)
    "report",  #103 (line in Coconut source)
    "reportWith",  #104 (line in Coconut source)
    "reportWithExtra",  #105 (line in Coconut source)
    "ShowMutantAs",  #106 (line in Coconut source)
    "showMutantAsTuple",  #107 (line in Coconut source)
    "showMutantBindings",  #108 (line in Coconut source)
    "showMutantDefinition",  #109 (line in Coconut source)
    "showMutantNested",  #110 (line in Coconut source)
    "Tuple",  #111 (line in Coconut source)
    "Word1",  #112 (line in Coconut source)
    "Word2",  #113 (line in Coconut source)
    "Word3",  #114 (line in Coconut source)
    "Word4"]  #115 (line in Coconut source)
__all__.extend(_LeanCheck.__all__)  # NOQA (re-exported; pyright reads this form)  #117 (line in Coconut source)
