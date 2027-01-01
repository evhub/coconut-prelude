#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x877ff61c

# Compiled with Coconut version 3.4.0-post_dev137
# This file was compiled from ../../../prelude-source/Test/Tasty/SmallCheck.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Test.Tasty.SmallCheck: SmallCheck's properties as tests for tasty (the
tasty-smallcheck package).

    def reversing(xs: T.List[bool]) -> bool = xs[::-1][::-1] == xs

    main = defaultMain(testProperty("reversing", reversing))

--smallcheck-depth says how deep to go. The rest of Test.SmallCheck is
exported from here too.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev137', '39', True)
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



if TYPE_CHECKING:  #13 (line in Coconut source)
    import typing as T  #13 (line in Coconut source)
else:  #13 (line in Coconut source)
    try:  #13 (line in Coconut source)
        T = _coconut.typing  #13 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #13 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #13 (line in Coconut source)
import itertools as _itertools  #14 (line in Coconut source)
import sys as _sys  #15 (line in Coconut source)

import prelude.Test.SmallCheck as _SC  #17 (line in Coconut source)
from prelude.base.classes import fmap  #18 (line in Coconut source)
from prelude.base.deriving import deriving  #19 (line in Coconut source)
from prelude.base.deriving import Ord  #19 (line in Coconut source)
from prelude.base.io import IO  #20 (line in Coconut source)
from prelude.base.io import unIO  #20 (line in Coconut source)
from prelude.base.types import Just  #21 (line in Coconut source)
from prelude.base.types import Maybe  #21 (line in Coconut source)
from prelude.base.types import Nothing  #21 (line in Coconut source)
from prelude.Options.Applicative import Parser  #22 (line in Coconut source)
from prelude.Options.Applicative import metavar  #22 (line in Coconut source)
_coconut_star_import_0 = _coconut_star_import(_coconut.globals(), "prelude.Test.SmallCheck")  # type: ignore  # NOQA (re-exported)  #23 (line in Coconut source)
from prelude.Test.SmallCheck import *  # type: ignore  # NOQA (re-exported)  #23 (line in Coconut source)
_coconut_star_import_0.finish()  # type: ignore  # NOQA (re-exported)  #23 (line in Coconut source)
from prelude.Test.SmallCheck.Drivers import BadTest  #24 (line in Coconut source)
from prelude.Test.SmallCheck.Drivers import PropertyFailure  #24 (line in Coconut source)
from prelude.Test.SmallCheck.Drivers import TestQuality  #24 (line in Coconut source)
from prelude.Test.SmallCheck.Drivers import ppFailure  #24 (line in Coconut source)
from prelude.Test.SmallCheck.Drivers import smallCheckWithHook  #24 (line in Coconut source)
from prelude.Test.Tasty.Options import IsOption  #31 (line in Coconut source)
from prelude.Test.Tasty.Options import Option  #31 (line in Coconut source)
from prelude.Test.Tasty.Options import OptionSet  #31 (line in Coconut source)
from prelude.Test.Tasty.Options import lookupOption  #31 (line in Coconut source)
from prelude.Test.Tasty.Options import mkOptionCLParser  #31 (line in Coconut source)
from prelude.Test.Tasty.Options import safeRead  #31 (line in Coconut source)
from prelude.Test.Tasty.Providers import IsTest  #39 (line in Coconut source)
from prelude.Test.Tasty.Providers import Progress  #39 (line in Coconut source)
from prelude.Test.Tasty.Providers import Result as TestResult  #39 (line in Coconut source)
from prelude.Test.Tasty.Providers import TestName  #39 (line in Coconut source)
from prelude.Test.Tasty.Providers import TestTree  #39 (line in Coconut source)
from prelude.Test.Tasty.Providers import singleTest  #39 (line in Coconut source)
from prelude.Test.Tasty.Providers import testFailed  #39 (line in Coconut source)
from prelude.Test.Tasty.Providers import testPassed  #39 (line in Coconut source)


@deriving(Ord)  #51 (line in Coconut source)
class SmallCheckDepth(_coconut.NamedTuple("SmallCheckDepth", [("getDepth", 'int')]), IsOption):  #52 (line in Coconut source)
    """
    newtype SmallCheckDepth = SmallCheckDepth Int
    """  #55 (line in Coconut source)
    __slots__ = ()  #52 (line in Coconut source)
    _coconut_is_data = True  #52 (line in Coconut source)
    __match_args__ = ('getDepth',)  #52 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #52 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #52 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #52 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #52 (line in Coconut source)
    def __eq__(self, other):  #52 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #52 (line in Coconut source)
    def __hash__(self):  #52 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #52 (line in Coconut source)
    if not TYPE_CHECKING:  #52 (line in Coconut source)
        getDepth: int  #52 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #52 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #52 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #52 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #52 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #52 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (getDepth,) = _coconut.data_field_getters(1)  #52 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #52 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #52 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #52 (line in Coconut source)
        __iter_getitem__ = None  #52 (line in Coconut source)
    __optionName__ = "smallcheck-depth"  #56 (line in Coconut source)
    __optionHelp__ = "Depth to use for smallcheck tests"  #57 (line in Coconut source)

    @staticmethod  #59 (line in Coconut source)
    @_coconut_tco  #60 (line in Coconut source)
    def __defaultValue__() -> SmallCheckDepth:  #60 (line in Coconut source)
        return _coconut_tail_call_of(SmallCheckDepth)(5)  #60 (line in Coconut source)


    @staticmethod  #62 (line in Coconut source)
    @_coconut_tco  #63 (line in Coconut source)
    def __parseValue__(text: str) -> Maybe[SmallCheckDepth]:  #63 (line in Coconut source)
        return _coconut_tail_call_of((fmap))(SmallCheckDepth, safeRead(int, text))  #64 (line in Coconut source)


    @staticmethod  #67 (line in Coconut source)
    @_coconut_tco  #68 (line in Coconut source)
    def __showDefaultValue__(x: SmallCheckDepth) -> Maybe[str]:  #68 (line in Coconut source)
        return _coconut_tail_call_of(Just)(str(x.getDepth))  #68 (line in Coconut source)


    @classmethod  #70 (line in Coconut source)
    @_coconut_tco  #71 (line in Coconut source)
    def __optionCLParser__(cls) -> Parser:  #71 (line in Coconut source)
        return _coconut_tail_call_of(mkOptionCLParser)(cls, metavar("NUMBER"))  #71 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('getDepth',))  #71 (line in Coconut source)

@deriving(Ord)  #74 (line in Coconut source)
class SmallCheckMaxCount(_coconut.NamedTuple("SmallCheckMaxCount", [("getMaxCount", 'int')]), IsOption):  #75 (line in Coconut source)
    """
    newtype SmallCheckMaxCount = SmallCheckMaxCount Int
    """  #78 (line in Coconut source)
    __slots__ = ()  #75 (line in Coconut source)
    _coconut_is_data = True  #75 (line in Coconut source)
    __match_args__ = ('getMaxCount',)  #75 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #75 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #75 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #75 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #75 (line in Coconut source)
    def __eq__(self, other):  #75 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #75 (line in Coconut source)
    def __hash__(self):  #75 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #75 (line in Coconut source)
    if not TYPE_CHECKING:  #75 (line in Coconut source)
        getMaxCount: int  #75 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #75 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #75 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #75 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #75 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #75 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (getMaxCount,) = _coconut.data_field_getters(1)  #75 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #75 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #75 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #75 (line in Coconut source)
        __iter_getitem__ = None  #75 (line in Coconut source)
    __optionName__ = "smallcheck-max-count"  #79 (line in Coconut source)
    __optionHelp__ = "Maximum smallcheck test count"  #80 (line in Coconut source)

    @staticmethod  #82 (line in Coconut source)
    @_coconut_tco  #83 (line in Coconut source)
    def __defaultValue__() -> SmallCheckMaxCount:  #83 (line in Coconut source)
        return _coconut_tail_call_of(SmallCheckMaxCount)(_sys.maxsize)  #83 (line in Coconut source)


    @staticmethod  #85 (line in Coconut source)
    @_coconut_tco  #86 (line in Coconut source)
    def __parseValue__(text: str) -> Maybe[SmallCheckMaxCount]:  #86 (line in Coconut source)
        return _coconut_tail_call_of((fmap))(SmallCheckMaxCount, safeRead(int, text))  #87 (line in Coconut source)


    @classmethod  #90 (line in Coconut source)
    @_coconut_tco  #91 (line in Coconut source)
    def __optionCLParser__(cls) -> Parser:  #91 (line in Coconut source)
        return _coconut_tail_call_of(mkOptionCLParser)(cls, metavar("NUMBER"))  #91 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('getMaxCount',))  #91 (line in Coconut source)

class _Finish(BaseException):  #94 (line in Coconut source)
    """What the hook raises after enough tests."""  #95 (line in Coconut source)


class SC(_coconut.NamedTuple("SC", [("prop", 'T.Any')]), IsTest):  #98 (line in Coconut source)
    """
    SC(prop) is how tasty runs a property (Haskell's has the instance on
    Property IO itself).
    """  #102 (line in Coconut source)
    __slots__ = ()  #98 (line in Coconut source)
    _coconut_is_data = True  #98 (line in Coconut source)
    __match_args__ = ('prop',)  #98 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #98 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #98 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #98 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #98 (line in Coconut source)
    def __eq__(self, other):  #98 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #98 (line in Coconut source)
    def __hash__(self):  #98 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #98 (line in Coconut source)
    if not TYPE_CHECKING:  #98 (line in Coconut source)
        prop: T.Any  #98 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #98 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #98 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #98 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #98 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #98 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (prop,) = _coconut.data_field_getters(1)  #98 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #98 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #98 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #98 (line in Coconut source)
        __iter_getitem__ = None  #98 (line in Coconut source)
    __testOptions__ = [Option(SmallCheckDepth), Option(SmallCheckMaxCount)]  #103 (line in Coconut source)

    @_coconut_tco  #105 (line in Coconut source)
    def __run__(  #105 (line in Coconut source)
        self,  #106 (line in Coconut source)
        options: OptionSet,  #107 (line in Coconut source)
        report: _coconut.typing.Callable[[Progress], IO[T.Any]]  #108 (line in Coconut source)
        ) -> IO[TestResult]:  #109 (line in Coconut source)
        return _coconut_tail_call_of(IO)(lambda: _run(  #110 (line in Coconut source)
            lookupOption(SmallCheckDepth, options).getDepth,  #111 (line in Coconut source)
            lookupOption(SmallCheckMaxCount, options).getMaxCount,  #112 (line in Coconut source)
            report,  #113 (line in Coconut source)
            self.prop))  #114 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=  #110 (line in Coconut source)
        ('prop',))  #114 (line in Coconut source)

@_coconut_tco  #118 (line in Coconut source)
def _run(  #118 (line in Coconut source)
    depth: int,  #119 (line in Coconut source)
    most: int,  #120 (line in Coconut source)
    report: _coconut.typing.Callable[[Progress], IO[T.Any]],  #121 (line in Coconut source)
    prop: T.Any  #122 (line in Coconut source)
    ) -> TestResult:  #123 (line in Coconut source)
    tests, bad = _itertools.count(1), _itertools.count(1)  #124 (line in Coconut source)

    @_coconut_tco  #126 (line in Coconut source)
    def hook(quality: TestQuality) -> IO[T.Any]:  #126 (line in Coconut source)
        @_coconut_tco  #127 (line in Coconut source)
        def counted() -> T.Any:  #127 (line in Coconut source)
            n = next(tests)  #128 (line in Coconut source)
            if (isinstance)(quality, BadTest):  #129 (line in Coconut source)
                next(bad)  #130 (line in Coconut source)
            if n >= most:  #131 (line in Coconut source)
                raise _Finish()  #132 (line in Coconut source)
            return _coconut_tail_call_of(unIO)(report(Progress(str(n), 0.0)))  #133 (line in Coconut source)

        if not TYPE_CHECKING: _coconut_lazy_annotate_def(counted, None, lambda: {"T": lambda: T})  #127 (line in Coconut source)


        return _coconut_tail_call_of(IO)(counted)  #135 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(hook, None, lambda: {"TestQuality": lambda: TestQuality, "IO": lambda: IO, "T": lambda: T})  #126 (line in Coconut source)


    try:  #137 (line in Coconut source)
        failure = unIO(smallCheckWithHook(depth, hook, prop))  #138 (line in Coconut source)
    except _Finish:  #139 (line in Coconut source)
        return _coconut_tail_call_of(testPassed)(_description(next(tests) - 1, next(bad) - 1))  #140 (line in Coconut source)
    return _coconut_tail_call_of(_outcome)(_description(next(tests) - 1, next(bad) - 1), failure)  #141 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_run)  #118 (line in Coconut source)


def _description(tests: int, bad: int) -> str:  #144 (line in Coconut source)
    return f"{tests} tests completed" + (  #145 (line in Coconut source)
        f" (but {bad} did not meet the condition)" if bad else "")  #146 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_description)  #144 (line in Coconut source)


if TYPE_CHECKING:  #150 (line in Coconut source)
    @_coconut_tco  #150 (line in Coconut source)
    def _outcome(description: str, failure: Maybe[PropertyFailure]) -> TestResult:  #150 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #150 (line in Coconut source)
            if _coconut.isinstance(failure, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing) or _coconut.isinstance(failure, _coconut.unhandled_data_type(Just, 1)[0] or Just):  #150 (line in Coconut source)
                pass  #150 (line in Coconut source)
            else:  #150 (line in Coconut source)
                _coconut.match_must_be_total(failure)  #150 (line in Coconut source)
        _coconut_case_fields_0 = _coconut_match_fields(None, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #152 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #153 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(Nothing, _coconut.typing.cast(Nothing, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #152 (line in Coconut source)
        if _coconut.is_instance(failure, _coconut_case_instance_0):  #152 (line in Coconut source)
            return testPassed(description)  #152 (line in Coconut source)
        if _coconut.isinstance(failure, Just):  #153 (line in Coconut source)
            _coconut_case_failure_0 = _coconut.data_fields_tuple(_coconut.fields_of(Just)(failure))[0]  #153 (line in Coconut source)
            return testFailed(ppFailure(_coconut_case_failure_0))  #153 (line in Coconut source)


        raise _coconut.NotImplementedError  #150 (line in Coconut source)
else:  #150 (line in Coconut source)
    @_coconut_tco  #150 (line in Coconut source)
    @_coconut_match_params('2 description, failure', {"description": 'str', "failure": 'Maybe[PropertyFailure]', "return": 'TestResult'})  #150 (line in Coconut source)
    def _outcome(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #150 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #150 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #150 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #150 (line in Coconut source)
        if not _coconut_match_check_0:  #152 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("description" not in _coconut_match_kwargs):  #152 (line in Coconut source)
                _coconut_match_set_name_description = _coconut_match_args[0]  #152 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[1]  #152 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #152 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_fields(_coconut_match_temp_0, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #152 (line in Coconut source)
                    if _coconut_match_temp_1 is not None:  #152 (line in Coconut source)
                        if not _coconut_match_kwargs:  #152 (line in Coconut source)
                            _coconut_match_check_0 = True  #152 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_1 is None:  #152 (line in Coconut source)
                        _coconut_match_check_0 = None  #152 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_0, Nothing, 'Nothing', 0, ())  #152 (line in Coconut source)
            if _coconut_match_check_0:  #152 (line in Coconut source)
                description = _coconut_match_set_name_description  #152 (line in Coconut source)

                return _coconut_tail_call_of(testPassed)(description)  #152 (line in Coconut source)

        if not _coconut_match_check_0:  #153 (line in Coconut source)
            if _coconut_match_args_len == 2:  #153 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[1]  #153 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_2, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #153 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_fields(_coconut_match_temp_2, Just, 'Just', 1)  # type: _coconut_matched_fields  #153 (line in Coconut source)
                    if _coconut_match_temp_3 is not None:  #153 (line in Coconut source)
                        _coconut_match_set_name_failure = _coconut_match_temp_3[0]  #153 (line in Coconut source)
                        if not _coconut_match_kwargs:  #153 (line in Coconut source)
                            _coconut_match_check_0 = True  #153 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_3 is None:  #153 (line in Coconut source)
                        _coconut_match_check_0 = None  #153 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_2, Just, 'Just', 1, ())  #153 (line in Coconut source)
            if _coconut_match_check_0:  #153 (line in Coconut source)
                failure = _coconut_match_set_name_failure  #153 (line in Coconut source)

                return _coconut_tail_call_of(testFailed)(ppFailure(failure))  #153 (line in Coconut source)



        if not _coconut_match_check_0:  #150 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _outcome', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #150 (line in Coconut source)




@_coconut_tco  #156 (line in Coconut source)
def testProperty(name: TestName, prop: T.Any) -> TestTree:  #156 (line in Coconut source)
    """
    testProperty :: Testable IO a => TestName -> a -> TestTree
    """  #159 (line in Coconut source)
    return _coconut_tail_call_of(singleTest)(name, SC(prop))  #160 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(testProperty)  #156 (line in Coconut source)


__all__ = [  #163 (line in Coconut source)
    "testProperty",  #164 (line in Coconut source)
    "SmallCheckDepth",  #165 (line in Coconut source)
    "SmallCheckMaxCount",  #166 (line in Coconut source)
    "SC"]  #167 (line in Coconut source)
__all__.extend(_SC.__all__)  # NOQA (re-exported; pyright reads this form)  #169 (line in Coconut source)
