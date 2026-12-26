#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xd48de1da

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../../prelude-source/Test/Hspec/__init__.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Test.Hspec (the hspec package): tests that read as a description of what they
test.

    spec = describe("Prelude.head",
        it("returns the first element of a list",
            head([23, 24]) `shouldBe` 23),
        it("raises an exception if used with an empty list",
            (() => head([])) `shouldThrow` anyException),
        prop("returns the first element of an *arbitrary* list", headIsFirst),
    )

    if __name__ == "__main__":
        unIO(hspec(spec))

prints

    Prelude.head
      returns the first element of a list [✔]
      raises an exception if used with an empty list [✔]
      returns the first element of an *arbitrary* list [✔]

    Finished in 0.0028 seconds
    3 examples, 0 failures

and exits with status 1 if anything failed (see --help for its options). A
Spec is also a monad, so its parts can be in a do block, with runIO for what to
do before anything runs:

    @do
    async def spec() -> Spec:
        config = await runIO(readFile("config.json"))
        await describe("a", it("...", ...))
        return describe("b", it("...", ...))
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



_coconut_star_import_0 = _coconut_star_import(_coconut.globals(), "prelude.Test.Hspec.Expectations")  # NOQA (re-exported)  #37 (line in Coconut source)
from prelude.Test.Hspec.Expectations import *  # NOQA (re-exported)  #37 (line in Coconut source)
_coconut_star_import_0.finish()  # NOQA (re-exported)  #37 (line in Coconut source)
import prelude.Test.Hspec.Expectations as _Expectations  #38 (line in Coconut source)
from prelude.Test.Hspec.Core.Hooks import ActionWith  # NOQA (re-exported)  #39 (line in Coconut source)
from prelude.Test.Hspec.Core.Hooks import before  # NOQA (re-exported)  #39 (line in Coconut source)
from prelude.Test.Hspec.Core.Hooks import before_  # NOQA (re-exported)  #39 (line in Coconut source)
from prelude.Test.Hspec.Core.Hooks import beforeWith  # NOQA (re-exported)  #39 (line in Coconut source)
from prelude.Test.Hspec.Core.Hooks import beforeAll  # NOQA (re-exported)  #39 (line in Coconut source)
from prelude.Test.Hspec.Core.Hooks import beforeAll_  # NOQA (re-exported)  #39 (line in Coconut source)
from prelude.Test.Hspec.Core.Hooks import beforeAllWith  # NOQA (re-exported)  #39 (line in Coconut source)
from prelude.Test.Hspec.Core.Hooks import after  # NOQA (re-exported)  #39 (line in Coconut source)
from prelude.Test.Hspec.Core.Hooks import after_  # NOQA (re-exported)  #39 (line in Coconut source)
from prelude.Test.Hspec.Core.Hooks import afterAll  # NOQA (re-exported)  #39 (line in Coconut source)
from prelude.Test.Hspec.Core.Hooks import afterAll_  # NOQA (re-exported)  #39 (line in Coconut source)
from prelude.Test.Hspec.Core.Hooks import around  # NOQA (re-exported)  #39 (line in Coconut source)
from prelude.Test.Hspec.Core.Hooks import around_  # NOQA (re-exported)  #39 (line in Coconut source)
from prelude.Test.Hspec.Core.Hooks import aroundWith  # NOQA (re-exported)  #39 (line in Coconut source)
from prelude.Test.Hspec.Core.Hooks import aroundAll  # NOQA (re-exported)  #39 (line in Coconut source)
from prelude.Test.Hspec.Core.Hooks import aroundAll_  # NOQA (re-exported)  #39 (line in Coconut source)
from prelude.Test.Hspec.Core.Hooks import aroundAllWith  # NOQA (re-exported)  #39 (line in Coconut source)
from prelude.Test.Hspec.Core.Hooks import mapSubject  # NOQA (re-exported)  #39 (line in Coconut source)
from prelude.Test.Hspec.Core.Hooks import ignoreSubject  # NOQA (re-exported)  #39 (line in Coconut source)
from prelude.Test.Hspec.Core.Runner import hspec  # NOQA (re-exported)  #43 (line in Coconut source)
from prelude.Test.Hspec.Core.Spec import Spec  # NOQA (re-exported)  #44 (line in Coconut source)
from prelude.Test.Hspec.Core.Spec import SpecM  # NOQA (re-exported)  #44 (line in Coconut source)
from prelude.Test.Hspec.Core.Spec import it  # NOQA (re-exported)  #44 (line in Coconut source)
from prelude.Test.Hspec.Core.Spec import specify  # NOQA (re-exported)  #44 (line in Coconut source)
from prelude.Test.Hspec.Core.Spec import describe  # NOQA (re-exported)  #44 (line in Coconut source)
from prelude.Test.Hspec.Core.Spec import context  # NOQA (re-exported)  #44 (line in Coconut source)
from prelude.Test.Hspec.Core.Spec import example  # NOQA (re-exported)  #44 (line in Coconut source)
from prelude.Test.Hspec.Core.Spec import parallel  # NOQA (re-exported)  #44 (line in Coconut source)
from prelude.Test.Hspec.Core.Spec import sequential  # NOQA (re-exported)  #44 (line in Coconut source)
from prelude.Test.Hspec.Core.Spec import runIO  # NOQA (re-exported)  #44 (line in Coconut source)
from prelude.Test.Hspec.Core.Spec import pending  # NOQA (re-exported)  #44 (line in Coconut source)
from prelude.Test.Hspec.Core.Spec import pendingWith  # NOQA (re-exported)  #44 (line in Coconut source)
from prelude.Test.Hspec.Core.Spec import xit  # NOQA (re-exported)  #44 (line in Coconut source)
from prelude.Test.Hspec.Core.Spec import xspecify  # NOQA (re-exported)  #44 (line in Coconut source)
from prelude.Test.Hspec.Core.Spec import xdescribe  # NOQA (re-exported)  #44 (line in Coconut source)
from prelude.Test.Hspec.Core.Spec import xcontext  # NOQA (re-exported)  #44 (line in Coconut source)
from prelude.Test.Hspec.Core.Spec import focus  # NOQA (re-exported)  #44 (line in Coconut source)
from prelude.Test.Hspec.Core.Spec import fit  # NOQA (re-exported)  #44 (line in Coconut source)
from prelude.Test.Hspec.Core.Spec import fspecify  # NOQA (re-exported)  #44 (line in Coconut source)
from prelude.Test.Hspec.Core.Spec import fdescribe  # NOQA (re-exported)  #44 (line in Coconut source)
from prelude.Test.Hspec.Core.Spec import fcontext  # NOQA (re-exported)  #44 (line in Coconut source)
from prelude.Test.Hspec.QuickCheck import prop  # NOQA (re-exported)  #48 (line in Coconut source)


__all__ = [  #51 (line in Coconut source)
    "Spec",  #52 (line in Coconut source)
    "SpecM",  #53 (line in Coconut source)
    "it",  #54 (line in Coconut source)
    "specify",  #55 (line in Coconut source)
    "describe",  #56 (line in Coconut source)
    "context",  #57 (line in Coconut source)
    "example",  #58 (line in Coconut source)
    "parallel",  #59 (line in Coconut source)
    "sequential",  #60 (line in Coconut source)
    "runIO",  #61 (line in Coconut source)
    "pending",  #62 (line in Coconut source)
    "pendingWith",  #63 (line in Coconut source)
    "xit",  #64 (line in Coconut source)
    "xspecify",  #65 (line in Coconut source)
    "xdescribe",  #66 (line in Coconut source)
    "xcontext",  #67 (line in Coconut source)
    "focus",  #68 (line in Coconut source)
    "fit",  #69 (line in Coconut source)
    "fspecify",  #70 (line in Coconut source)
    "fdescribe",  #71 (line in Coconut source)
    "fcontext",  #72 (line in Coconut source)
    "prop",  #73 (line in Coconut source)
    "ActionWith",  #74 (line in Coconut source)
    "before",  #75 (line in Coconut source)
    "before_",  #76 (line in Coconut source)
    "beforeWith",  #77 (line in Coconut source)
    "beforeAll",  #78 (line in Coconut source)
    "beforeAll_",  #79 (line in Coconut source)
    "beforeAllWith",  #80 (line in Coconut source)
    "after",  #81 (line in Coconut source)
    "after_",  #82 (line in Coconut source)
    "afterAll",  #83 (line in Coconut source)
    "afterAll_",  #84 (line in Coconut source)
    "around",  #85 (line in Coconut source)
    "around_",  #86 (line in Coconut source)
    "aroundWith",  #87 (line in Coconut source)
    "aroundAll",  #88 (line in Coconut source)
    "aroundAll_",  #89 (line in Coconut source)
    "aroundAllWith",  #90 (line in Coconut source)
    "mapSubject",  #91 (line in Coconut source)
    "ignoreSubject",  #92 (line in Coconut source)
    "hspec"]  #93 (line in Coconut source)
__all__.extend(_Expectations.__all__)  # NOQA (re-exported; pyright reads this form)  #95 (line in Coconut source)
