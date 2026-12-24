#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x6d4fe9d8

# Compiled with Coconut version 3.4.0-post_dev38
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
    _coconut_header_info = ('3.4.0-post_dev38', '39', True)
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
            _coconut_module_name = _coconut_os.path.splitext(_coconut_os.path.basename(_coconut_file_dir))[0]
            if _coconut_module_name and _coconut_module_name[0].isalpha() and all(c.isalpha() or c.isdigit() for c in _coconut_module_name) and _coconut_os.path.exists(_coconut_os.path.join(_coconut_file_dir, "__init__.py")):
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
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_SupportsLt, _coconut_SupportsLe, _coconut_SupportsGt, _coconut_SupportsGe, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_matched_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias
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
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #6 (line in Coconut source)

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
_coconut.class_named(_coconut_py_str('Ingredient'))(_coconut_union_Ingredient)  #25 (line in Coconut source)
class TestReporter(_coconut_union_Ingredient, _coconut.typing.NamedTuple("TestReporter", [("options", '_coconut.typing.Sequence[Option]'), ("report", '_coconut.typing.Callable[[OptionSet, TestTree], Maybe[Reporter]]')]), _coconut.union_variant):  #34 (line in Coconut source)
    __slots__ = ()  #34 (line in Coconut source)
    _coconut_is_data = True  #34 (line in Coconut source)
    __match_args__ = ('options', 'report')  #34 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #34 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #34 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #34 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #34 (line in Coconut source)
    def __eq__(self, other):  #34 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #34 (line in Coconut source)
    def __hash__(self):  #34 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #34 (line in Coconut source)
    if not TYPE_CHECKING:  #34 (line in Coconut source)
        options: _coconut.typing.Sequence[Option]  #34 (line in Coconut source)
        report: _coconut.typing.Callable[[OptionSet, TestTree], Maybe[Reporter]]  #34 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #34 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #34 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #34 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #34 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #34 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (options, report,) = _coconut.data_field_getters(2)  #34 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #34 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('options', 'report'))  #34 (line in Coconut source)
class TestManager(_coconut_union_Ingredient, _coconut.typing.NamedTuple("TestManager", [("options", '_coconut.typing.Sequence[Option]'), ("manage", '_coconut.typing.Callable[[OptionSet, TestTree], Maybe[IO[bool]]]')]), _coconut.union_variant):  #38 (line in Coconut source)
    __slots__ = ()  #38 (line in Coconut source)
    _coconut_is_data = True  #38 (line in Coconut source)
    __match_args__ = ('options', 'manage')  #38 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #38 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #38 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #38 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #38 (line in Coconut source)
    def __eq__(self, other):  #38 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #38 (line in Coconut source)
    def __hash__(self):  #38 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #38 (line in Coconut source)
    if not TYPE_CHECKING:  #38 (line in Coconut source)
        options: _coconut.typing.Sequence[Option]  #38 (line in Coconut source)
        manage: _coconut.typing.Callable[[OptionSet, TestTree], Maybe[IO[bool]]]  #38 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #38 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #38 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #38 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #38 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #38 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (options, manage,) = _coconut.data_field_getters(2)  #38 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #38 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('options', 'manage'))  #38 (line in Coconut source)


if TYPE_CHECKING:  #25 (line in Coconut source)
    Ingredient = TestReporter | TestManager  #25 (line in Coconut source)
else:  #25 (line in Coconut source)
    _coconut_union_Ingredient.__union_variants__ = (TestReporter, TestManager)  #25 (line in Coconut source)
    _coconut_union_Ingredient.__union__ = _coconut_union_Ingredient  #25 (line in Coconut source)
    Ingredient = _coconut_union_Ingredient  #25 (line in Coconut source)

if TYPE_CHECKING:  #41 (line in Coconut source)
    @_coconut_tco  #41 (line in Coconut source)
    def _try_ingredient(options: OptionSet, tree: TestTree, ingredient: Ingredient) -> Maybe[IO[bool]]:  #41 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #41 (line in Coconut source)
            if _coconut.isinstance(ingredient, TestReporter) or _coconut.isinstance(ingredient, TestManager):  #41 (line in Coconut source)
                pass  #41 (line in Coconut source)
            else:  #41 (line in Coconut source)
                _coconut.match_must_be_total(ingredient)  #41 (line in Coconut source)
        if _coconut.isinstance(ingredient, TestReporter):  #43 (line in Coconut source)
            report = ingredient.report  #43 (line in Coconut source)
            return (fmap)(  #43 (line in Coconut source)
                _coconut_partial(launchTestTree, options, tree),  #44 (line in Coconut source)
                report(options, tree))  #43 (line in Coconut source)
        if _coconut.isinstance(ingredient, TestManager):  #46 (line in Coconut source)
            manage = ingredient.manage  #46 (line in Coconut source)
            return manage(options, tree)  #46 (line in Coconut source)


        raise _coconut.NotImplementedError  #41 (line in Coconut source)
else:  #41 (line in Coconut source)
    @_coconut_tco  #41 (line in Coconut source)
    @_coconut_match_params('3 options, tree, ingredient', {"options": 'OptionSet', "tree": 'TestTree', "ingredient": 'Ingredient', "return": 'Maybe[IO[bool]]'})  #42 (line in Coconut source)
    def _try_ingredient(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #41 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #41 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #41 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #41 (line in Coconut source)
        if not _coconut_match_check_0:  #43 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("options" not in _coconut_match_kwargs) and ("tree" not in _coconut_match_kwargs):  #43 (line in Coconut source)
                _coconut_match_set_name_options = _coconut_match_args[0]  #43 (line in Coconut source)
                _coconut_match_set_name_tree = _coconut_match_args[1]  #43 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[2]  #43 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, TestReporter):  #43 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_temp_0 if _coconut_type(_coconut_match_temp_0) is TestReporter and _coconut.len(_coconut_match_temp_0) == 2 else _coconut_match_data_fields(_coconut_match_temp_0, TestReporter, 'TestReporter', 2)  #43 (line in Coconut source)
                    if _coconut_match_temp_1 is not None:  #43 (line in Coconut source)
                        _coconut_match_set_name_report = _coconut_match_temp_1[1]  #43 (line in Coconut source)
                        if not _coconut_match_kwargs:  #43 (line in Coconut source)
                            _coconut_match_check_0 = True  #43 (line in Coconut source)
            if _coconut_match_check_0:  #43 (line in Coconut source)
                options = _coconut_match_set_name_options  #43 (line in Coconut source)
                tree = _coconut_match_set_name_tree  #43 (line in Coconut source)
                report = _coconut_match_set_name_report  #43 (line in Coconut source)

                return _coconut_tail_call_of((fmap))(  #43 (line in Coconut source)
                    _coconut_partial(launchTestTree, options, tree),  #44 (line in Coconut source)
                    report(  #43 (line in Coconut source)
                    options, tree))  #44 (line in Coconut source)

        if not _coconut_match_check_0:  #46 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("options" not in _coconut_match_kwargs) and ("tree" not in _coconut_match_kwargs):  #46 (line in Coconut source)
                _coconut_match_set_name_options = _coconut_match_args[0]  #46 (line in Coconut source)
                _coconut_match_set_name_tree = _coconut_match_args[1]  #46 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[2]  #46 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_2, TestManager):  #46 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_temp_2 if _coconut_type(_coconut_match_temp_2) is TestManager and _coconut.len(_coconut_match_temp_2) == 2 else _coconut_match_data_fields(_coconut_match_temp_2, TestManager, 'TestManager', 2)  #46 (line in Coconut source)
                    if _coconut_match_temp_3 is not None:  #46 (line in Coconut source)
                        _coconut_match_set_name_manage = _coconut_match_temp_3[1]  #46 (line in Coconut source)
                        if not _coconut_match_kwargs:  #46 (line in Coconut source)
                            _coconut_match_check_0 = True  #46 (line in Coconut source)
            if _coconut_match_check_0:  #46 (line in Coconut source)
                options = _coconut_match_set_name_options  #46 (line in Coconut source)
                tree = _coconut_match_set_name_tree  #46 (line in Coconut source)
                manage = _coconut_match_set_name_manage  #46 (line in Coconut source)

                return _coconut_tail_call_of(manage)(options, tree)  #46 (line in Coconut source)



        if _coconut_match_check_0 is False:  #41 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _try_ingredient:', _coconut_match_args, _coconut_match_kwargs)  #41 (line in Coconut source)




def tryIngredients(  #49 (line in Coconut source)
    ingredients: _coconut.typing.Sequence[Ingredient],  #50 (line in Coconut source)
    options: OptionSet,  #51 (line in Coconut source)
    tree: TestTree  #52 (line in Coconut source)
    ) -> Maybe[IO[bool]]:  #53 (line in Coconut source)
    """
    tryIngredients :: [Ingredient] -> OptionSet -> TestTree -> Maybe (IO Bool)
    -- runs the first ingredient that agrees to
    """  #57 (line in Coconut source)
    _coconut_where_top_0, _coconut_where_inside_0 = applyTopLevelPlusTestOptions(options, tree)  #59 (line in Coconut source)


    return next((Just(io) for ingredient in ingredients for io in _try_ingredient(_coconut_where_top_0, _coconut_where_inside_0, ingredient)), nothing)  #58 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(tryIngredients)  #49 (line in Coconut source)


if TYPE_CHECKING:  #62 (line in Coconut source)
    def ingredientOptions(ingredient: Ingredient) -> _coconut.typing.Sequence[Option]:  #62 (line in Coconut source)
        """
    ingredientOptions :: Ingredient -> [OptionDescription]
    """  #62 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_1() -> None:  #62 (line in Coconut source)
            if _coconut.isinstance(ingredient, TestReporter) or _coconut.isinstance(ingredient, TestManager):  #62 (line in Coconut source)
                pass  #62 (line in Coconut source)
            else:  #62 (line in Coconut source)
                _coconut.match_must_be_total(ingredient)  #62 (line in Coconut source)
        if _coconut.isinstance(ingredient, TestReporter):  #67 (line in Coconut source)
            _coconut_case_options_0 = ingredient.options  #67 (line in Coconut source)
            return [Option(NumThreads), *_coconut_case_options_0]  #67 (line in Coconut source)
        if _coconut.isinstance(ingredient, TestManager):  #68 (line in Coconut source)
            _coconut_case_options_1 = ingredient.options  #68 (line in Coconut source)
            return _coconut_case_options_1  #68 (line in Coconut source)


        raise _coconut.NotImplementedError  #62 (line in Coconut source)
else:  #62 (line in Coconut source)
    @_coconut_match_params('1 ingredient', {"ingredient": 'Ingredient', "return": '_coconut.typing.Sequence[Option]'})  #62 (line in Coconut source)
    def ingredientOptions(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #62 (line in Coconut source)
        """
    ingredientOptions :: Ingredient -> [OptionDescription]
    """  #62 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #62 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #62 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #62 (line in Coconut source)
        if not _coconut_match_check_1:  #67 (line in Coconut source)
            if _coconut_match_args_len == 1:  #67 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0]  #67 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_4, TestReporter):  #67 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_temp_4 if _coconut_type(_coconut_match_temp_4) is TestReporter and _coconut.len(_coconut_match_temp_4) == 2 else _coconut_match_data_fields(_coconut_match_temp_4, TestReporter, 'TestReporter', 2)  #67 (line in Coconut source)
                    if _coconut_match_temp_5 is not None:  #67 (line in Coconut source)
                        _coconut_match_set_name_options = _coconut_match_temp_5[0]  #67 (line in Coconut source)
                        if not _coconut_match_kwargs:  #67 (line in Coconut source)
                            _coconut_match_check_1 = True  #67 (line in Coconut source)
            if _coconut_match_check_1:  #67 (line in Coconut source)
                options = _coconut_match_set_name_options  #67 (line in Coconut source)

                return [Option(NumThreads), *options]  #67 (line in Coconut source)

        if not _coconut_match_check_1:  #68 (line in Coconut source)
            if _coconut_match_args_len == 1:  #68 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[0]  #68 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_6, TestManager):  #68 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_temp_6 if _coconut_type(_coconut_match_temp_6) is TestManager and _coconut.len(_coconut_match_temp_6) == 2 else _coconut_match_data_fields(_coconut_match_temp_6, TestManager, 'TestManager', 2)  #68 (line in Coconut source)
                    if _coconut_match_temp_7 is not None:  #68 (line in Coconut source)
                        _coconut_match_set_name_options = _coconut_match_temp_7[0]  #68 (line in Coconut source)
                        if not _coconut_match_kwargs:  #68 (line in Coconut source)
                            _coconut_match_check_1 = True  #68 (line in Coconut source)
            if _coconut_match_check_1:  #68 (line in Coconut source)
                options = _coconut_match_set_name_options  #68 (line in Coconut source)

                return options  #68 (line in Coconut source)



        if _coconut_match_check_1 is False:  #62 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def ingredientOptions:', _coconut_match_args, _coconut_match_kwargs)  #62 (line in Coconut source)




@_coconut_tco  #71 (line in Coconut source)
def ingredientsOptions(ingredients: _coconut.typing.Sequence[Ingredient]) -> T.List[Option]:  #71 (line in Coconut source)
    """
    ingredientsOptions :: [Ingredient] -> [OptionDescription]
    """  #74 (line in Coconut source)
    return _coconut_tail_call_of(uniqueOptionDescriptions)([  #75 (line in Coconut source)
            option  #77 (line in Coconut source)
            for ingredient in ingredients  #78 (line in Coconut source)
            for option in ingredientOptions(ingredient)])  #79 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(ingredientsOptions)  #71 (line in Coconut source)


@_coconut_tco  #84 (line in Coconut source)
def suiteOptions(ingredients: _coconut.typing.Sequence[Ingredient], tree: TestTree) -> T.List[Option]:  #84 (line in Coconut source)
    """
    suiteOptions :: [Ingredient] -> TestTree -> [OptionDescription]
    -- all the options of a test suite
    """  #88 (line in Coconut source)
    return _coconut_tail_call_of(uniqueOptionDescriptions)(  #89 (line in Coconut source)
        [*coreOptions, *ingredientsOptions(ingredients), *treeOptions(tree)])  #90 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(suiteOptions)  #84 (line in Coconut source)


if TYPE_CHECKING:  #94 (line in Coconut source)
    @_coconut_tco  #94 (line in Coconut source)
    def composeReporters(first: Ingredient, second: Ingredient) -> Ingredient:  #94 (line in Coconut source)
        """
    composeReporters :: Ingredient -> Ingredient -> Ingredient
    -- reports in both ways at once
    """  #94 (line in Coconut source)

        if _coconut.isinstance(first, TestReporter) and _coconut.isinstance(second, TestReporter):  #100 (line in Coconut source)
            options1 = first.options  #102 (line in Coconut source)
            report1 = first.report  #102 (line in Coconut source)
            options2 = second.options  #102 (line in Coconut source)
            report2 = second.report  #100 (line in Coconut source)
            return TestReporter(  #100 (line in Coconut source)
                [*options1, *options2],  #101 (line in Coconut source)
                lambda options, tree: _both(report1(options, tree), report2(options, tree)))  #102 (line in Coconut source)
        return error("Only TestReporters can be composed")  #104 (line in Coconut source)


else:  #94 (line in Coconut source)
    @_coconut_tco  #94 (line in Coconut source)
    @_coconut_match_params('2 first, second', {"first": 'Ingredient', "second": 'Ingredient', "return": 'Ingredient'})  #98 (line in Coconut source)
    def composeReporters(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #94 (line in Coconut source)
        """
    composeReporters :: Ingredient -> Ingredient -> Ingredient
    -- reports in both ways at once
    """  #94 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #94 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #94 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #94 (line in Coconut source)
        if not _coconut_match_check_2:  #100 (line in Coconut source)
            if _coconut_match_args_len == 2:  #100 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[0]  #100 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[1]  #100 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_temp_8, TestReporter)) and (_coconut.isinstance(_coconut_match_temp_9, TestReporter)):  #100 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_temp_8 if _coconut_type(_coconut_match_temp_8) is TestReporter and _coconut.len(_coconut_match_temp_8) == 2 else _coconut_match_data_fields(_coconut_match_temp_8, TestReporter, 'TestReporter', 2)  #100 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut_match_temp_9 if _coconut_type(_coconut_match_temp_9) is TestReporter and _coconut.len(_coconut_match_temp_9) == 2 else _coconut_match_data_fields(_coconut_match_temp_9, TestReporter, 'TestReporter', 2)  #100 (line in Coconut source)
                    if (_coconut_match_temp_10 is not None) and (_coconut_match_temp_11 is not None):  #100 (line in Coconut source)
                        _coconut_match_set_name_options1 = _coconut_match_temp_10[0]  #100 (line in Coconut source)
                        _coconut_match_set_name_report1 = _coconut_match_temp_10[1]  #100 (line in Coconut source)
                        _coconut_match_set_name_options2 = _coconut_match_temp_11[0]  #100 (line in Coconut source)
                        _coconut_match_set_name_report2 = _coconut_match_temp_11[1]  #100 (line in Coconut source)
                        if not _coconut_match_kwargs:  #100 (line in Coconut source)
                            _coconut_match_check_2 = True  #100 (line in Coconut source)
            if _coconut_match_check_2:  #100 (line in Coconut source)
                options1 = _coconut_match_set_name_options1  #100 (line in Coconut source)
                report1 = _coconut_match_set_name_report1  #100 (line in Coconut source)
                options2 = _coconut_match_set_name_options2  #100 (line in Coconut source)
                report2 = _coconut_match_set_name_report2  #100 (line in Coconut source)

                return TestReporter(  #100 (line in Coconut source)
                    [*options1, *options2],  #101 (line in Coconut source)
                    lambda options, tree: _both(report1(options, tree), report2(options, tree)))  #102 (line in Coconut source)

        if not _coconut_match_check_2:  #104 (line in Coconut source)
            if _coconut_match_args_len == 2:  #104 (line in Coconut source)
                if not _coconut_match_kwargs:  #104 (line in Coconut source)
                    _coconut_match_check_2 = True  #104 (line in Coconut source)
            if _coconut_match_check_2:  #104 (line in Coconut source)

                return _coconut_tail_call_of(error)("Only TestReporters can be composed")  #104 (line in Coconut source)



        if _coconut_match_check_2 is False:  #94 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def composeReporters:', _coconut_match_args, _coconut_match_kwargs)  #94 (line in Coconut source)




if TYPE_CHECKING:  #107 (line in Coconut source)
    @_coconut_tco  #107 (line in Coconut source)
    def _both(first: Maybe[Reporter], second: Maybe[Reporter]) -> Maybe[Reporter]:  #107 (line in Coconut source)

        _coconut_case_fields_0 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #109 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #114 (line in Coconut source)
        if _coconut.isinstance(first, Just) and _coconut.isinstance(second, Just):  #109 (line in Coconut source)
            _coconut_case_f_0 = _coconut.fields_of(Just)(first)[0]  #109 (line in Coconut source)
            g = _coconut.fields_of(Just)(second)[0]  #109 (line in Coconut source)
            def _coconut_lambda_builder_0(_coconut_lambda_locals_0, _coconut_lambda_refs_0):  #114 (line in Coconut source)
                if TYPE_CHECKING:  #114 (line in Coconut source)
                    statuses = _coconut.typing.cast(_coconut.typing.Any, None)  #114 (line in Coconut source)
                else:  #114 (line in Coconut source)
                    try: statuses = _coconut_lambda_locals_0['statuses'] if 'statuses' in _coconut_lambda_locals_0 else _coconut_lambda_refs_0()[0]()  #114 (line in Coconut source)
                    except _coconut.NameError: pass  #114 (line in Coconut source)
                if TYPE_CHECKING:  #114 (line in Coconut source)
                    _coconut_lambda_0 = (lambda _coconut_lambda_arg_0: ([(lambda time: ((fmap)(all, concurrently(end1(time), end2(time))))) for [end1, end2] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #114 (line in Coconut source)
                else:  #114 (line in Coconut source)
                    @_coconut_match_params('1 _coconut_match_arg_0')  #114 (line in Coconut source)
                    def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #114 (line in Coconut source)
                        _coconut_match_check_3 = False  #114 (line in Coconut source)
                        if TYPE_CHECKING:  #114 (line in Coconut source)
                            _coconut_match_set_name_end1 = _coconut_sentinel  #114 (line in Coconut source)
                            _coconut_match_set_name_end2 = _coconut_sentinel  #114 (line in Coconut source)
                            end1 = _coconut_sentinel  #114 (line in Coconut source)
                            end2 = _coconut_sentinel  #114 (line in Coconut source)
                        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #114 (line in Coconut source)

                        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #114 (line in Coconut source)
                        if _coconut_match_args_len == 1:  #114 (line in Coconut source)
                            _coconut_match_temp_12 = _coconut_match_args[0]  #114 (line in Coconut source)
                            if ((_coconut.isinstance(_coconut_match_temp_12, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_12, _coconut.list) or _coconut.isinstance(_coconut_match_temp_12, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_12) == 2):  #114 (line in Coconut source)
                                _coconut_match_set_name_end1 = _coconut_match_temp_12[0]  #114 (line in Coconut source)
                                _coconut_match_set_name_end2 = _coconut_match_temp_12[1]  #114 (line in Coconut source)
                                if not _coconut_match_kwargs:  #114 (line in Coconut source)
                                    _coconut_match_check_3 = True  #114 (line in Coconut source)
                        if _coconut_match_check_3:  #114 (line in Coconut source)
                            end1 = _coconut_match_set_name_end1  #114 (line in Coconut source)
                            end2 = _coconut_match_set_name_end2  #114 (line in Coconut source)
                        if _coconut_match_check_3 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_12, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_12, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_12, _coconut.str_like_types)):  #114 (line in Coconut source)
                            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'concurrently(f(statuses), g(statuses)) |> fmap$(def ((end1, end2)) => time => (\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #114 (line in Coconut source)
                        if _coconut_match_check_3 is False:  #114 (line in Coconut source)
                            raise _coconut_FunctionMatchError('concurrently(f(statuses), g(statuses)) |> fmap$(def ((end1, end2)) => time => (', _coconut_match_args, _coconut_match_kwargs)  #114 (line in Coconut source)
                        return lambda time: ((fmap)(all, concurrently(end1(time), end2(time))))  #114 (line in Coconut source)

                return _coconut_lambda_0  #114 (line in Coconut source)
            return Just(lambda statuses:  #109 (line in Coconut source)
                ((fmap)(  #110 (line in Coconut source)
                    ((lambda _coconut_lambda_arg_0: ([(lambda time: ((fmap)(all, concurrently(end1(time), end2(time))))) for  #111 (line in Coconut source)
                [end1, end2] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_builder_0(_coconut.locals(), TYPE_CHECKING or (lambda: (lambda: statuses, )))), concurrently(_coconut_case_f_0(statuses), g(statuses)))))  #110 (line in Coconut source)
        if _coconut.isinstance(first, Just):  #114 (line in Coconut source)
            _coconut_case_f_1 = _coconut.fields_of(Just)(first)[0]  #114 (line in Coconut source)
            return Just(_coconut_case_f_1)  #114 (line in Coconut source)
        return second  #115 (line in Coconut source)


else:  #107 (line in Coconut source)
    @_coconut_tco  #107 (line in Coconut source)
    @_coconut_match_params('1 first, second', {"first": 'Maybe[Reporter]', "second": 'Maybe[Reporter]', "return": 'Maybe[Reporter]'})  #108 (line in Coconut source)
    def _both(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #107 (line in Coconut source)

        _coconut_match_check_4 = False  # type: _coconut.bool  #107 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #107 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #107 (line in Coconut source)
        if not _coconut_match_check_4:  #109 (line in Coconut source)
            if _coconut_match_args_len == 2:  #109 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[0]  #109 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_args[1]  #109 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_temp_13, Just)) and (_coconut.isinstance(_coconut_match_temp_14, Just)):  #109 (line in Coconut source)
                    _coconut_match_temp_15 = _coconut_match_fields(_coconut_match_temp_13, Just, 'Just', 1)  # type: _coconut_matched_fields  #109 (line in Coconut source)
                    _coconut_match_temp_16 = _coconut_match_fields(_coconut_match_temp_14, Just, 'Just', 1)  # type: _coconut_matched_fields  #109 (line in Coconut source)
                    if (_coconut_match_temp_15 is not None) and (_coconut_match_temp_16 is not None):  #109 (line in Coconut source)
                        _coconut_match_set_name_f = _coconut_match_temp_15[0]  #109 (line in Coconut source)
                        _coconut_match_set_name_g = _coconut_match_temp_16[0]  #109 (line in Coconut source)
                        if not _coconut_match_kwargs:  #109 (line in Coconut source)
                            _coconut_match_check_4 = True  #109 (line in Coconut source)
            if _coconut_match_check_4:  #109 (line in Coconut source)
                f = _coconut_match_set_name_f  #109 (line in Coconut source)
                g = _coconut_match_set_name_g  #109 (line in Coconut source)

                def _coconut_lambda_builder_0(_coconut_lambda_locals_0, _coconut_lambda_refs_0):  #114 (line in Coconut source)
                    if TYPE_CHECKING:  #114 (line in Coconut source)
                        statuses = _coconut.typing.cast(_coconut.typing.Any, None)  #114 (line in Coconut source)
                    else:  #114 (line in Coconut source)
                        try: statuses = _coconut_lambda_locals_0['statuses'] if 'statuses' in _coconut_lambda_locals_0 else _coconut_lambda_refs_0()[0]()  #114 (line in Coconut source)
                        except _coconut.NameError: pass  #114 (line in Coconut source)
                    if TYPE_CHECKING:  #114 (line in Coconut source)
                        _coconut_lambda_0 = (lambda _coconut_lambda_arg_0: ([(lambda time: ((fmap)(all, concurrently(end1(time), end2(time))))) for [end1, end2] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #114 (line in Coconut source)
                    else:  #114 (line in Coconut source)
                        @_coconut_match_params('1 _coconut_match_arg_0')  #114 (line in Coconut source)
                        def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #114 (line in Coconut source)
                            _coconut_match_check_3 = False  #114 (line in Coconut source)
                            if TYPE_CHECKING:  #114 (line in Coconut source)
                                _coconut_match_set_name_end1 = _coconut_sentinel  #114 (line in Coconut source)
                                _coconut_match_set_name_end2 = _coconut_sentinel  #114 (line in Coconut source)
                                end1 = _coconut_sentinel  #114 (line in Coconut source)
                                end2 = _coconut_sentinel  #114 (line in Coconut source)
                            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #114 (line in Coconut source)

                            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #114 (line in Coconut source)
                            if _coconut_match_args_len == 1:  #114 (line in Coconut source)
                                _coconut_match_temp_12 = _coconut_match_args[0]  #114 (line in Coconut source)
                                if ((_coconut.isinstance(_coconut_match_temp_12, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_12, _coconut.list) or _coconut.isinstance(_coconut_match_temp_12, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_12) == 2):  #114 (line in Coconut source)
                                    _coconut_match_set_name_end1 = _coconut_match_temp_12[0]  #114 (line in Coconut source)
                                    _coconut_match_set_name_end2 = _coconut_match_temp_12[1]  #114 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #114 (line in Coconut source)
                                        _coconut_match_check_3 = True  #114 (line in Coconut source)
                            if _coconut_match_check_3:  #114 (line in Coconut source)
                                end1 = _coconut_match_set_name_end1  #114 (line in Coconut source)
                                end2 = _coconut_match_set_name_end2  #114 (line in Coconut source)
                            if _coconut_match_check_3 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_12, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_12, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_12, _coconut.str_like_types)):  #114 (line in Coconut source)
                                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'concurrently(f(statuses), g(statuses)) |> fmap$(def ((end1, end2)) => time => (\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #114 (line in Coconut source)
                            if _coconut_match_check_3 is False:  #114 (line in Coconut source)
                                raise _coconut_FunctionMatchError('concurrently(f(statuses), g(statuses)) |> fmap$(def ((end1, end2)) => time => (', _coconut_match_args, _coconut_match_kwargs)  #114 (line in Coconut source)
                            return lambda time: ((fmap)(all, concurrently(end1(time), end2(time))))  #114 (line in Coconut source)

                    return _coconut_lambda_0  #114 (line in Coconut source)
                return _coconut_tail_call_of(Just)(lambda statuses:  #109 (line in Coconut source)
                    ((fmap)(  #110 (line in Coconut source)
                        ((lambda _coconut_lambda_arg_0: ([(lambda time: ((fmap)(all, concurrently(end1(time), end2(time))))) for  #111 (line in Coconut source)
                    [end1, end2] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_builder_0(_coconut.locals(), TYPE_CHECKING or (lambda: (lambda: statuses, )))), concurrently(f(statuses), g(statuses)))))  #110 (line in Coconut source)

        if not _coconut_match_check_4:  #114 (line in Coconut source)
            if _coconut_match_args_len == 2:  #114 (line in Coconut source)
                _coconut_match_temp_17 = _coconut_match_args[0]  #114 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_17, Just):  #114 (line in Coconut source)
                    _coconut_match_temp_18 = _coconut_match_fields(_coconut_match_temp_17, Just, 'Just', 1)  # type: _coconut_matched_fields  #114 (line in Coconut source)
                    if _coconut_match_temp_18 is not None:  #114 (line in Coconut source)
                        _coconut_match_set_name_f = _coconut_match_temp_18[0]  #114 (line in Coconut source)
                        if not _coconut_match_kwargs:  #114 (line in Coconut source)
                            _coconut_match_check_4 = True  #114 (line in Coconut source)
            if _coconut_match_check_4:  #114 (line in Coconut source)
                f = _coconut_match_set_name_f  #114 (line in Coconut source)

                return _coconut_tail_call_of(Just)(f)  #114 (line in Coconut source)

        if not _coconut_match_check_4:  #115 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("second" in _coconut_match_kwargs)):  #115 (line in Coconut source)
                _coconut_match_temp_19 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("second")  #115 (line in Coconut source)
                _coconut_match_set_name_second = _coconut_match_temp_19  #115 (line in Coconut source)
                if not _coconut_match_kwargs:  #115 (line in Coconut source)
                    _coconut_match_check_4 = True  #115 (line in Coconut source)
            if _coconut_match_check_4:  #115 (line in Coconut source)
                second = _coconut_match_set_name_second  #115 (line in Coconut source)

                return second  #115 (line in Coconut source)



        if _coconut_match_check_4 is False:  #107 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _both:', _coconut_match_args, _coconut_match_kwargs)  #107 (line in Coconut source)




__all__ = [  #118 (line in Coconut source)
    "Ingredient",  #119 (line in Coconut source)
    "TestReporter",  #120 (line in Coconut source)
    "TestManager",  #121 (line in Coconut source)
    "tryIngredients",  #122 (line in Coconut source)
    "ingredientOptions",  #123 (line in Coconut source)
    "ingredientsOptions",  #124 (line in Coconut source)
    "suiteOptions",  #125 (line in Coconut source)
    "composeReporters"]  #126 (line in Coconut source)
