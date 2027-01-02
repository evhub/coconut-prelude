#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xccb0e126

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../prelude-source/Test/Falsify/__init__.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Test.Falsify (the falsify package): property testing in which generators
shrink what they generate by themselves, even if they're monadic.

    from prelude.Test.Falsify import Property, assert_, gen
    import prelude.Test.Falsify.Generator as Gen
    import prelude.Test.Falsify.Predicate as P
    import prelude.Test.Falsify.Range as Range

    @do
    async def prop_sorted() -> Property[None]:
        n = await gen(Gen.int(Range.inclusive((1, 10))))
        xs = await gen(Gen.list(Range.inclusive((n, 20)), Gen.int(Range.inclusive((0, 9)))))
        return assert_(P.pairwise(P.le)(xs=xs))

    main = defaultMain(testProperty("sorted", prop_sorted()))   # from Test.Tasty.Falsify

This fails, and says which values it fails for:

    failed after 5 shrinks
    (xs !! 0) > (xs !! 1)
    xs      : [1,0]
    xs !! 0 : 1
    xs !! 1 : 0

QuickCheck shrinks a value with a function that someone has to write, and
Hedgehog along with the random choices it was made from, but for only one
await at a time: once xs is being shrunk, n can't be. falsify shrinks the
random samples themselves, which a generator then runs on again, so it can
always go on with either.

    unIO(Interactive.falsify(prop_sorted()))   # from Test.Falsify.Interactive

looks for a counterexample without a framework.

Gen (the type), Property, and Fun are here; the types of predicates and ranges
are P.Predicate and Range.Range.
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



from prelude.Test.Falsify.GenDefault import GenDefault  #40 (line in Coconut source)
from prelude.Test.Falsify.GenDefault import genDefault  #40 (line in Coconut source)
from prelude.Test.Falsify.GenDefault.Std import Std  #41 (line in Coconut source)
from prelude.Test.Falsify.Internal.Function import Fun  #42 (line in Coconut source)
from prelude.Test.Falsify.Internal.Function import applyFun  #42 (line in Coconut source)
from prelude.Test.Falsify.Internal.Function import applyFun2  #42 (line in Coconut source)
from prelude.Test.Falsify.Internal.Function import applyFun3  #42 (line in Coconut source)
from prelude.Test.Falsify.Internal.Generator import Gen  #43 (line in Coconut source)
from prelude.Test.Falsify.Internal.Property import Property  #44 (line in Coconut source)
from prelude.Test.Falsify.Internal.Property import assert_  #44 (line in Coconut source)
from prelude.Test.Falsify.Internal.Property import collect  #44 (line in Coconut source)
from prelude.Test.Falsify.Internal.Property import discard  #44 (line in Coconut source)
from prelude.Test.Falsify.Internal.Property import gen  #44 (line in Coconut source)
from prelude.Test.Falsify.Internal.Property import genWith  #44 (line in Coconut source)
from prelude.Test.Falsify.Internal.Property import getContext  #44 (line in Coconut source)
from prelude.Test.Falsify.Internal.Property import info  #44 (line in Coconut source)
from prelude.Test.Falsify.Internal.Property import label  #44 (line in Coconut source)
from prelude.Test.Falsify.Internal.Property import sized  #44 (line in Coconut source)
from prelude.Test.Falsify.Internal.Property import testFailed  #44 (line in Coconut source)
from prelude.Test.Falsify.Internal.Property import testGen  #44 (line in Coconut source)
from prelude.Test.Falsify.Internal.Property import testGen_  #44 (line in Coconut source)
from prelude.Test.Falsify.Internal.Property import testMinimum  #44 (line in Coconut source)
from prelude.Test.Falsify.Internal.Property import testMinimumForIteration  #44 (line in Coconut source)
from prelude.Test.Falsify.Internal.Property import testShrinking  #44 (line in Coconut source)
from prelude.Test.Falsify.Internal.Property import testShrinkingForIteration  #44 (line in Coconut source)
from prelude.Test.Falsify.Internal.Property import testShrinkingOfGen  #44 (line in Coconut source)
from prelude.Test.Falsify.Internal.Property import testShrinkingOfGenForIteration  #44 (line in Coconut source)
from prelude.Test.Falsify.Marked import Drop  #65 (line in Coconut source)
from prelude.Test.Falsify.Marked import Keep  #65 (line in Coconut source)
from prelude.Test.Falsify.Marked import Mark  #65 (line in Coconut source)


__all__ = [  #68 (line in Coconut source)
    "Property",  #69 (line in Coconut source)
    "Gen",  #70 (line in Coconut source)
    "gen",  #71 (line in Coconut source)
    "genWith",  #72 (line in Coconut source)
    "assert_",  #73 (line in Coconut source)
    "testFailed",  #74 (line in Coconut source)
    "discard",  #75 (line in Coconut source)
    "label",  #76 (line in Coconut source)
    "collect",  #77 (line in Coconut source)
    "info",  #78 (line in Coconut source)
    "getContext",  #79 (line in Coconut source)
    "sized",  #80 (line in Coconut source)
    "testMinimum",  #81 (line in Coconut source)
    "testMinimumForIteration",  #82 (line in Coconut source)
    "testShrinking",  #83 (line in Coconut source)
    "testShrinkingForIteration",  #84 (line in Coconut source)
    "testShrinkingOfGen",  #85 (line in Coconut source)
    "testShrinkingOfGenForIteration",  #86 (line in Coconut source)
    "testGen",  #87 (line in Coconut source)
    "testGen_",  #88 (line in Coconut source)
    "Fun",  #89 (line in Coconut source)
    "applyFun",  #90 (line in Coconut source)
    "applyFun2",  #91 (line in Coconut source)
    "applyFun3",  #92 (line in Coconut source)
    "Mark",  #93 (line in Coconut source)
    "Keep",  #94 (line in Coconut source)
    "Drop",  #95 (line in Coconut source)
    "GenDefault",  #96 (line in Coconut source)
    "genDefault",  #97 (line in Coconut source)
    "Std"]  #98 (line in Coconut source)
