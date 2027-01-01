#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xfb6827b9

# Compiled with Coconut version 3.4.0-post_dev140
# This file was compiled from ../../../prelude-source/Test/Tasty/__init__.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Test.Tasty: test suites made of a tree of tests of any kind (the tasty
package): unit tests from Test.Tasty.HUnit, properties from
Test.Tasty.QuickCheck, or your own, from Test.Tasty.Providers.

    from prelude.Test.Tasty import *
    from prelude.Test.Tasty.HUnit import testCase, operator @?=
    from prelude.Test.Tasty.QuickCheck import testProperty

    def reversing(xs: T.List[int]) -> bool = xs[::-1][::-1] == xs

    tests = testGroup("Lists", [
        testCase("sorting", sorted([2, 1]) @?= [1, 2]),
        testProperty("reversing", reversing),
    ])

    if __name__ == "__main__":
        unsafePerformIO(defaultMain(tests))

defaultMain reads the command line's options (see --help): -p selects tests
(see Test.Tasty.Patterns), -j is how many run at once, -t is how long each can
take, and -l lists them. It exits with status 1 if a test fails.

Options can also be set for part of a tree, with localOption and adjustOption;
since Python has no types to find the option by, adjustOption and askOption
take it: adjustOption(QuickCheckTests, ..., tree).

Haskell's tasty also turns signals like SIGTERM into exceptions; this doesn't,
since that would keep deadlocks from being detected, which makes the test
that's stuck fail.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev140', '39', True)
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



if TYPE_CHECKING:  #33 (line in Coconut source)
    import typing as T  #33 (line in Coconut source)
else:  #33 (line in Coconut source)
    try:  #33 (line in Coconut source)
        T = _coconut.typing  #33 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #33 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #33 (line in Coconut source)

from prelude.base.io import IO  #35 (line in Coconut source)
from prelude.base.types import Unit  #36 (line in Coconut source)
from prelude.Test.Tasty.CmdLine import defaultMainWithIngredients  #37 (line in Coconut source)
from prelude.Test.Tasty.Core import AllFinish  #38 (line in Coconut source)
from prelude.Test.Tasty.Core import AllSucceed  #38 (line in Coconut source)
from prelude.Test.Tasty.Core import AskOptions  #38 (line in Coconut source)
from prelude.Test.Tasty.Core import DependencyType  #38 (line in Coconut source)
from prelude.Test.Tasty.Core import PlusTestOptions  #38 (line in Coconut source)
from prelude.Test.Tasty.Core import ResourceSpec  #38 (line in Coconut source)
from prelude.Test.Tasty.Core import TestName  #38 (line in Coconut source)
from prelude.Test.Tasty.Core import TestTree  #38 (line in Coconut source)
from prelude.Test.Tasty.Core import WithResource  #38 (line in Coconut source)
from prelude.Test.Tasty.Core import after  #38 (line in Coconut source)
from prelude.Test.Tasty.Core import after_  #38 (line in Coconut source)
from prelude.Test.Tasty.Core import dependentTestGroup  #38 (line in Coconut source)
from prelude.Test.Tasty.Core import inOrderTestGroup  #38 (line in Coconut source)
from prelude.Test.Tasty.Core import sequentialTestGroup  #38 (line in Coconut source)
from prelude.Test.Tasty.Core import testGroup  #38 (line in Coconut source)
from prelude.Test.Tasty.Ingredients.Basic import consoleTestReporter  #55 (line in Coconut source)
from prelude.Test.Tasty.Ingredients.Basic import includingOptions  #55 (line in Coconut source)
from prelude.Test.Tasty.Ingredients.Basic import listingTests  #55 (line in Coconut source)
from prelude.Test.Tasty.Options import changeOption  #60 (line in Coconut source)
from prelude.Test.Tasty.Options import lookupOption  #60 (line in Coconut source)
from prelude.Test.Tasty.Options import setOption  #60 (line in Coconut source)
from prelude.Test.Tasty.Options import IsOption  #60 (line in Coconut source)
from prelude.Test.Tasty.Options.Core import NoTimeout  #61 (line in Coconut source)
from prelude.Test.Tasty.Options.Core import Timeout  #61 (line in Coconut source)
from prelude.Test.Tasty.Options.Core import TimeoutAfter  #61 (line in Coconut source)
from prelude.Test.Tasty.Options.Core import mkTimeout  #61 (line in Coconut source)
from prelude.typevars import TypeForm  #62 (line in Coconut source)


#: defaultIngredients :: [Ingredient]
defaultIngredients = [listingTests, consoleTestReporter]  #66 (line in Coconut source)


@_coconut_tco  #69 (line in Coconut source)
def defaultMain(tree: TestTree) -> IO[Unit]:  #69 (line in Coconut source)
    """
    defaultMain :: TestTree -> IO ()
    -- runs the tests, with the options on the command line, and exits
    """  #73 (line in Coconut source)
    return _coconut_tail_call_of(defaultMainWithIngredients)(defaultIngredients, tree)  #74 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(defaultMain)  #69 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #77 (line in Coconut source)

@_coconut_tco  #81 (line in Coconut source)
def adjustOption(tp: TypeForm[_coconut_typevar_A_0], func: _coconut.typing.Callable[[_coconut_typevar_A_0], IsOption], tree: TestTree) -> TestTree:  #77 (line in Coconut source)
    """
    adjustOption :: forall v. IsOption v => (v -> v) -> TestTree -> TestTree
    -- changes the value of an option in a tree
    """  #81 (line in Coconut source)
    return _coconut_tail_call_of(PlusTestOptions)(_coconut_partial(changeOption, tp, func), tree)  #82 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(adjustOption)  #77 (line in Coconut source)


@_coconut_tco  #85 (line in Coconut source)
def localOption(x: IsOption, tree: TestTree) -> TestTree:  #85 (line in Coconut source)
    """
    localOption :: IsOption v => v -> TestTree -> TestTree
    -- sets an option in a tree
    """  #89 (line in Coconut source)
    return _coconut_tail_call_of(PlusTestOptions)(_coconut_partial(setOption, x), tree)  #90 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(localOption)  #85 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #93 (line in Coconut source)

@_coconut_tco  #97 (line in Coconut source)
def askOption(tp: TypeForm[_coconut_typevar_A_1], func: _coconut.typing.Callable[[_coconut_typevar_A_1], TestTree]) -> TestTree:  #93 (line in Coconut source)
    """
    askOption :: IsOption v => (v -> TestTree) -> TestTree
    -- a tree that depends on the value of an option
    """  #97 (line in Coconut source)
    return _coconut_tail_call_of(AskOptions)(lambda options: func(lookupOption(tp, options)))  #98 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(askOption)  #93 (line in Coconut source)


@_coconut_tco  #101 (line in Coconut source)
def withResource(  #101 (line in Coconut source)
    acquire: IO[T.Any],  #102 (line in Coconut source)
    release: _coconut.typing.Callable[[T.Any], IO[T.Any]],  #103 (line in Coconut source)
    tree: _coconut.typing.Callable[[IO[T.Any]], TestTree]  #104 (line in Coconut source)
    ) -> TestTree:  #105 (line in Coconut source)
    """
    withResource :: IO a -> (a -> IO ()) -> (IO a -> TestTree) -> TestTree
    -- a resource that the tests in a tree share, which is acquired before the
    --  first of them that runs, and released after the last. The tree is
    --  given an action to get it, which only works inside the tests
    """  #111 (line in Coconut source)
    return _coconut_tail_call_of(WithResource)(ResourceSpec(acquire, release), tree)  #112 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withResource)  #101 (line in Coconut source)


__all__ = [  #115 (line in Coconut source)
    "TestName",  #116 (line in Coconut source)
    "TestTree",  #117 (line in Coconut source)
    "testGroup",  #118 (line in Coconut source)
    "dependentTestGroup",  #119 (line in Coconut source)
    "sequentialTestGroup",  #120 (line in Coconut source)
    "inOrderTestGroup",  #121 (line in Coconut source)
    "defaultMain",  #122 (line in Coconut source)
    "defaultMainWithIngredients",  #123 (line in Coconut source)
    "defaultIngredients",  #124 (line in Coconut source)
    "includingOptions",  #125 (line in Coconut source)
    "adjustOption",  #126 (line in Coconut source)
    "localOption",  #127 (line in Coconut source)
    "askOption",  #128 (line in Coconut source)
    "Timeout",  #129 (line in Coconut source)
    "TimeoutAfter",  #130 (line in Coconut source)
    "NoTimeout",  #131 (line in Coconut source)
    "mkTimeout",  #132 (line in Coconut source)
    "withResource",  #133 (line in Coconut source)
    "DependencyType",  #134 (line in Coconut source)
    "AllSucceed",  #135 (line in Coconut source)
    "AllFinish",  #136 (line in Coconut source)
    "after",  #137 (line in Coconut source)
    "after_"]  #138 (line in Coconut source)
