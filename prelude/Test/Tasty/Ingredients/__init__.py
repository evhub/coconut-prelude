#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x2799f3cd

# Compiled with Coconut version 3.4.0-post_dev141
# This file was compiled from ../../../../prelude-source/Test/Tasty/Ingredients/__init__.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Test.Tasty.Ingredients: what can be done with a test tree. The first of a
suite's ingredients that agrees to run, given the options, does.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev141', '39', True)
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



if TYPE_CHECKING:  #6 (line in Coconut source)
    import typing as T  #6 (line in Coconut source)
else:  #6 (line in Coconut source)
    try:  #6 (line in Coconut source)
        T = _coconut.typing  #6 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #6 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #6 (line in Coconut source)

from prelude.base.classes import fmap  #8 (line in Coconut source)
from prelude.base.io import IO  #9 (line in Coconut source)
from prelude.base.types import Maybe  #10 (line in Coconut source)
from prelude.base.types import Just  #10 (line in Coconut source)
from prelude.base.types import error  #10 (line in Coconut source)
from prelude.base.types import nothing  #10 (line in Coconut source)
from prelude.Control.Concurrent.Async import concurrently  #11 (line in Coconut source)
from prelude.Test.Tasty.Core import TestTree  #12 (line in Coconut source)
from prelude.Test.Tasty.Core import Time  #12 (line in Coconut source)
from prelude.Test.Tasty.Core import treeOptions  #12 (line in Coconut source)
from prelude.Test.Tasty.Options import Option  #13 (line in Coconut source)
from prelude.Test.Tasty.Options import OptionSet  #13 (line in Coconut source)
from prelude.Test.Tasty.Options import uniqueOptionDescriptions  #13 (line in Coconut source)
from prelude.Test.Tasty.Options.Core import NumThreads  #14 (line in Coconut source)
from prelude.Test.Tasty.Options.Core import coreOptions  #14 (line in Coconut source)
from prelude.Test.Tasty.Run import StatusMap  #15 (line in Coconut source)
from prelude.Test.Tasty.Run import applyTopLevelPlusTestOptions  #15 (line in Coconut source)
from prelude.Test.Tasty.Run import launchTestTree  #15 (line in Coconut source)


if TYPE_CHECKING:  #22 (line in Coconut source)
    Reporter = _coconut.TypeAliasType("Reporter", '_coconut.typing.Callable[[StatusMap], IO[_coconut.typing.Callable[[Time], IO[bool]]]]')  # type: _coconut.typing.TypeAlias  #22 (line in Coconut source)
else:  #22 (line in Coconut source)
    Reporter = _coconut_type_alias('Reporter', '_coconut.typing.Callable[[StatusMap], IO[_coconut.typing.Callable[[Time], IO[bool]]]]', _coconut.globals())  #22 (line in Coconut source)



class _coconut_union_Ingredient(_coconut.union_base):  #25 (line in Coconut source)
    """
    data Ingredient
      = TestReporter [OptionDescription]
          (OptionSet -> TestTree -> Maybe (StatusMap -> IO (Time -> IO Bool)))
      | TestManager [OptionDescription] (OptionSet -> TestTree -> Maybe (IO Bool))
    -- a reporter runs the tests, and is given their statuses; a manager does
    --  anything else with them. Both say whether everything went well
    """  #33 (line in Coconut source)

    __slots__ = ()  #25 (line in Coconut source)
    if TYPE_CHECKING:  #25 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[TestReporter], _coconut.typing.Type[TestManager]], ...]]'  #25 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Ingredient]]'  #25 (line in Coconut source)
    else:  #25 (line in Coconut source)
        _coconut_union_variants = ('TestReporter', 'TestManager')  #25 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_Ingredient = _coconut.class_named(_coconut_py_str('Ingredient'))(_coconut_union_Ingredient)  #25 (line in Coconut source)
class TestReporter(_coconut_union_Ingredient, _coconut.NamedTuple("TestReporter", [("options", '_coconut.typing.Sequence[Option]'), ("report", '_coconut.typing.Callable[[OptionSet, TestTree], Maybe[Reporter]]')]), _coconut.union_variant):  #35 (line in Coconut source)
    __slots__ = ()  #35 (line in Coconut source)
    _coconut_is_data = True  #35 (line in Coconut source)
    __match_args__ = ('options', 'report')  #35 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #35 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #35 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #35 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #35 (line in Coconut source)
    def __eq__(self, other):  #35 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #35 (line in Coconut source)
    def __hash__(self):  #35 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #35 (line in Coconut source)
    if not TYPE_CHECKING:  #35 (line in Coconut source)
        options: _coconut.typing.Sequence[Option]  #35 (line in Coconut source)
        report: _coconut.typing.Callable[[OptionSet, TestTree], Maybe[Reporter]]  #35 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #35 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #35 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #35 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #35 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #35 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (options, report,) = _coconut.data_field_getters(2)  #35 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #35 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('options', 'report'))  #35 (line in Coconut source)

class TestManager(_coconut_union_Ingredient, _coconut.NamedTuple("TestManager", [("options", '_coconut.typing.Sequence[Option]'), ("manage", '_coconut.typing.Callable[[OptionSet, TestTree], Maybe[IO[bool]]]')]), _coconut.union_variant):  #40 (line in Coconut source)
    __slots__ = ()  #40 (line in Coconut source)
    _coconut_is_data = True  #40 (line in Coconut source)
    __match_args__ = ('options', 'manage')  #40 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #40 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #40 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #40 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #40 (line in Coconut source)
    def __eq__(self, other):  #40 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #40 (line in Coconut source)
    def __hash__(self):  #40 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #40 (line in Coconut source)
    if not TYPE_CHECKING:  #40 (line in Coconut source)
        options: _coconut.typing.Sequence[Option]  #40 (line in Coconut source)
        manage: _coconut.typing.Callable[[OptionSet, TestTree], Maybe[IO[bool]]]  #40 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #40 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #40 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #40 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #40 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #40 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (options, manage,) = _coconut.data_field_getters(2)  #40 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #40 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('options', 'manage'))  #40 (line in Coconut source)


if TYPE_CHECKING:  #25 (line in Coconut source)
    Ingredient: _coconut.typing.TypeAlias = TestReporter | TestManager  #25 (line in Coconut source)
else:  #25 (line in Coconut source)
    _coconut_union_Ingredient.__union_variants__ = (TestReporter, TestManager)  #25 (line in Coconut source)
    _coconut_union_Ingredient.__union__ = _coconut_union_Ingredient  #25 (line in Coconut source)
    Ingredient = _coconut_union_Ingredient  #25 (line in Coconut source)

if TYPE_CHECKING:  #43 (line in Coconut source)
    @_coconut_tco  #43 (line in Coconut source)
    def _try_ingredient(options: OptionSet, tree: TestTree, ingredient: Ingredient) -> Maybe[IO[bool]]:  #43 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #43 (line in Coconut source)
            if _coconut.isinstance(ingredient, TestReporter) or _coconut.isinstance(ingredient, TestManager):  #43 (line in Coconut source)
                pass  #43 (line in Coconut source)
            else:  #43 (line in Coconut source)
                _coconut.match_must_be_total(ingredient)  #43 (line in Coconut source)
        if _coconut.isinstance(ingredient, TestReporter):  #45 (line in Coconut source)
            report = ingredient.report  #45 (line in Coconut source)
            return (fmap)(  #45 (line in Coconut source)
                _coconut_partial(launchTestTree, options, tree),  #46 (line in Coconut source)
                report(options, tree))  #45 (line in Coconut source)
        if _coconut.isinstance(ingredient, TestManager):  #48 (line in Coconut source)
            manage = ingredient.manage  #48 (line in Coconut source)
            return manage(options, tree)  #48 (line in Coconut source)


        raise _coconut.NotImplementedError  #43 (line in Coconut source)
else:  #43 (line in Coconut source)
    @_coconut_tco  #43 (line in Coconut source)
    @_coconut_match_params('3 options, tree, ingredient', {"options": 'OptionSet', "tree": 'TestTree', "ingredient": 'Ingredient', "return": 'Maybe[IO[bool]]'})  #43 (line in Coconut source)
    def _try_ingredient(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #43 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #43 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #43 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #43 (line in Coconut source)
        if not _coconut_match_check_0:  #45 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("options" not in _coconut_match_kwargs) and ("tree" not in _coconut_match_kwargs):  #45 (line in Coconut source)
                _coconut_match_set_name_options = _coconut_match_args[0]  #45 (line in Coconut source)
                _coconut_match_set_name_tree = _coconut_match_args[1]  #45 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[2]  #45 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, TestReporter):  #45 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_temp_0 if _coconut_type(_coconut_match_temp_0) is TestReporter and _coconut.len(_coconut_match_temp_0) == 2 else _coconut_match_data_fields(_coconut_match_temp_0, TestReporter, 'TestReporter', 2)  #45 (line in Coconut source)
                    if _coconut_match_temp_1 is not None:  #45 (line in Coconut source)
                        _coconut_match_set_name_report = _coconut_match_temp_1[1]  #45 (line in Coconut source)
                        if not _coconut_match_kwargs:  #45 (line in Coconut source)
                            _coconut_match_check_0 = True  #45 (line in Coconut source)
            if _coconut_match_check_0:  #45 (line in Coconut source)
                options = _coconut_match_set_name_options  #45 (line in Coconut source)
                tree = _coconut_match_set_name_tree  #45 (line in Coconut source)
                report = _coconut_match_set_name_report  #45 (line in Coconut source)

                return _coconut_tail_call_of((fmap))(  #45 (line in Coconut source)
                    _coconut_partial(launchTestTree, options, tree),  #46 (line in Coconut source)
                    report(  #45 (line in Coconut source)
                    options, tree))  #46 (line in Coconut source)

        if not _coconut_match_check_0:  #48 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("options" not in _coconut_match_kwargs) and ("tree" not in _coconut_match_kwargs):  #48 (line in Coconut source)
                _coconut_match_set_name_options = _coconut_match_args[0]  #48 (line in Coconut source)
                _coconut_match_set_name_tree = _coconut_match_args[1]  #48 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[2]  #48 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_2, TestManager):  #48 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_temp_2 if _coconut_type(_coconut_match_temp_2) is TestManager and _coconut.len(_coconut_match_temp_2) == 2 else _coconut_match_data_fields(_coconut_match_temp_2, TestManager, 'TestManager', 2)  #48 (line in Coconut source)
                    if _coconut_match_temp_3 is not None:  #48 (line in Coconut source)
                        _coconut_match_set_name_manage = _coconut_match_temp_3[1]  #48 (line in Coconut source)
                        if not _coconut_match_kwargs:  #48 (line in Coconut source)
                            _coconut_match_check_0 = True  #48 (line in Coconut source)
            if _coconut_match_check_0:  #48 (line in Coconut source)
                options = _coconut_match_set_name_options  #48 (line in Coconut source)
                tree = _coconut_match_set_name_tree  #48 (line in Coconut source)
                manage = _coconut_match_set_name_manage  #48 (line in Coconut source)

                return _coconut_tail_call_of(manage)(options, tree)  #48 (line in Coconut source)



        if _coconut_match_check_0 is False:  #43 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _try_ingredient', _coconut_match_args, _coconut_match_kwargs)  #43 (line in Coconut source)




def tryIngredients(  #51 (line in Coconut source)
    ingredients: _coconut.typing.Sequence[Ingredient],  #52 (line in Coconut source)
    options: OptionSet,  #53 (line in Coconut source)
    tree: TestTree  #54 (line in Coconut source)
    ) -> Maybe[IO[bool]]:  #55 (line in Coconut source)
    """
    tryIngredients :: [Ingredient] -> OptionSet -> TestTree -> Maybe (IO Bool)
    -- runs the first ingredient that agrees to
    """  #59 (line in Coconut source)
    _coconut_where_top_0, _coconut_where_inside_0 = applyTopLevelPlusTestOptions(options, tree)  #68 (line in Coconut source)


    return next((  #60 (line in Coconut source)
            Just(io)  #62 (line in Coconut source)
            for ingredient in ingredients  #63 (line in Coconut source)
            for io in _try_ingredient(_coconut_where_top_0, _coconut_where_inside_0, ingredient)),  #64 (line in Coconut source)
        nothing)  #66 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(tryIngredients)  #51 (line in Coconut source)


if TYPE_CHECKING:  #71 (line in Coconut source)
    def ingredientOptions(ingredient: Ingredient) -> _coconut.typing.Sequence[Option]:  #71 (line in Coconut source)
        """
    ingredientOptions :: Ingredient -> [OptionDescription]
    """  #71 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_1() -> None:  #71 (line in Coconut source)
            if _coconut.isinstance(ingredient, TestReporter) or _coconut.isinstance(ingredient, TestManager):  #71 (line in Coconut source)
                pass  #71 (line in Coconut source)
            else:  #71 (line in Coconut source)
                _coconut.match_must_be_total(ingredient)  #71 (line in Coconut source)
        if _coconut.isinstance(ingredient, TestReporter):  #76 (line in Coconut source)
            _coconut_case_options_0 = ingredient.options  #76 (line in Coconut source)
            return [Option(NumThreads), *_coconut_case_options_0]  #76 (line in Coconut source)
        if _coconut.isinstance(ingredient, TestManager):  #77 (line in Coconut source)
            _coconut_case_options_1 = ingredient.options  #77 (line in Coconut source)
            return _coconut_case_options_1  #77 (line in Coconut source)


        raise _coconut.NotImplementedError  #71 (line in Coconut source)
else:  #71 (line in Coconut source)
    @_coconut_match_params('1 ingredient', {"ingredient": 'Ingredient', "return": '_coconut.typing.Sequence[Option]'})  #71 (line in Coconut source)
    def ingredientOptions(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #71 (line in Coconut source)
        """
    ingredientOptions :: Ingredient -> [OptionDescription]
    """  #71 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #71 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #71 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #71 (line in Coconut source)
        if not _coconut_match_check_1:  #76 (line in Coconut source)
            if _coconut_match_args_len == 1:  #76 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0]  #76 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_4, TestReporter):  #76 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_temp_4 if _coconut_type(_coconut_match_temp_4) is TestReporter and _coconut.len(_coconut_match_temp_4) == 2 else _coconut_match_data_fields(_coconut_match_temp_4, TestReporter, 'TestReporter', 2)  #76 (line in Coconut source)
                    if _coconut_match_temp_5 is not None:  #76 (line in Coconut source)
                        _coconut_match_set_name_options = _coconut_match_temp_5[0]  #76 (line in Coconut source)
                        if not _coconut_match_kwargs:  #76 (line in Coconut source)
                            _coconut_match_check_1 = True  #76 (line in Coconut source)
            if _coconut_match_check_1:  #76 (line in Coconut source)
                options = _coconut_match_set_name_options  #76 (line in Coconut source)

                return [Option(NumThreads), *options]  #76 (line in Coconut source)

        if not _coconut_match_check_1:  #77 (line in Coconut source)
            if _coconut_match_args_len == 1:  #77 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[0]  #77 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_6, TestManager):  #77 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_temp_6 if _coconut_type(_coconut_match_temp_6) is TestManager and _coconut.len(_coconut_match_temp_6) == 2 else _coconut_match_data_fields(_coconut_match_temp_6, TestManager, 'TestManager', 2)  #77 (line in Coconut source)
                    if _coconut_match_temp_7 is not None:  #77 (line in Coconut source)
                        _coconut_match_set_name_options = _coconut_match_temp_7[0]  #77 (line in Coconut source)
                        if not _coconut_match_kwargs:  #77 (line in Coconut source)
                            _coconut_match_check_1 = True  #77 (line in Coconut source)
            if _coconut_match_check_1:  #77 (line in Coconut source)
                options = _coconut_match_set_name_options  #77 (line in Coconut source)

                return options  #77 (line in Coconut source)



        if _coconut_match_check_1 is False:  #71 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def ingredientOptions', _coconut_match_args, _coconut_match_kwargs)  #71 (line in Coconut source)




@_coconut_tco  #80 (line in Coconut source)
def ingredientsOptions(ingredients: _coconut.typing.Sequence[Ingredient]) -> T.List[Option]:  #80 (line in Coconut source)
    """
    ingredientsOptions :: [Ingredient] -> [OptionDescription]
    """  #83 (line in Coconut source)
    return _coconut_tail_call_of(uniqueOptionDescriptions)([  #84 (line in Coconut source)
            option  #86 (line in Coconut source)
            for ingredient in ingredients  #87 (line in Coconut source)
            for option in ingredientOptions(ingredient)])  #88 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(ingredientsOptions)  #80 (line in Coconut source)


@_coconut_tco  #93 (line in Coconut source)
def suiteOptions(ingredients: _coconut.typing.Sequence[Ingredient], tree: TestTree) -> T.List[Option]:  #93 (line in Coconut source)
    """
    suiteOptions :: [Ingredient] -> TestTree -> [OptionDescription]
    -- all the options of a test suite
    """  #97 (line in Coconut source)
    return _coconut_tail_call_of(uniqueOptionDescriptions)(  #98 (line in Coconut source)
        [*coreOptions, *ingredientsOptions(ingredients), *treeOptions(tree)])  #99 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(suiteOptions)  #93 (line in Coconut source)


if TYPE_CHECKING:  #103 (line in Coconut source)
    @_coconut_tco  #103 (line in Coconut source)
    def composeReporters(first: Ingredient, second: Ingredient) -> Ingredient:  #103 (line in Coconut source)
        """
    composeReporters :: Ingredient -> Ingredient -> Ingredient
    -- reports in both ways at once
    """  #103 (line in Coconut source)

        if _coconut.isinstance(first, TestReporter) and _coconut.isinstance(second, TestReporter):  #114 (line in Coconut source)
            options1 = first.options  #114 (line in Coconut source)
            report1 = first.report  #114 (line in Coconut source)
            options2 = second.options  #114 (line in Coconut source)
            report2 = second.report  #112 (line in Coconut source)
            return TestReporter(  #112 (line in Coconut source)
                [*options1, *options2],  #113 (line in Coconut source)
                lambda options, tree: _both(report1(options, tree), report2(options, tree)))  #114 (line in Coconut source)
        return error("Only TestReporters can be composed")  #116 (line in Coconut source)


else:  #103 (line in Coconut source)
    @_coconut_tco  #103 (line in Coconut source)
    @_coconut_match_params('2 first, second', {"first": 'Ingredient', "second": 'Ingredient', "return": 'Ingredient'})  #103 (line in Coconut source)
    def composeReporters(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #103 (line in Coconut source)
        """
    composeReporters :: Ingredient -> Ingredient -> Ingredient
    -- reports in both ways at once
    """  #103 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #103 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #103 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #103 (line in Coconut source)
        if not _coconut_match_check_2:  #109 (line in Coconut source)
            if _coconut_match_args_len == 2:  #109 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[0]  #109 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[1]  #109 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_temp_8, TestReporter)) and (_coconut.isinstance(_coconut_match_temp_9, TestReporter)):  #109 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_temp_8 if _coconut_type(_coconut_match_temp_8) is TestReporter and _coconut.len(_coconut_match_temp_8) == 2 else _coconut_match_data_fields(_coconut_match_temp_8, TestReporter, 'TestReporter', 2)  #109 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut_match_temp_9 if _coconut_type(_coconut_match_temp_9) is TestReporter and _coconut.len(_coconut_match_temp_9) == 2 else _coconut_match_data_fields(_coconut_match_temp_9, TestReporter, 'TestReporter', 2)  #109 (line in Coconut source)
                    if (_coconut_match_temp_10 is not None) and (_coconut_match_temp_11 is not None):  #109 (line in Coconut source)
                        _coconut_match_set_name_options1 = _coconut_match_temp_10[0]  #109 (line in Coconut source)
                        _coconut_match_set_name_report1 = _coconut_match_temp_10[1]  #109 (line in Coconut source)
                        _coconut_match_set_name_options2 = _coconut_match_temp_11[0]  #109 (line in Coconut source)
                        _coconut_match_set_name_report2 = _coconut_match_temp_11[1]  #109 (line in Coconut source)
                        if not _coconut_match_kwargs:  #109 (line in Coconut source)
                            _coconut_match_check_2 = True  #109 (line in Coconut source)
            if _coconut_match_check_2:  #109 (line in Coconut source)
                options1 = _coconut_match_set_name_options1  #109 (line in Coconut source)
                report1 = _coconut_match_set_name_report1  #109 (line in Coconut source)
                options2 = _coconut_match_set_name_options2  #109 (line in Coconut source)
                report2 = _coconut_match_set_name_report2  #109 (line in Coconut source)

                return TestReporter(  #112 (line in Coconut source)
                    [*options1, *options2],  #113 (line in Coconut source)
                    lambda options, tree: _both(report1(options, tree), report2(options, tree)))  #114 (line in Coconut source)

        if not _coconut_match_check_2:  #116 (line in Coconut source)
            if _coconut_match_args_len == 2:  #116 (line in Coconut source)
                if not _coconut_match_kwargs:  #116 (line in Coconut source)
                    _coconut_match_check_2 = True  #116 (line in Coconut source)
            if _coconut_match_check_2:  #116 (line in Coconut source)

                return _coconut_tail_call_of(error)("Only TestReporters can be composed")  #116 (line in Coconut source)



        if _coconut_match_check_2 is False:  #103 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def composeReporters', _coconut_match_args, _coconut_match_kwargs)  #103 (line in Coconut source)




if TYPE_CHECKING:  #119 (line in Coconut source)
    @_coconut_tco  #119 (line in Coconut source)
    def _both(first: Maybe[Reporter], second: Maybe[Reporter]) -> Maybe[Reporter]:  #119 (line in Coconut source)

        _coconut_case_fields_0 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #121 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #126 (line in Coconut source)
        if _coconut.isinstance(first, Just) and _coconut.isinstance(second, Just):  #121 (line in Coconut source)
            _coconut_case_f_0 = _coconut.data_fields_tuple(_coconut.fields_of(Just)(first))[0]  #121 (line in Coconut source)
            g = _coconut.data_fields_tuple(_coconut.fields_of(Just)(second))[0]  #121 (line in Coconut source)
            def _coconut_lambda_builder_0(_coconut_lambda_locals_0, _coconut_lambda_refs_0):  #121 (line in Coconut source)
                if TYPE_CHECKING:  #121 (line in Coconut source)
                    statuses = _coconut.typing.cast(_coconut.typing.Any, None)  #121 (line in Coconut source)
                else:  #121 (line in Coconut source)
                    try: statuses = _coconut_lambda_locals_0['statuses'] if 'statuses' in _coconut_lambda_locals_0 else _coconut_lambda_refs_0()[0]()  #121 (line in Coconut source)
                    except _coconut.NameError: pass  #121 (line in Coconut source)
                if TYPE_CHECKING:  #121 (line in Coconut source)
                    _coconut_lambda_0 = (lambda _coconut_lambda_arg_0: ([(lambda time: ((fmap)(all, concurrently(end1(time), end2(time))))) for  #123 (line in Coconut source)
                        [end1, end2] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #122 (line in Coconut source)
                else:  #121 (line in Coconut source)
                    @_coconut_match_params('1 _coconut_match_arg_0')  #121 (line in Coconut source)
                    def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #121 (line in Coconut source)
                        if TYPE_CHECKING:  #121 (line in Coconut source)
                            _coconut_match_set_name_end1 = _coconut.unmatched  #121 (line in Coconut source)
                            _coconut_match_set_name_end2 = _coconut.unmatched  #121 (line in Coconut source)
                            end1 = _coconut.unmatched  #121 (line in Coconut source)
                            end2 = _coconut.unmatched  #121 (line in Coconut source)
                        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #123 (line in Coconut source)

                        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #121 (line in Coconut source)
                        if not (_coconut_match_args_len == 1):  #121 (line in Coconut source)
                            raise _coconut_FunctionMatchError('def ((end1, end2))', _coconut_match_args, _coconut_match_kwargs)  #121 (line in Coconut source)
                        _coconut_match_temp_12 = _coconut_match_args[0]  #121 (line in Coconut source)
                        if not (((_coconut.isinstance(_coconut_match_temp_12, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_12, _coconut.list) or _coconut.isinstance(_coconut_match_temp_12, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_12, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_12) == 2)):  #121 (line in Coconut source)
                            raise _coconut_FunctionMatchError('def ((end1, end2))', _coconut_match_args, _coconut_match_kwargs)  #121 (line in Coconut source)
                        _coconut_match_set_name_end1 = _coconut_match_temp_12[0]  #121 (line in Coconut source)
                        _coconut_match_set_name_end2 = _coconut_match_temp_12[1]  #121 (line in Coconut source)
                        if _coconut_match_kwargs:  #121 (line in Coconut source)
                            raise _coconut_FunctionMatchError('def ((end1, end2))', _coconut_match_args, _coconut_match_kwargs)  #121 (line in Coconut source)
                        end1 = _coconut_match_set_name_end1  #121 (line in Coconut source)
                        end2 = _coconut_match_set_name_end2  #121 (line in Coconut source)
                        if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_12, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_12, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_12, _coconut.str_like_types)):  #121 (line in Coconut source)
                            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((end1, end2))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #121 (line in Coconut source)
                        return lambda time: ((fmap)(all, concurrently(end1(time), end2(time))))  #123 (line in Coconut source)

                return _coconut_lambda_0  #121 (line in Coconut source)
            return Just(lambda statuses:  #121 (line in Coconut source)
                ((fmap)(  #122 (line in Coconut source)
                    ((lambda _coconut_lambda_arg_0: ([(lambda time: ((fmap)(all, concurrently(end1(time), end2(time))))) for  #123 (line in Coconut source)
                [end1, end2] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_builder_0(_coconut.locals(), TYPE_CHECKING or (lambda: (lambda: statuses, )))), concurrently(_coconut_case_f_0(statuses), g(statuses)))))  #122 (line in Coconut source)
        if _coconut.isinstance(first, Just):  #126 (line in Coconut source)
            _coconut_case_f_1 = _coconut.data_fields_tuple(_coconut.fields_of(Just)(first))[0]  #126 (line in Coconut source)
            return Just(_coconut_case_f_1)  #126 (line in Coconut source)
        return second  #127 (line in Coconut source)


else:  #119 (line in Coconut source)
    @_coconut_tco  #119 (line in Coconut source)
    @_coconut_match_params('1 first, second', {"first": 'Maybe[Reporter]', "second": 'Maybe[Reporter]', "return": 'Maybe[Reporter]'})  #119 (line in Coconut source)
    def _both(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #119 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #119 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #119 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #119 (line in Coconut source)
        if not TYPE_CHECKING:  #119 (line in Coconut source)
            _coconut_match_temp_13 = _coconut_sentinel  #119 (line in Coconut source)
        if not _coconut_match_check_3:  #121 (line in Coconut source)
            if not TYPE_CHECKING:  #121 (line in Coconut source)
                _coconut_case_fact_0 = (_coconut.isinstance(_coconut_match_args[0], Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just))) if _coconut_match_args_len == 2 else False  #121 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0:  #121 (line in Coconut source)
                if _coconut_match_args_len == 2:  #121 (line in Coconut source)
                    _coconut_match_temp_14 = _coconut_match_args[0]  #121 (line in Coconut source)
                    _coconut_match_temp_15 = _coconut_match_args[1]  #121 (line in Coconut source)
                    if ((not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_14, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)))) and (_coconut.isinstance(_coconut_match_temp_15, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just))):  #121 (line in Coconut source)
                        _coconut_match_temp_13 = _coconut_match_fields(_coconut_match_temp_14, Just, 'Just', 1)  # type: _coconut_matched_fields  #121 (line in Coconut source)
                        _coconut_match_temp_16 = _coconut_match_fields(_coconut_match_temp_15, Just, 'Just', 1)  # type: _coconut_matched_fields  #121 (line in Coconut source)
                        if (_coconut_match_temp_13 is not None) and (_coconut_match_temp_16 is not None):  #121 (line in Coconut source)
                            _coconut_match_set_name_f = _coconut_match_temp_13[0]  #121 (line in Coconut source)
                            _coconut_match_set_name_g = _coconut_match_temp_16[0]  #121 (line in Coconut source)
                            if not _coconut_match_kwargs:  #121 (line in Coconut source)
                                _coconut_match_check_3 = True  #121 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_13 is None:  #121 (line in Coconut source)
                            _coconut_match_check_3 = None  #121 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_14, Just, 'Just', 1, ())  #121 (line in Coconut source)
                if _coconut_match_check_3:  #121 (line in Coconut source)
                    f = _coconut_match_set_name_f  #121 (line in Coconut source)
                    g = _coconut_match_set_name_g  #121 (line in Coconut source)

                    def _coconut_lambda_builder_0(_coconut_lambda_locals_0, _coconut_lambda_refs_0):  #121 (line in Coconut source)
                        if TYPE_CHECKING:  #121 (line in Coconut source)
                            statuses = _coconut.typing.cast(_coconut.typing.Any, None)  #121 (line in Coconut source)
                        else:  #121 (line in Coconut source)
                            try: statuses = _coconut_lambda_locals_0['statuses'] if 'statuses' in _coconut_lambda_locals_0 else _coconut_lambda_refs_0()[0]()  #121 (line in Coconut source)
                            except _coconut.NameError: pass  #121 (line in Coconut source)
                        if TYPE_CHECKING:  #121 (line in Coconut source)
                            _coconut_lambda_0 = (lambda _coconut_lambda_arg_0: ([(lambda time: ((fmap)(all, concurrently(end1(time), end2(time))))) for  #123 (line in Coconut source)
                                [end1, end2] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #122 (line in Coconut source)
                        else:  #121 (line in Coconut source)
                            @_coconut_match_params('1 _coconut_match_arg_0')  #121 (line in Coconut source)
                            def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #121 (line in Coconut source)
                                if TYPE_CHECKING:  #121 (line in Coconut source)
                                    _coconut_match_set_name_end1 = _coconut.unmatched  #121 (line in Coconut source)
                                    _coconut_match_set_name_end2 = _coconut.unmatched  #121 (line in Coconut source)
                                    end1 = _coconut.unmatched  #121 (line in Coconut source)
                                    end2 = _coconut.unmatched  #121 (line in Coconut source)
                                _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #123 (line in Coconut source)

                                _coconut_match_args_len = _coconut.len(_coconut_match_args)  #121 (line in Coconut source)
                                if not (_coconut_match_args_len == 1):  #121 (line in Coconut source)
                                    raise _coconut_FunctionMatchError('def ((end1, end2))', _coconut_match_args, _coconut_match_kwargs)  #121 (line in Coconut source)
                                _coconut_match_temp_12 = _coconut_match_args[0]  #121 (line in Coconut source)
                                if not (((_coconut.isinstance(_coconut_match_temp_12, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_12, _coconut.list) or _coconut.isinstance(_coconut_match_temp_12, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_12, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_12) == 2)):  #121 (line in Coconut source)
                                    raise _coconut_FunctionMatchError('def ((end1, end2))', _coconut_match_args, _coconut_match_kwargs)  #121 (line in Coconut source)
                                _coconut_match_set_name_end1 = _coconut_match_temp_12[0]  #121 (line in Coconut source)
                                _coconut_match_set_name_end2 = _coconut_match_temp_12[1]  #121 (line in Coconut source)
                                if _coconut_match_kwargs:  #121 (line in Coconut source)
                                    raise _coconut_FunctionMatchError('def ((end1, end2))', _coconut_match_args, _coconut_match_kwargs)  #121 (line in Coconut source)
                                end1 = _coconut_match_set_name_end1  #121 (line in Coconut source)
                                end2 = _coconut_match_set_name_end2  #121 (line in Coconut source)
                                if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_12, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_12, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_12, _coconut.str_like_types)):  #121 (line in Coconut source)
                                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((end1, end2))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #121 (line in Coconut source)
                                return lambda time: ((fmap)(all, concurrently(end1(time), end2(time))))  #123 (line in Coconut source)

                        return _coconut_lambda_0  #121 (line in Coconut source)
                    return _coconut_tail_call_of(Just)(lambda statuses:  #121 (line in Coconut source)
                        ((fmap)(  #122 (line in Coconut source)
                            ((lambda _coconut_lambda_arg_0: ([(lambda time: ((fmap)(all, concurrently(end1(time), end2(time))))) for  #123 (line in Coconut source)
                        [end1, end2] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_builder_0(_coconut.locals(), TYPE_CHECKING or (lambda: (lambda: statuses, )))), concurrently(f(statuses), g(statuses)))))  #122 (line in Coconut source)

        if not _coconut_match_check_3:  #126 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0:  #126 (line in Coconut source)
                if _coconut_match_args_len == 2:  #126 (line in Coconut source)
                    _coconut_match_temp_17 = _coconut_match_args[0]  #126 (line in Coconut source)
                    if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_17, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just))):  #126 (line in Coconut source)
                        _coconut_match_temp_18 = _coconut_match_fields(_coconut_match_temp_17, Just, 'Just', 1) if TYPE_CHECKING or _coconut_match_temp_13 is not _coconut_match_temp_17 else _coconut_match_temp_17  # type: _coconut_matched_fields  #126 (line in Coconut source)
                        if _coconut_match_temp_18 is not None:  #126 (line in Coconut source)
                            _coconut_match_set_name_f = _coconut_match_temp_18[0]  #126 (line in Coconut source)
                            if not _coconut_match_kwargs:  #126 (line in Coconut source)
                                _coconut_match_check_3 = True  #126 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_18 is None:  #126 (line in Coconut source)
                            _coconut_match_check_3 = None  #126 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_17, Just, 'Just', 1, ())  #126 (line in Coconut source)
                if _coconut_match_check_3:  #126 (line in Coconut source)
                    f = _coconut_match_set_name_f  #126 (line in Coconut source)

                    return _coconut_tail_call_of(Just)(f)  #126 (line in Coconut source)

        if not _coconut_match_check_3:  #127 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("second" in _coconut_match_kwargs)):  #127 (line in Coconut source)
                _coconut_match_temp_19 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("second")  #127 (line in Coconut source)
                _coconut_match_set_name_second = _coconut_match_temp_19  #127 (line in Coconut source)
                if not _coconut_match_kwargs:  #127 (line in Coconut source)
                    _coconut_match_check_3 = True  #127 (line in Coconut source)
            if _coconut_match_check_3:  #127 (line in Coconut source)
                second = _coconut_match_set_name_second  #127 (line in Coconut source)

                return second  #127 (line in Coconut source)



        if not _coconut_match_check_3:  #119 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _both', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_3 is None and _coconut_match_left_out_0)  #119 (line in Coconut source)




__all__ = [  #130 (line in Coconut source)
    "Ingredient",  #131 (line in Coconut source)
    "TestReporter",  #132 (line in Coconut source)
    "TestManager",  #133 (line in Coconut source)
    "tryIngredients",  #134 (line in Coconut source)
    "ingredientOptions",  #135 (line in Coconut source)
    "ingredientsOptions",  #136 (line in Coconut source)
    "suiteOptions",  #137 (line in Coconut source)
    "composeReporters"]  #138 (line in Coconut source)
