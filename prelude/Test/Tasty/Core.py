#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x1d9a45cc

# Compiled with Coconut version 3.4.0-post_dev140
# This file was compiled from ../../../prelude-source/Test/Tasty/Core.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Test.Tasty.Core: test trees, and the results of tests.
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



if TYPE_CHECKING:  #5 (line in Coconut source)
    import typing as T  #5 (line in Coconut source)
else:  #5 (line in Coconut source)
    try:  #5 (line in Coconut source)
        T = _coconut.typing  #5 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #5 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #5 (line in Coconut source)
import traceback as _traceback  #6 (line in Coconut source)

from prelude.base.classes import mconcat  #8 (line in Coconut source)
from prelude.base.classes import mempty  #8 (line in Coconut source)
from prelude.base.classes import fmap  #8 (line in Coconut source)
from prelude.base.deriving import deriving  #9 (line in Coconut source)
from prelude.base.deriving import Read  #9 (line in Coconut source)
from prelude.base.io import IO  #10 (line in Coconut source)
from prelude.base.types import Maybe  #11 (line in Coconut source)
from prelude.base.types import Just  #11 (line in Coconut source)
from prelude.base.types import Nothing  #11 (line in Coconut source)
from prelude.base.types import Unit  #11 (line in Coconut source)
from prelude.base.types import error  #11 (line in Coconut source)
from prelude.base.types import maybe  #11 (line in Coconut source)
from prelude.base.types import nothing  #11 (line in Coconut source)
from prelude.Control.Exception import throwIO  #12 (line in Coconut source)
from prelude.Text.Read import readMaybe  #13 (line in Coconut source)
from prelude.Options.Applicative import Parser  #14 (line in Coconut source)
from prelude.Options.Applicative import internal  #14 (line in Coconut source)
from prelude.Test.Tasty.Options import IsOption  #15 (line in Coconut source)
from prelude.Test.Tasty.Options import Option  #15 (line in Coconut source)
from prelude.Test.Tasty.Options import OptionSet  #15 (line in Coconut source)
from prelude.Test.Tasty.Options import lookupOption  #15 (line in Coconut source)
from prelude.Test.Tasty.Options import mkOptionCLParser  #15 (line in Coconut source)
from prelude.Test.Tasty.Options import setOption  #15 (line in Coconut source)
from prelude.Test.Tasty.Options import uniqueOptionDescriptions  #15 (line in Coconut source)
from prelude.Test.Tasty.Patterns import Expr  #24 (line in Coconut source)
from prelude.Test.Tasty.Patterns import Path  #24 (line in Coconut source)
from prelude.Test.Tasty.Patterns import TestPattern  #24 (line in Coconut source)
from prelude.Test.Tasty.Patterns import parseExpr  #24 (line in Coconut source)
from prelude.Test.Tasty.Patterns import testPatternMatches  #24 (line in Coconut source)


if TYPE_CHECKING:  #33 (line in Coconut source)
    TestName = _coconut.TypeAliasType("TestName", 'str')  # type: _coconut.typing.TypeAlias  #33 (line in Coconut source)
else:  #33 (line in Coconut source)
    TestName = _coconut_type_alias('TestName', 'str', _coconut.globals())  #33 (line in Coconut source)

if TYPE_CHECKING:  #34 (line in Coconut source)
    Time = _coconut.TypeAliasType("Time", 'float')  # type: _coconut.typing.TypeAlias  #34 (line in Coconut source)
else:  #34 (line in Coconut source)
    Time = _coconut_type_alias('Time', 'float', _coconut.globals())  #34 (line in Coconut source)



# Formats, for Test.Tasty.Providers.ConsoleFormat:


class ConsoleFormat(_coconut.NamedTuple("ConsoleFormat", [("codes", 'str')])):  #40 (line in Coconut source)
    """
    data ConsoleFormat = ConsoleFormat {consoleIntensity :: ConsoleIntensity, colorIntensity :: ColorIntensity, color :: Color}
    -- here, the parameters of the terminal's escape sequence for them, such
    --  as "1;31"
    """  #45 (line in Coconut source)


    __slots__ = ()  #40 (line in Coconut source)
    _coconut_is_data = True  #40 (line in Coconut source)
    __match_args__ = ('codes',)  #40 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #40 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #40 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #40 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #40 (line in Coconut source)
    def __eq__(self, other):  #40 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #40 (line in Coconut source)
    def __hash__(self):  #40 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #40 (line in Coconut source)
    if not TYPE_CHECKING:  #40 (line in Coconut source)
        codes: str  #40 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #40 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #40 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #40 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #40 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #40 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (codes,) = _coconut.data_field_getters(1)  #40 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #40 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('codes',))  #40 (line in Coconut source)

if TYPE_CHECKING:  #48 (line in Coconut source)
    ConsoleFormatPrinter = _coconut.TypeAliasType("ConsoleFormatPrinter", '_coconut.typing.Callable[[ConsoleFormat, IO[T.Any]], IO[T.Any]]')  # type: _coconut.typing.TypeAlias  #48 (line in Coconut source)
else:  #48 (line in Coconut source)
    ConsoleFormatPrinter = _coconut_type_alias('ConsoleFormatPrinter', '_coconut.typing.Callable[[ConsoleFormat, IO[T.Any]], IO[T.Any]]', _coconut.globals())  #48 (line in Coconut source)



class ResultDetailsPrinter(_coconut.NamedTuple("ResultDetailsPrinter", [("printDetails", '_coconut.typing.Callable[[int, ConsoleFormatPrinter], IO[T.Any]]')])):  #51 (line in Coconut source)
    """
    newtype ResultDetailsPrinter = ResultDetailsPrinter (Int -> ConsoleFormatPrinter -> IO ())
    -- prints more about a result, given how deep in the tree the test is,
    --  and something that runs an action whose output has a format
    """  #56 (line in Coconut source)

    __slots__ = ()  #51 (line in Coconut source)
    _coconut_is_data = True  #51 (line in Coconut source)
    __match_args__ = ('printDetails',)  #51 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #51 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #51 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #51 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #51 (line in Coconut source)
    def __eq__(self, other):  #51 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #51 (line in Coconut source)
    def __hash__(self):  #51 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #51 (line in Coconut source)
    if not TYPE_CHECKING:  #51 (line in Coconut source)
        printDetails: _coconut.typing.Callable[[int, ConsoleFormatPrinter], IO[T.Any]]  #51 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #51 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #51 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #51 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #51 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #51 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (printDetails,) = _coconut.data_field_getters(1)  #51 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #51 (line in Coconut source)

    def __show__(self) -> str:  #58 (line in Coconut source)
        return "ResultDetailsPrinter"  #58 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('printDetails',))  #58 (line in Coconut source)

@_coconut_tco  #61 (line in Coconut source)
def _no_details(level: int, printer: ConsoleFormatPrinter) -> IO[Unit]:  #61 (line in Coconut source)
    return _coconut_tail_call_of(IO.__pure__)(())  #61 (line in Coconut source)


#: noResultDetails :: ResultDetailsPrinter
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_no_details)  #61 (line in Coconut source)


noResultDetails = ResultDetailsPrinter(_no_details)  #65 (line in Coconut source)

#: failFormat, infoFailFormat, okFormat, infoOkFormat, skippedFormat :: ConsoleFormat
failFormat = ConsoleFormat("1;91")  #68 (line in Coconut source)
infoFailFormat = ConsoleFormat("31")  #69 (line in Coconut source)
okFormat = ConsoleFormat("32")  #70 (line in Coconut source)
infoOkFormat = ConsoleFormat("37")  #71 (line in Coconut source)
skippedFormat = ConsoleFormat("35")  #72 (line in Coconut source)


# Results:


class _coconut_union_FailureReason(_coconut.union_base):  #78 (line in Coconut source)
    """
    data FailureReason
      = TestFailed                         -- the code was wrong
      | TestThrewException SomeException
      | TestTimedOut Integer               -- after this many microseconds
      | TestDepFailed                      -- a test that it depends on failed
    """  #85 (line in Coconut source)
    __slots__ = ()  #78 (line in Coconut source)
    if TYPE_CHECKING:  #78 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[TestFailed], _coconut.typing.Type[TestThrewException], _coconut.typing.Type[TestTimedOut], _coconut.typing.Type[TestDepFailed]], ...]]'  #78 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_FailureReason]]'  #78 (line in Coconut source)
    else:  #78 (line in Coconut source)
        _coconut_union_variants = ('TestFailed', 'TestThrewException', 'TestTimedOut', 'TestDepFailed')  #78 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_FailureReason = _coconut.class_named(_coconut_py_str('FailureReason'))(_coconut_union_FailureReason)  #78 (line in Coconut source)
class TestFailed(_coconut_union_FailureReason, _coconut.collections.namedtuple("TestFailed", ()), _coconut.union_variant):  #86 (line in Coconut source)
    __slots__ = ()  #86 (line in Coconut source)
    _coconut_is_data = True  #86 (line in Coconut source)
    __match_args__ = ()  #86 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #86 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #86 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #86 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #86 (line in Coconut source)
    def __eq__(self, other):  #86 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #86 (line in Coconut source)
    def __hash__(self):  #86 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #86 (line in Coconut source)
    if not TYPE_CHECKING:  #86 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #86 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #86 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #86 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #86 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #86 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #86 (line in Coconut source)

class TestThrewException(_coconut_union_FailureReason, _coconut.NamedTuple("TestThrewException", [("exception", 'BaseException')]), _coconut.union_variant):  #87 (line in Coconut source)
    __slots__ = ()  #87 (line in Coconut source)
    _coconut_is_data = True  #87 (line in Coconut source)
    __match_args__ = ('exception',)  #87 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #87 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #87 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #87 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #87 (line in Coconut source)
    def __eq__(self, other):  #87 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #87 (line in Coconut source)
    def __hash__(self):  #87 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #87 (line in Coconut source)
    if not TYPE_CHECKING:  #87 (line in Coconut source)
        exception: BaseException  #87 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #87 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #87 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #87 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #87 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #87 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (exception,) = _coconut.data_field_getters(1)  #87 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #87 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('exception',))  #87 (line in Coconut source)
class TestTimedOut(_coconut_union_FailureReason, _coconut.NamedTuple("TestTimedOut", [("micros", 'int')]), _coconut.union_variant):  #88 (line in Coconut source)
    __slots__ = ()  #88 (line in Coconut source)
    _coconut_is_data = True  #88 (line in Coconut source)
    __match_args__ = ('micros',)  #88 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #88 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #88 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #88 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #88 (line in Coconut source)
    def __eq__(self, other):  #88 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #88 (line in Coconut source)
    def __hash__(self):  #88 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #88 (line in Coconut source)
    if not TYPE_CHECKING:  #88 (line in Coconut source)
        micros: int  #88 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #88 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #88 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #88 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #88 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #88 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (micros,) = _coconut.data_field_getters(1)  #88 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #88 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('micros',))  #88 (line in Coconut source)
class TestDepFailed(_coconut_union_FailureReason, _coconut.collections.namedtuple("TestDepFailed", ()), _coconut.union_variant):  #89 (line in Coconut source)
    __slots__ = ()  #89 (line in Coconut source)
    _coconut_is_data = True  #89 (line in Coconut source)
    __match_args__ = ()  #89 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #89 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #89 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #89 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #89 (line in Coconut source)
    def __eq__(self, other):  #89 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #89 (line in Coconut source)
    def __hash__(self):  #89 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #89 (line in Coconut source)
    if not TYPE_CHECKING:  #89 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #89 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #89 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #89 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #89 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #89 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #89 (line in Coconut source)



if TYPE_CHECKING:  #78 (line in Coconut source)
    FailureReason: _coconut.typing.TypeAlias = TestFailed | TestThrewException | TestTimedOut | TestDepFailed  #78 (line in Coconut source)
else:  #78 (line in Coconut source)
    _coconut_union_FailureReason.__union_variants__ = (TestFailed, TestThrewException, TestTimedOut, TestDepFailed)  #78 (line in Coconut source)
    _coconut_union_FailureReason.__union__ = _coconut_union_FailureReason  #78 (line in Coconut source)
    FailureReason = _coconut_union_FailureReason  #78 (line in Coconut source)

class _coconut_union_Outcome(_coconut.union_base):  #92 (line in Coconut source)
    """
    data Outcome = Success | Failure FailureReason
    """  #95 (line in Coconut source)
    __slots__ = ()  #92 (line in Coconut source)
    if TYPE_CHECKING:  #92 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[Success], _coconut.typing.Type[Failure]], ...]]'  #92 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Outcome]]'  #92 (line in Coconut source)
    else:  #92 (line in Coconut source)
        _coconut_union_variants = ('Success', 'Failure')  #92 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_Outcome = _coconut.class_named(_coconut_py_str('Outcome'))(_coconut_union_Outcome)  #92 (line in Coconut source)
class Success(_coconut_union_Outcome, _coconut.collections.namedtuple("Success", ()), _coconut.union_variant):  #96 (line in Coconut source)
    __slots__ = ()  #96 (line in Coconut source)
    _coconut_is_data = True  #96 (line in Coconut source)
    __match_args__ = ()  #96 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #96 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #96 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #96 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #96 (line in Coconut source)
    def __eq__(self, other):  #96 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #96 (line in Coconut source)
    def __hash__(self):  #96 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #96 (line in Coconut source)
    if not TYPE_CHECKING:  #96 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #96 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #96 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #96 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #96 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #96 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #96 (line in Coconut source)

class Failure(_coconut_union_Outcome, _coconut.NamedTuple("Failure", [("reason", 'FailureReason')]), _coconut.union_variant):  #97 (line in Coconut source)
    __slots__ = ()  #97 (line in Coconut source)
    _coconut_is_data = True  #97 (line in Coconut source)
    __match_args__ = ('reason',)  #97 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #97 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #97 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #97 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #97 (line in Coconut source)
    def __eq__(self, other):  #97 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #97 (line in Coconut source)
    def __hash__(self):  #97 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #97 (line in Coconut source)
    if not TYPE_CHECKING:  #97 (line in Coconut source)
        reason: FailureReason  #97 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #97 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #97 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #97 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #97 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #97 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (reason,) = _coconut.data_field_getters(1)  #97 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #97 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('reason',))  #97 (line in Coconut source)


if TYPE_CHECKING:  #92 (line in Coconut source)
    Outcome: _coconut.typing.TypeAlias = Success | Failure  #92 (line in Coconut source)
else:  #92 (line in Coconut source)
    _coconut_union_Outcome.__union_variants__ = (Success, Failure)  #92 (line in Coconut source)
    _coconut_union_Outcome.__union__ = _coconut_union_Outcome  #92 (line in Coconut source)
    Outcome = _coconut_union_Outcome  #92 (line in Coconut source)

class Result(_coconut.NamedTuple("Result", [("resultOutcome", 'Outcome'), ("resultDescription", 'str'), ("resultShortDescription", 'str'), ("resultTime", 'Time'), ("resultDetailsPrinter", 'ResultDetailsPrinter')])):  #100 (line in Coconut source)
    """
    data Result = Result {resultOutcome :: Outcome, resultDescription :: String, resultShortDescription :: String, ...}
    -- the short description comes after the test's name, and the other one
    --  below it; the time is in seconds
    """  #111 (line in Coconut source)


    __slots__ = ()  #100 (line in Coconut source)
    _coconut_is_data = True  #100 (line in Coconut source)
    __match_args__ = ('resultOutcome', 'resultDescription', 'resultShortDescription', 'resultTime', 'resultDetailsPrinter')  #100 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #100 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #100 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #100 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #100 (line in Coconut source)
    def __eq__(self, other):  #100 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #100 (line in Coconut source)
    def __hash__(self):  #100 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #100 (line in Coconut source)
    if not TYPE_CHECKING:  #100 (line in Coconut source)
        resultOutcome: Outcome  #100 (line in Coconut source)
        resultDescription: str  #100 (line in Coconut source)
        resultShortDescription: str  #100 (line in Coconut source)
        resultTime: Time  #100 (line in Coconut source)
        resultDetailsPrinter: ResultDetailsPrinter  #100 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #100 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #100 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #100 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #100 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #100 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (resultOutcome, resultDescription, resultShortDescription, resultTime, resultDetailsPrinter,) = _coconut.data_field_getters(5)  #100 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #100 (line in Coconut source)
    def __new__(cls,  #100 (line in Coconut source)
        resultOutcome: Outcome,  #101 (line in Coconut source)
        resultDescription: str,  #102 (line in Coconut source)
        resultShortDescription: str,  #103 (line in Coconut source)
        resultTime: Time=0.0,  #104 (line in Coconut source)
        resultDetailsPrinter: ResultDetailsPrinter=noResultDetails):  #105 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (resultOutcome, resultDescription, resultShortDescription, resultTime, resultDetailsPrinter))  #100 (line in Coconut source)
    if not TYPE_CHECKING:  #100 (line in Coconut source)
        _coconut_data_defaults = {3: __new__.__defaults__[0], 4: __new__.__defaults__[1]}  #100 (line in Coconut source)
        _field_defaults = {"resultTime": __new__.__defaults__[0], "resultDetailsPrinter": __new__.__defaults__[1]}  #100 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('resultOutcome', 'resultDescription', 'resultShortDescription', 'resultTime', 'resultDetailsPrinter'))  #100 (line in Coconut source)

def resultSuccessful(result: Result) -> bool:  #114 (line in Coconut source)
    """
    resultSuccessful :: Result -> Bool
    """  #117 (line in Coconut source)
    return (_coconut.isinstance)(result.resultOutcome, Success)  #118 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(resultSuccessful)  #114 (line in Coconut source)


def exceptionResult(exc: BaseException) -> Result:  #121 (line in Coconut source)
    """
    exceptionResult :: SomeException -> Result
    """  #124 (line in Coconut source)
    _coconut_where_shown_0 = "".join(_traceback.format_exception_only(type(exc), exc)).strip()  #126 (line in Coconut source)


    return Result(Failure(TestThrewException(exc)), "Exception: " + _coconut_where_shown_0, "FAIL")  #125 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(exceptionResult)  #121 (line in Coconut source)


def testFailed(description: str) -> Result:  #129 (line in Coconut source)
    """
    testFailed :: String -> Result
    """  #132 (line in Coconut source)
    return Result(Failure(TestFailed()), description, "FAIL")  #133 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(testFailed)  #129 (line in Coconut source)


class Progress(_coconut.NamedTuple("Progress", [("progressText", 'str'), ("progressPercent", 'float')])):  #136 (line in Coconut source)
    """
    data Progress = Progress {progressText :: String, progressPercent :: Float}
    -- how far along a test is; the percentage is from 0 to 1
    """  #140 (line in Coconut source)


    #: emptyProgress :: Progress
    __slots__ = ()  #136 (line in Coconut source)
    _coconut_is_data = True  #136 (line in Coconut source)
    __match_args__ = ('progressText', 'progressPercent')  #136 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #136 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #136 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #136 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #136 (line in Coconut source)
    def __eq__(self, other):  #136 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #136 (line in Coconut source)
    def __hash__(self):  #136 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #136 (line in Coconut source)
    if not TYPE_CHECKING:  #136 (line in Coconut source)
        progressText: str  #136 (line in Coconut source)
        progressPercent: float  #136 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #136 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #136 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #136 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #136 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #136 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (progressText, progressPercent,) = _coconut.data_field_getters(2)  #136 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #136 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('progressText', 'progressPercent'))  #136 (line in Coconut source)

emptyProgress = Progress("", 0.0)  #144 (line in Coconut source)


class IsTest():  #147 (line in Coconut source)
    """
    class Typeable t => IsTest t where
        run :: OptionSet -> t -> (Progress -> IO ()) -> IO Result
        testOptions :: Tagged t [OptionDescription]
    -- a base class for kinds of tests. __run__ takes the test's options, and
    --  a function to report progress with; __testOptions__, which can be left
    --  out, is a list of the options it uses
    """  #155 (line in Coconut source)
    __testOptions__: T.ClassVar[_coconut.typing.Sequence[Option]] = ()  #156 (line in Coconut source)

    def __run__(self, options: OptionSet, report: _coconut.typing.Callable[[Progress], IO[T.Any]]) -> IO[Result]:  #158 (line in Coconut source)
        raise NotImplementedError("a kind of test needs a __run__")  #159 (line in Coconut source)


    # Trees:



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #159 (line in Coconut source)

class ResourceSpec(_coconut.NamedTuple("ResourceSpec", [("acquire", 'IO[T.Any]'), ("release", '_coconut.typing.Callable[[T.Any], IO[T.Any]]')])):  #165 (line in Coconut source)
    """
    data ResourceSpec a = ResourceSpec (IO a) (a -> IO ())
    """  #168 (line in Coconut source)


    __slots__ = ()  #165 (line in Coconut source)
    _coconut_is_data = True  #165 (line in Coconut source)
    __match_args__ = ('acquire', 'release')  #165 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #165 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #165 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #165 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #165 (line in Coconut source)
    def __eq__(self, other):  #165 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #165 (line in Coconut source)
    def __hash__(self):  #165 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #165 (line in Coconut source)
    if not TYPE_CHECKING:  #165 (line in Coconut source)
        acquire: IO[T.Any]  #165 (line in Coconut source)
        release: _coconut.typing.Callable[[T.Any], IO[T.Any]]  #165 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #165 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #165 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #165 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #165 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #165 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (acquire, release,) = _coconut.data_field_getters(2)  #165 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #165 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('acquire', 'release'))  #165 (line in Coconut source)

class ResourceError(Exception):  #171 (line in Coconut source)
    """
    data ResourceError = NotRunningTests | UnexpectedState String String | UseOutsideOfTest
    """  #174 (line in Coconut source)


class NotRunningTests(ResourceError):  #177 (line in Coconut source)
    def __init__(self) -> None:  #178 (line in Coconut source)
        super().__init__(  #179 (line in Coconut source)
            "Unhandled resource. Probably a bug in the runner you're using.")  #180 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #179 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #179 (line in Coconut source)

class UnexpectedState(ResourceError):  #184 (line in Coconut source)
    def __init__(self, where_: str, what: str) -> None:  #185 (line in Coconut source)
        super().__init__(f"Unexpected state of the resource ({what}) in {where_}.")  #186 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #186 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #186 (line in Coconut source)

class UseOutsideOfTest(ResourceError):  #189 (line in Coconut source)
    def __init__(self) -> None:  #190 (line in Coconut source)
        super().__init__(  #191 (line in Coconut source)
            "It looks like you're attempting to use a resource outside of its test. Don't do that!")  #192 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #191 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #191 (line in Coconut source)

@deriving(Read)  #196 (line in Coconut source)
@_coconut.class_named(_coconut_py_str('DependencyType'))  #197 (line in Coconut source)
class _coconut_union_DependencyType(_coconut.union_base):  #197 (line in Coconut source)
    """
    data DependencyType = AllSucceed | AllFinish
    -- whether a test that depends on others is skipped if one of them fails
    """  #201 (line in Coconut source)
    __slots__ = ()  #197 (line in Coconut source)
    if TYPE_CHECKING:  #197 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[AllSucceed], _coconut.typing.Type[AllFinish]], ...]]'  #197 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_DependencyType]]'  #197 (line in Coconut source)
    else:  #197 (line in Coconut source)
        _coconut_union_variants = ('AllSucceed', 'AllFinish')  #197 (line in Coconut source)
class AllSucceed(_coconut_union_DependencyType, _coconut.collections.namedtuple("AllSucceed", ()), _coconut.union_variant):  #202 (line in Coconut source)
    __slots__ = ()  #202 (line in Coconut source)
    _coconut_is_data = True  #202 (line in Coconut source)
    __match_args__ = ()  #202 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #202 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #202 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #202 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #202 (line in Coconut source)
    def __eq__(self, other):  #202 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #202 (line in Coconut source)
    def __hash__(self):  #202 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #202 (line in Coconut source)
    if not TYPE_CHECKING:  #202 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #202 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #202 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #202 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #202 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #202 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #202 (line in Coconut source)

class AllFinish(_coconut_union_DependencyType, _coconut.collections.namedtuple("AllFinish", ()), _coconut.union_variant):  #203 (line in Coconut source)
    __slots__ = ()  #203 (line in Coconut source)
    _coconut_is_data = True  #203 (line in Coconut source)
    __match_args__ = ()  #203 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #203 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #203 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #203 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #203 (line in Coconut source)
    def __eq__(self, other):  #203 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #203 (line in Coconut source)
    def __hash__(self):  #203 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #203 (line in Coconut source)
    if not TYPE_CHECKING:  #203 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #203 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #203 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #203 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #203 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #203 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #203 (line in Coconut source)



if TYPE_CHECKING:  #197 (line in Coconut source)
    DependencyType: _coconut.typing.TypeAlias = AllSucceed | AllFinish  #197 (line in Coconut source)
else:  #197 (line in Coconut source)
    _coconut_union_DependencyType.__union_variants__ = (AllSucceed, AllFinish)  #197 (line in Coconut source)
    _coconut_union_DependencyType.__union__ = _coconut_union_DependencyType  #197 (line in Coconut source)
    DependencyType = _coconut_union_DependencyType  #197 (line in Coconut source)

@deriving(Read)  #206 (line in Coconut source)
@_coconut.class_named(_coconut_py_str('Parallel'))  #207 (line in Coconut source)
class _coconut_union_Parallel(_coconut.union_base):  #207 (line in Coconut source)
    """
    data Parallel = Parallel | NonParallel
    -- the first constructor is InParallel here, since a union can't have a
    --  variant with its own name
    """  #212 (line in Coconut source)
    __slots__ = ()  #207 (line in Coconut source)
    if TYPE_CHECKING:  #207 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[InParallel], _coconut.typing.Type[NonParallel]], ...]]'  #207 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Parallel]]'  #207 (line in Coconut source)
    else:  #207 (line in Coconut source)
        _coconut_union_variants = ('InParallel', 'NonParallel')  #207 (line in Coconut source)
class InParallel(_coconut_union_Parallel, _coconut.collections.namedtuple("InParallel", ()), _coconut.union_variant):  #213 (line in Coconut source)
    __slots__ = ()  #213 (line in Coconut source)
    _coconut_is_data = True  #213 (line in Coconut source)
    __match_args__ = ()  #213 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #213 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #213 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #213 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #213 (line in Coconut source)
    def __eq__(self, other):  #213 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #213 (line in Coconut source)
    def __hash__(self):  #213 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #213 (line in Coconut source)
    if not TYPE_CHECKING:  #213 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #213 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #213 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #213 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #213 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #213 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #213 (line in Coconut source)

class NonParallel(_coconut_union_Parallel, _coconut.collections.namedtuple("NonParallel", ()), _coconut.union_variant):  #214 (line in Coconut source)
    __slots__ = ()  #214 (line in Coconut source)
    _coconut_is_data = True  #214 (line in Coconut source)
    __match_args__ = ()  #214 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #214 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #214 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #214 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #214 (line in Coconut source)
    def __eq__(self, other):  #214 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #214 (line in Coconut source)
    def __hash__(self):  #214 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #214 (line in Coconut source)
    if not TYPE_CHECKING:  #214 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #214 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #214 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #214 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #214 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #214 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #214 (line in Coconut source)



if TYPE_CHECKING:  #207 (line in Coconut source)
    Parallel: _coconut.typing.TypeAlias = InParallel | NonParallel  #207 (line in Coconut source)
else:  #207 (line in Coconut source)
    _coconut_union_Parallel.__union_variants__ = (InParallel, NonParallel)  #207 (line in Coconut source)
    _coconut_union_Parallel.__union__ = _coconut_union_Parallel  #207 (line in Coconut source)
    Parallel = _coconut_union_Parallel  #207 (line in Coconut source)

@deriving(Read)  #217 (line in Coconut source)
@_coconut.class_named(_coconut_py_str('ExecutionMode'))  #218 (line in Coconut source)
class _coconut_union_ExecutionMode(_coconut.union_base, IsOption):  #218 (line in Coconut source)
    """
    data ExecutionMode = Dependent DependencyType | Independent Parallel
    -- how the tests in a group depend on each other
    """  #222 (line in Coconut source)
    __slots__ = ()  #218 (line in Coconut source)
    if TYPE_CHECKING:  #218 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[Dependent], _coconut.typing.Type[Independent]], ...]]'  #218 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_ExecutionMode]]'  #218 (line in Coconut source)
    else:  #218 (line in Coconut source)
        _coconut_union_variants = ('Dependent', 'Independent')  #218 (line in Coconut source)
    __optionName__ = "execution-mode"  #226 (line in Coconut source)
    __optionHelp__ = "Whether tests have dependencies or not"  #227 (line in Coconut source)

    @staticmethod  #229 (line in Coconut source)
    def __defaultValue__() -> ExecutionMode:  #230 (line in Coconut source)
        return Independent(InParallel())  #230 (line in Coconut source)


    @staticmethod  #232 (line in Coconut source)
    @_coconut_tco  #233 (line in Coconut source)
    def __parseValue__(text: str) -> Maybe[ExecutionMode]:  #233 (line in Coconut source)
        return _coconut_tail_call_of(readMaybe)(  #233 (line in Coconut source)
            text, ExecutionMode)  #234 (line in Coconut source)


    @classmethod  #237 (line in Coconut source)
    @_coconut_tco  #238 (line in Coconut source)
    def __optionCLParser__(cls) -> Parser:  #238 (line in Coconut source)
        return _coconut_tail_call_of(mkOptionCLParser)(ExecutionMode, internal)  #238 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #218 (line in Coconut source)
class Dependent(_coconut_union_ExecutionMode, _coconut.NamedTuple("Dependent", [("dependency", 'DependencyType')]), _coconut.union_variant, IsOption):  #223 (line in Coconut source)
    __slots__ = ()  #223 (line in Coconut source)
    _coconut_is_data = True  #223 (line in Coconut source)
    __match_args__ = ('dependency',)  #223 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #223 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #223 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #223 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #223 (line in Coconut source)
    def __eq__(self, other):  #223 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #223 (line in Coconut source)
    def __hash__(self):  #223 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #223 (line in Coconut source)
    if not TYPE_CHECKING:  #223 (line in Coconut source)
        dependency: DependencyType  #223 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #223 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #223 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #223 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #223 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #223 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (dependency,) = _coconut.data_field_getters(1)  #223 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #223 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #223 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #223 (line in Coconut source)
        __iter_getitem__ = None  #223 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('dependency',))  #223 (line in Coconut source)
class Independent(_coconut_union_ExecutionMode, _coconut.NamedTuple("Independent", [("parallel", 'Parallel')]), _coconut.union_variant, IsOption):  #224 (line in Coconut source)
    __slots__ = ()  #224 (line in Coconut source)
    _coconut_is_data = True  #224 (line in Coconut source)
    __match_args__ = ('parallel',)  #224 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #224 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #224 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #224 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #224 (line in Coconut source)
    def __eq__(self, other):  #224 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #224 (line in Coconut source)
    def __hash__(self):  #224 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #224 (line in Coconut source)
    if not TYPE_CHECKING:  #224 (line in Coconut source)
        parallel: Parallel  #224 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #224 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #224 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #224 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #224 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #224 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (parallel,) = _coconut.data_field_getters(1)  #224 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #224 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #224 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #224 (line in Coconut source)
        __iter_getitem__ = None  #224 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('parallel',))  #224 (line in Coconut source)
if TYPE_CHECKING:  #218 (line in Coconut source)
    ExecutionMode: _coconut.typing.TypeAlias = Dependent | Independent  #218 (line in Coconut source)
else:  #218 (line in Coconut source)
    _coconut_union_ExecutionMode.__union_variants__ = (Dependent, Independent)  #218 (line in Coconut source)
    _coconut_union_ExecutionMode.__union__ = _coconut_union_ExecutionMode  #218 (line in Coconut source)
    ExecutionMode = _coconut_union_ExecutionMode  #218 (line in Coconut source)

class _coconut_union_TestTree(_coconut.union_base):  #241 (line in Coconut source)
    """
    data TestTree
      = forall t. IsTest t => SingleTest TestName t
      | TestGroup TestName [TestTree]
      | PlusTestOptions (OptionSet -> OptionSet) TestTree
      | forall a. WithResource (ResourceSpec a) (IO a -> TestTree)
      | AskOptions (OptionSet -> TestTree)
      | After DependencyType Expr TestTree
    """  #250 (line in Coconut source)
    __slots__ = ()  #241 (line in Coconut source)
    if TYPE_CHECKING:  #241 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[SingleTest], _coconut.typing.Type[TestGroup], _coconut.typing.Type[PlusTestOptions], _coconut.typing.Type[WithResource], _coconut.typing.Type[AskOptions], _coconut.typing.Type[After]], ...]]'  #241 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_TestTree]]'  #241 (line in Coconut source)
    else:  #241 (line in Coconut source)
        _coconut_union_variants = ('SingleTest', 'TestGroup', 'PlusTestOptions', 'WithResource', 'AskOptions', 'After')  #241 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_TestTree = _coconut.class_named(_coconut_py_str('TestTree'))(_coconut_union_TestTree)  #241 (line in Coconut source)
class SingleTest(_coconut_union_TestTree, _coconut.NamedTuple("SingleTest", [("name", 'TestName'), ("test", 'IsTest')]), _coconut.union_variant):  #251 (line in Coconut source)
    __slots__ = ()  #251 (line in Coconut source)
    _coconut_is_data = True  #251 (line in Coconut source)
    __match_args__ = ('name', 'test')  #251 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #251 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #251 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #251 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #251 (line in Coconut source)
    def __eq__(self, other):  #251 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #251 (line in Coconut source)
    def __hash__(self):  #251 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #251 (line in Coconut source)
    if not TYPE_CHECKING:  #251 (line in Coconut source)
        name: TestName  #251 (line in Coconut source)
        test: IsTest  #251 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #251 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #251 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #251 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #251 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #251 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (name, test,) = _coconut.data_field_getters(2)  #251 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #251 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('name', 'test'))  #251 (line in Coconut source)
class TestGroup(_coconut_union_TestTree, _coconut.NamedTuple("TestGroup", [("name", 'TestName'), ("trees", '_coconut.typing.Sequence[TestTree]')]), _coconut.union_variant):  #252 (line in Coconut source)
    __slots__ = ()  #252 (line in Coconut source)
    _coconut_is_data = True  #252 (line in Coconut source)
    __match_args__ = ('name', 'trees')  #252 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #252 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #252 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #252 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #252 (line in Coconut source)
    def __eq__(self, other):  #252 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #252 (line in Coconut source)
    def __hash__(self):  #252 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #252 (line in Coconut source)
    if not TYPE_CHECKING:  #252 (line in Coconut source)
        name: TestName  #252 (line in Coconut source)
        trees: _coconut.typing.Sequence[TestTree]  #252 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #252 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #252 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #252 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #252 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #252 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (name, trees,) = _coconut.data_field_getters(2)  #252 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #252 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('name', 'trees'))  #252 (line in Coconut source)
class PlusTestOptions(_coconut_union_TestTree, _coconut.NamedTuple("PlusTestOptions", [("change", '_coconut.typing.Callable[[OptionSet], OptionSet]'), ("tree", 'TestTree')]), _coconut.union_variant):  #253 (line in Coconut source)
    __slots__ = ()  #253 (line in Coconut source)
    _coconut_is_data = True  #253 (line in Coconut source)
    __match_args__ = ('change', 'tree')  #253 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #253 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #253 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #253 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #253 (line in Coconut source)
    def __eq__(self, other):  #253 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #253 (line in Coconut source)
    def __hash__(self):  #253 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #253 (line in Coconut source)
    if not TYPE_CHECKING:  #253 (line in Coconut source)
        change: _coconut.typing.Callable[[OptionSet], OptionSet]  #253 (line in Coconut source)
        tree: TestTree  #253 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #253 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #253 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #253 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #253 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #253 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (change, tree,) = _coconut.data_field_getters(2)  #253 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #253 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('change', 'tree'))  #253 (line in Coconut source)
class WithResource(_coconut_union_TestTree, _coconut.NamedTuple("WithResource", [("resource", 'ResourceSpec'), ("tree", '_coconut.typing.Callable[[IO[T.Any]], TestTree]')]), _coconut.union_variant):  #254 (line in Coconut source)
    __slots__ = ()  #254 (line in Coconut source)
    _coconut_is_data = True  #254 (line in Coconut source)
    __match_args__ = ('resource', 'tree')  #254 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #254 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #254 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #254 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #254 (line in Coconut source)
    def __eq__(self, other):  #254 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #254 (line in Coconut source)
    def __hash__(self):  #254 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #254 (line in Coconut source)
    if not TYPE_CHECKING:  #254 (line in Coconut source)
        resource: ResourceSpec  #254 (line in Coconut source)
        tree: _coconut.typing.Callable[[IO[T.Any]], TestTree]  #254 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #254 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #254 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #254 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #254 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #254 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (resource, tree,) = _coconut.data_field_getters(2)  #254 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #254 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('resource', 'tree'))  #254 (line in Coconut source)
class AskOptions(_coconut_union_TestTree, _coconut.NamedTuple("AskOptions", [("tree", '_coconut.typing.Callable[[OptionSet], TestTree]')]), _coconut.union_variant):  #255 (line in Coconut source)
    __slots__ = ()  #255 (line in Coconut source)
    _coconut_is_data = True  #255 (line in Coconut source)
    __match_args__ = ('tree',)  #255 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #255 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #255 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #255 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #255 (line in Coconut source)
    def __eq__(self, other):  #255 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #255 (line in Coconut source)
    def __hash__(self):  #255 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #255 (line in Coconut source)
    if not TYPE_CHECKING:  #255 (line in Coconut source)
        tree: _coconut.typing.Callable[[OptionSet], TestTree]  #255 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #255 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #255 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #255 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #255 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #255 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (tree,) = _coconut.data_field_getters(1)  #255 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #255 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('tree',))  #255 (line in Coconut source)
class After(_coconut_union_TestTree, _coconut.NamedTuple("After", [("dependency", 'DependencyType'), ("pattern", 'Expr'), ("tree", 'TestTree')]), _coconut.union_variant):  #256 (line in Coconut source)
    __slots__ = ()  #256 (line in Coconut source)
    _coconut_is_data = True  #256 (line in Coconut source)
    __match_args__ = ('dependency', 'pattern', 'tree')  #256 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #256 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #256 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #256 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #256 (line in Coconut source)
    def __eq__(self, other):  #256 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #256 (line in Coconut source)
    def __hash__(self):  #256 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #256 (line in Coconut source)
    if not TYPE_CHECKING:  #256 (line in Coconut source)
        dependency: DependencyType  #256 (line in Coconut source)
        pattern: Expr  #256 (line in Coconut source)
        tree: TestTree  #256 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #256 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #256 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #256 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #256 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #256 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (dependency, pattern, tree,) = _coconut.data_field_getters(3)  #256 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #256 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('dependency', 'pattern', 'tree'))  #256 (line in Coconut source)


if TYPE_CHECKING:  #241 (line in Coconut source)
    TestTree: _coconut.typing.TypeAlias = SingleTest | TestGroup | PlusTestOptions | WithResource | AskOptions | After  #241 (line in Coconut source)
else:  #241 (line in Coconut source)
    _coconut_union_TestTree.__union_variants__ = (SingleTest, TestGroup, PlusTestOptions, WithResource, AskOptions, After)  #241 (line in Coconut source)
    _coconut_union_TestTree.__union__ = _coconut_union_TestTree  #241 (line in Coconut source)
    TestTree = _coconut_union_TestTree  #241 (line in Coconut source)

def testGroup(name: TestName, trees: _coconut.typing.Iterable[TestTree]) -> TestTree:  #259 (line in Coconut source)
    """
    testGroup :: TestName -> [TestTree] -> TestTree
    """  #262 (line in Coconut source)
    return TestGroup(name, tuple(trees))  #263 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(testGroup)  #259 (line in Coconut source)


@_coconut_tco  #266 (line in Coconut source)
def _with_mode(outer: ExecutionMode, name: TestName, trees: _coconut.typing.Iterable[TestTree]) -> TestTree:  #266 (line in Coconut source)
    """A group with an execution mode, which the groups inside it don't have."""  #267 (line in Coconut source)
    def _coconut_where_in_mode_0(mode, tree):  #268 (line in Coconut source)
        return PlusTestOptions(_coconut_partial(setOption, mode), tree)  #271 (line in Coconut source)



    return _coconut_tail_call_of(_coconut_where_in_mode_0)(  #268 (line in Coconut source)
        outer, testGroup(name, map(_coconut_partial(_coconut_where_in_mode_0, Independent(InParallel())), trees)))  #269 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_with_mode)  #266 (line in Coconut source)


@_coconut_tco  #274 (line in Coconut source)
def dependentTestGroup(  #274 (line in Coconut source)
    name: TestName,  #275 (line in Coconut source)
    dependency: DependencyType,  #276 (line in Coconut source)
    trees: _coconut.typing.Iterable[TestTree]  #277 (line in Coconut source)
    ) -> TestTree:  #278 (line in Coconut source)
    """
    dependentTestGroup :: TestName -> DependencyType -> [TestTree] -> TestTree
    -- a group whose tests run in order, each depending on the one before it
    """  #282 (line in Coconut source)
    return _coconut_tail_call_of(_with_mode)(Dependent(dependency), name, trees)  #283 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(dependentTestGroup)  #274 (line in Coconut source)


@_coconut_tco  #286 (line in Coconut source)
def sequentialTestGroup(  #286 (line in Coconut source)
    name: TestName,  #287 (line in Coconut source)
    dependency: DependencyType,  #288 (line in Coconut source)
    trees: _coconut.typing.Iterable[TestTree]  #289 (line in Coconut source)
    ) -> TestTree:  #290 (line in Coconut source)
    """
    sequentialTestGroup :: TestName -> DependencyType -> [TestTree] -> TestTree
    -- an older name of dependentTestGroup
    """  #294 (line in Coconut source)
    return _coconut_tail_call_of(dependentTestGroup)(name, dependency, trees)  #295 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sequentialTestGroup)  #286 (line in Coconut source)


@_coconut_tco  #298 (line in Coconut source)
def inOrderTestGroup(name: TestName, trees: _coconut.typing.Iterable[TestTree]) -> TestTree:  #298 (line in Coconut source)
    """
    inOrderTestGroup :: TestName -> [TestTree] -> TestTree
    -- a group whose tests run in order, without depending on each other: a
    --  pattern can select some of them
    """  #303 (line in Coconut source)
    return _coconut_tail_call_of(_with_mode)(Independent(NonParallel()), name, trees)  #304 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(inOrderTestGroup)  #298 (line in Coconut source)


def after_(dependency: DependencyType, pattern: Expr, tree: TestTree) -> TestTree:  #307 (line in Coconut source)
    """
    after_ :: DependencyType -> Expr -> TestTree -> TestTree
    """  #310 (line in Coconut source)
    return After(dependency, pattern, tree)  #311 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(after_)  #307 (line in Coconut source)


@_coconut_tco  #314 (line in Coconut source)
def after(dependency: DependencyType, pattern: str, tree: TestTree) -> TestTree:  #314 (line in Coconut source)
    """
    after :: DependencyType -> String -> TestTree -> TestTree
    -- runs tree after the tests that match a pattern
    """  #318 (line in Coconut source)
    _coconut_case_match_to_0 = parseExpr(pattern)  #319 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #320 (line in Coconut source)
    if TYPE_CHECKING:  #320 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #320 (line in Coconut source)
        _coconut_match_set_name_e = _coconut_sentinel  #320 (line in Coconut source)
        e = _coconut_sentinel  #320 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #320 (line in Coconut source)
        _coconut_match_temp_0 = _coconut_match_fields(_coconut_case_match_to_0, Just, 'Just', 1)  # type: _coconut_matched_fields  #320 (line in Coconut source)
        if _coconut_match_temp_0 is not None:  #320 (line in Coconut source)
            _coconut_match_set_name_e = _coconut_match_temp_0[0]  #320 (line in Coconut source)
            _coconut_case_match_check_0 = True  #320 (line in Coconut source)
    if _coconut_case_match_check_0:  #320 (line in Coconut source)
        e = _coconut_match_set_name_e  #320 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #320 (line in Coconut source)
        return After(dependency, e, tree)  #320 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #321 (line in Coconut source)
        if TYPE_CHECKING:  #321 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #321 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #321 (line in Coconut source)
            _coconut_match_temp_1 = _coconut_match_fields(_coconut_case_match_to_0, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #321 (line in Coconut source)
            if _coconut_match_temp_1 is not None:  #321 (line in Coconut source)
                _coconut_case_match_check_0 = True  #321 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #321 (line in Coconut source)
            return _coconut_tail_call_of(error)(f"Could not parse pattern {pattern!r}")  #321 (line in Coconut source)


    # Folding trees:


    if _coconut_case_match_check_0 is False:  #319 (line in Coconut source)
        if TYPE_CHECKING:  #319 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #319 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Just, 1)[0] or Just) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #319 (line in Coconut source)
                _coconut.match_already_handled()  #319 (line in Coconut source)
            else:  #319 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_0)  #319 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_0)  #319 (line in Coconut source)

    raise _coconut_MatchError('match parseExpr(pattern):', _coconut_case_match_to_0)  #319 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(after)  #314 (line in Coconut source)


class TreeFold(_coconut.NamedTuple("TreeFold", [("foldSingle", '_coconut.typing.Callable[[OptionSet, TestName, T.Any], T.Any]'), ("foldGroup", '_coconut.typing.Callable[[OptionSet, TestName, T.List[T.Any]], T.Any]'), ("foldResource", '_coconut.typing.Callable[[OptionSet, ResourceSpec, _coconut.typing.Callable[[IO[T.Any]], T.Any]], T.Any]'), ("foldAfter", '_coconut.typing.Callable[[OptionSet, DependencyType, Expr, T.Any], T.Any]')])):  #327 (line in Coconut source)
    """
    data TreeFold b = TreeFold
      { foldSingle :: forall t. IsTest t => OptionSet -> TestName -> t -> b
      , foldGroup :: OptionSet -> TestName -> [b] -> b
      , foldResource :: forall a. OptionSet -> ResourceSpec a -> (IO a -> b) -> b
      , foldAfter :: OptionSet -> DependencyType -> Expr -> b -> b }
    -- an algebra for foldTestTree. Change trivialFold with _replace
    """  #340 (line in Coconut source)


    #: what a tree uses for its resources when it's not being run
    __slots__ = ()  #327 (line in Coconut source)
    _coconut_is_data = True  #327 (line in Coconut source)
    __match_args__ = ('foldSingle', 'foldGroup', 'foldResource', 'foldAfter')  #327 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #327 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #327 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #327 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #327 (line in Coconut source)
    def __eq__(self, other):  #327 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #327 (line in Coconut source)
    def __hash__(self):  #327 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #327 (line in Coconut source)
    if not TYPE_CHECKING:  #327 (line in Coconut source)
        foldSingle: _coconut.typing.Callable[[OptionSet, TestName, T.Any], T.Any]  #327 (line in Coconut source)
        foldGroup: _coconut.typing.Callable[[OptionSet, TestName, T.List[T.Any]], T.Any]  #327 (line in Coconut source)
        foldResource: _coconut.typing.Callable[[OptionSet, ResourceSpec, _coconut.typing.Callable[[IO[T.Any]], T.Any]], T.Any]  #327 (line in Coconut source)
        foldAfter: _coconut.typing.Callable[[OptionSet, DependencyType, Expr, T.Any], T.Any]  #327 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #327 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #327 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #327 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #327 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #327 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (foldSingle, foldGroup, foldResource, foldAfter,) = _coconut.data_field_getters(4)  #327 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #327 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('foldSingle', 'foldGroup', 'foldResource', 'foldAfter'))  #327 (line in Coconut source)

_not_running: IO[T.Any] = throwIO(NotRunningTests())  #344 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #344 (line in Coconut source)

#: trivialFold :: Monoid b => TreeFold b
trivialFold = TreeFold(  #347 (line in Coconut source)
    lambda *_: mempty,  #348 (line in Coconut source)
    lambda _options, _name, xs: mconcat(xs),  #349 (line in Coconut source)
    lambda _options, _resource, func: func(_not_running),  #350 (line in Coconut source)
    lambda _options, _dependency, _pattern, x: x)  #351 (line in Coconut source)


@_coconut_tco  #355 (line in Coconut source)
def foldTestTree(fold: TreeFold, options: OptionSet, tree: TestTree) -> T.Any:  #355 (line in Coconut source)
    """
    foldTestTree :: Monoid b => TreeFold b -> OptionSet -> TestTree -> b
    -- folds the tests that the options' pattern selects
    """  #359 (line in Coconut source)
    return _coconut_tail_call_of(foldTestTree0)(mempty, fold, options, tree)  #360 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(foldTestTree)  #355 (line in Coconut source)


@_coconut_tco  #363 (line in Coconut source)
def foldTestTree0(  #363 (line in Coconut source)
    empty: T.Any,  #364 (line in Coconut source)
    fold: TreeFold,  #365 (line in Coconut source)
    options: OptionSet,  #366 (line in Coconut source)
    tree: TestTree  #367 (line in Coconut source)
    ) -> T.Any:  #368 (line in Coconut source)
    """
    foldTestTree0 :: b -> TreeFold b -> OptionSet -> TestTree -> b
    -- foldTestTree, with the result for a tree without any tests
    """  #372 (line in Coconut source)
    return _coconut_tail_call_of(maybe)(empty, _coconut_partial(_fold_selected, fold), _select(False, _located(options, (), tree))[1])  #373 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(foldTestTree0)  #363 (line in Coconut source)


class _coconut_union__Located(_coconut.union_base):  #376 (line in Coconut source)
    """A tree in which each node has its options and path, and options aren't changed or asked for any more."""  #377 (line in Coconut source)
    __slots__ = ()  #376 (line in Coconut source)
    if TYPE_CHECKING:  #376 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[_Test], _coconut.typing.Type[_Group], _coconut.typing.Type[_Resource], _coconut.typing.Type[_After]], ...]]'  #376 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union__Located]]'  #376 (line in Coconut source)
    else:  #376 (line in Coconut source)
        _coconut_union_variants = ('_Test', '_Group', '_Resource', '_After')  #376 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union__Located = _coconut.class_named(_coconut_py_str('_Located'))(_coconut_union__Located)  #376 (line in Coconut source)
class _Test(_coconut_union__Located, _coconut.NamedTuple("_Test", [("options", 'OptionSet'), ("path", 'Path'), ("test", 'T.Any')]), _coconut.union_variant):  #378 (line in Coconut source)
    __slots__ = ()  #378 (line in Coconut source)
    _coconut_is_data = True  #378 (line in Coconut source)
    __match_args__ = ('options', 'path', 'test')  #378 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #378 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #378 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #378 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #378 (line in Coconut source)
    def __eq__(self, other):  #378 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #378 (line in Coconut source)
    def __hash__(self):  #378 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #378 (line in Coconut source)
    if not TYPE_CHECKING:  #378 (line in Coconut source)
        options: OptionSet  #378 (line in Coconut source)
        path: Path  #378 (line in Coconut source)
        test: T.Any  #378 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #378 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #378 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #378 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #378 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #378 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (options, path, test,) = _coconut.data_field_getters(3)  #378 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #378 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('options', 'path', 'test'))  #378 (line in Coconut source)
class _Group(_coconut_union__Located, _coconut.NamedTuple("_Group", [("options", 'OptionSet'), ("path", 'Path'), ("name", 'str'), ("trees", '_coconut.typing.Sequence[_Located]')]), _coconut.union_variant):  #379 (line in Coconut source)
    __slots__ = ()  #379 (line in Coconut source)
    _coconut_is_data = True  #379 (line in Coconut source)
    __match_args__ = ('options', 'path', 'name', 'trees')  #379 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #379 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #379 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #379 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #379 (line in Coconut source)
    def __eq__(self, other):  #379 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #379 (line in Coconut source)
    def __hash__(self):  #379 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #379 (line in Coconut source)
    if not TYPE_CHECKING:  #379 (line in Coconut source)
        options: OptionSet  #379 (line in Coconut source)
        path: Path  #379 (line in Coconut source)
        name: str  #379 (line in Coconut source)
        trees: _coconut.typing.Sequence[_Located]  #379 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #379 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #379 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #379 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #379 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #379 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (options, path, name, trees,) = _coconut.data_field_getters(4)  #379 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #379 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('options', 'path', 'name', 'trees'))  #379 (line in Coconut source)

class _Resource(_coconut_union__Located, _coconut.NamedTuple("_Resource", [("options", 'OptionSet'), ("resource", 'ResourceSpec'), ("tree", '_coconut.typing.Callable[[IO[T.Any]], _Located]')]), _coconut.union_variant):  #381 (line in Coconut source)
    __slots__ = ()  #381 (line in Coconut source)
    _coconut_is_data = True  #381 (line in Coconut source)
    __match_args__ = ('options', 'resource', 'tree')  #381 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #381 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #381 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #381 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #381 (line in Coconut source)
    def __eq__(self, other):  #381 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #381 (line in Coconut source)
    def __hash__(self):  #381 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #381 (line in Coconut source)
    if not TYPE_CHECKING:  #381 (line in Coconut source)
        options: OptionSet  #381 (line in Coconut source)
        resource: ResourceSpec  #381 (line in Coconut source)
        tree: _coconut.typing.Callable[[IO[T.Any]], _Located]  #381 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #381 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #381 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #381 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #381 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #381 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (options, resource, tree,) = _coconut.data_field_getters(3)  #381 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #381 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('options', 'resource', 'tree'))  #381 (line in Coconut source)

class _After(_coconut_union__Located, _coconut.NamedTuple("_After", [("options", 'OptionSet'), ("dependency", 'DependencyType'), ("pattern", 'Expr'), ("tree", '_Located')]), _coconut.union_variant):  #387 (line in Coconut source)
    __slots__ = ()  #387 (line in Coconut source)
    _coconut_is_data = True  #387 (line in Coconut source)
    __match_args__ = ('options', 'dependency', 'pattern', 'tree')  #387 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #387 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #387 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #387 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #387 (line in Coconut source)
    def __eq__(self, other):  #387 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #387 (line in Coconut source)
    def __hash__(self):  #387 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #387 (line in Coconut source)
    if not TYPE_CHECKING:  #387 (line in Coconut source)
        options: OptionSet  #387 (line in Coconut source)
        dependency: DependencyType  #387 (line in Coconut source)
        pattern: Expr  #387 (line in Coconut source)
        tree: _Located  #387 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #387 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #387 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #387 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #387 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #387 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (options, dependency, pattern, tree,) = _coconut.data_field_getters(4)  #387 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #387 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('options', 'dependency', 'pattern', 'tree'))  #387 (line in Coconut source)


if TYPE_CHECKING:  #376 (line in Coconut source)
    _Located: _coconut.typing.TypeAlias = _Test | _Group | _Resource | _After  #376 (line in Coconut source)
else:  #376 (line in Coconut source)
    _coconut_union__Located.__union_variants__ = (_Test, _Group, _Resource, _After)  #376 (line in Coconut source)
    _coconut_union__Located.__union__ = _coconut_union__Located  #376 (line in Coconut source)
    _Located = _coconut_union__Located  #376 (line in Coconut source)

if TYPE_CHECKING:  #395 (line in Coconut source)
    @_coconut_tco  #395 (line in Coconut source)
    def _located(options: OptionSet, path: Path, tree: TestTree) -> _Located:  #395 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #395 (line in Coconut source)
            if _coconut.isinstance(tree, SingleTest) or _coconut.isinstance(tree, TestGroup) or _coconut.isinstance(tree, PlusTestOptions) or _coconut.isinstance(tree, WithResource) or _coconut.isinstance(tree, AskOptions) or _coconut.isinstance(tree, After):  #395 (line in Coconut source)
                pass  #395 (line in Coconut source)
            else:  #395 (line in Coconut source)
                _coconut.match_must_be_total(tree)  #395 (line in Coconut source)
        if _coconut.isinstance(tree, SingleTest):  #397 (line in Coconut source)
            _coconut_case_name_0 = tree.name  #397 (line in Coconut source)
            test = tree.test  #397 (line in Coconut source)
            return _Test(options, (*path, _coconut_case_name_0), test)  #397 (line in Coconut source)
        if _coconut.isinstance(tree, TestGroup):  #398 (line in Coconut source)
            _coconut_case_name_1 = tree.name  #398 (line in Coconut source)
            trees = tree.trees  #398 (line in Coconut source)
            inside = (*path, _coconut_case_name_1)  #399 (line in Coconut source)
            return _Group(options, inside, _coconut_case_name_1, [_located(options, inside, t) for t in trees])  #400 (line in Coconut source)
        if _coconut.isinstance(tree, PlusTestOptions):  #404 (line in Coconut source)
            change = tree.change  #404 (line in Coconut source)
            _coconut_case_tree_0 = tree.tree  #404 (line in Coconut source)
            return _located(change(options), path, _coconut_case_tree_0)  #405 (line in Coconut source)
        if _coconut.isinstance(tree, WithResource):  #406 (line in Coconut source)
            resource = tree.resource  #406 (line in Coconut source)
            _coconut_case_tree_1 = tree.tree  #406 (line in Coconut source)
            return _Resource(options, resource, lambda get: _located(options, path, _coconut_case_tree_1(get)))  #407 (line in Coconut source)
        if _coconut.isinstance(tree, AskOptions):  #408 (line in Coconut source)
            _coconut_case_tree_2 = tree.tree  #408 (line in Coconut source)
            return _located(options, path, _coconut_case_tree_2(options))  #408 (line in Coconut source)
        if _coconut.isinstance(tree, After):  #409 (line in Coconut source)
            dependency = tree.dependency  #409 (line in Coconut source)
            pattern = tree.pattern  #409 (line in Coconut source)
            _coconut_case_tree_3 = tree.tree  #409 (line in Coconut source)
            return _After(options, dependency, pattern, _located(options, path, _coconut_case_tree_3))  #410 (line in Coconut source)


        raise _coconut.NotImplementedError  #395 (line in Coconut source)
else:  #395 (line in Coconut source)
    @_coconut_tco  #395 (line in Coconut source)
    @_coconut_match_params('3 options, path, tree', {"options": 'OptionSet', "path": 'Path', "tree": 'TestTree', "return": '_Located'})  #395 (line in Coconut source)
    def _located(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #395 (line in Coconut source)

        def _coconut_mock_0(*_coconut_match_args, **_coconut_match_kwargs):  # type: (...) -> _coconut.typing.Any  #395 (line in Coconut source)
            return (_coconut_match_args, _coconut_match_kwargs,)  #395 (line in Coconut source)
        while True:  #395 (line in Coconut source)
            _coconut_match_check_0 = False  # type: _coconut.bool  #395 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #395 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #395 (line in Coconut source)
            if not _coconut_match_check_0:  #397 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("options" not in _coconut_match_kwargs) and ("path" not in _coconut_match_kwargs):  #397 (line in Coconut source)
                    _coconut_match_set_name_options = _coconut_match_args[0]  #397 (line in Coconut source)
                    _coconut_match_set_name_path = _coconut_match_args[1]  #397 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_args[2]  #397 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_2, SingleTest):  #397 (line in Coconut source)
                        _coconut_match_temp_3 = _coconut_match_temp_2 if _coconut_type(_coconut_match_temp_2) is SingleTest and _coconut.len(_coconut_match_temp_2) == 2 else _coconut_match_data_fields(_coconut_match_temp_2, SingleTest, 'SingleTest', 2)  #397 (line in Coconut source)
                        if _coconut_match_temp_3 is not None:  #397 (line in Coconut source)
                            _coconut_match_set_name_name = _coconut_match_temp_3[0]  #397 (line in Coconut source)
                            _coconut_match_set_name_test = _coconut_match_temp_3[1]  #397 (line in Coconut source)
                            if not _coconut_match_kwargs:  #397 (line in Coconut source)
                                _coconut_match_check_0 = True  #397 (line in Coconut source)
                if _coconut_match_check_0:  #397 (line in Coconut source)
                    options = _coconut_match_set_name_options  #397 (line in Coconut source)
                    path = _coconut_match_set_name_path  #397 (line in Coconut source)
                    name = _coconut_match_set_name_name  #397 (line in Coconut source)
                    test = _coconut_match_set_name_test  #397 (line in Coconut source)

                    return _Test(options, (*path, name), test)  #397 (line in Coconut source)

            if not _coconut_match_check_0:  #398 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("options" not in _coconut_match_kwargs) and ("path" not in _coconut_match_kwargs):  #398 (line in Coconut source)
                    _coconut_match_set_name_options = _coconut_match_args[0]  #398 (line in Coconut source)
                    _coconut_match_set_name_path = _coconut_match_args[1]  #398 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_args[2]  #398 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_4, TestGroup):  #398 (line in Coconut source)
                        _coconut_match_temp_5 = _coconut_match_temp_4 if _coconut_type(_coconut_match_temp_4) is TestGroup and _coconut.len(_coconut_match_temp_4) == 2 else _coconut_match_data_fields(_coconut_match_temp_4, TestGroup, 'TestGroup', 2)  #398 (line in Coconut source)
                        if _coconut_match_temp_5 is not None:  #398 (line in Coconut source)
                            _coconut_match_set_name_name = _coconut_match_temp_5[0]  #398 (line in Coconut source)
                            _coconut_match_set_name_trees = _coconut_match_temp_5[1]  #398 (line in Coconut source)
                            if not _coconut_match_kwargs:  #398 (line in Coconut source)
                                _coconut_match_check_0 = True  #398 (line in Coconut source)
                if _coconut_match_check_0:  #398 (line in Coconut source)
                    options = _coconut_match_set_name_options  #398 (line in Coconut source)
                    path = _coconut_match_set_name_path  #398 (line in Coconut source)
                    name = _coconut_match_set_name_name  #398 (line in Coconut source)
                    trees = _coconut_match_set_name_trees  #398 (line in Coconut source)

                    inside = (*path, name)  #399 (line in Coconut source)
                    return _Group(options, inside, name, [_located(options, inside, t) for t in trees])  #400 (line in Coconut source)

            if not _coconut_match_check_0:  #401 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("options" not in _coconut_match_kwargs) and ("path" not in _coconut_match_kwargs):  #401 (line in Coconut source)
                    _coconut_match_set_name_options = _coconut_match_args[0]  #401 (line in Coconut source)
                    _coconut_match_set_name_path = _coconut_match_args[1]  #401 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_args[2]  #401 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_6, PlusTestOptions):  #401 (line in Coconut source)
                        _coconut_match_temp_7 = _coconut_match_temp_6 if _coconut_type(_coconut_match_temp_6) is PlusTestOptions and _coconut.len(_coconut_match_temp_6) == 2 else _coconut_match_data_fields(_coconut_match_temp_6, PlusTestOptions, 'PlusTestOptions', 2)  #401 (line in Coconut source)
                        if _coconut_match_temp_7 is not None:  #401 (line in Coconut source)
                            _coconut_match_set_name_change = _coconut_match_temp_7[0]  #401 (line in Coconut source)
                            _coconut_match_set_name_tree = _coconut_match_temp_7[1]  #401 (line in Coconut source)
                            if not _coconut_match_kwargs:  #401 (line in Coconut source)
                                _coconut_match_check_0 = True  #401 (line in Coconut source)
                if _coconut_match_check_0:  #401 (line in Coconut source)
                    options = _coconut_match_set_name_options  #401 (line in Coconut source)
                    path = _coconut_match_set_name_path  #401 (line in Coconut source)
                    change = _coconut_match_set_name_change  #401 (line in Coconut source)
                    tree = _coconut_match_set_name_tree  #401 (line in Coconut source)

                    try:  #405 (line in Coconut source)
                        _coconut_tre_check_0 = _located is _coconut_recursive_func_0  #405 (line in Coconut source)
                    except _coconut.NameError:  #405 (line in Coconut source)
                        _coconut_tre_check_0 = False  #405 (line in Coconut source)
                    if not TYPE_CHECKING and _coconut_tre_check_0:  #405 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_0(change(options), path, tree)  #401 (line in Coconut source)
                        continue  #401 (line in Coconut source)
                    else:  #405 (line in Coconut source)
                        return _coconut_tail_call_of(_located)(change(options), path, tree)  #405 (line in Coconut source)


            if not _coconut_match_check_0:  #406 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("options" not in _coconut_match_kwargs) and ("path" not in _coconut_match_kwargs):  #406 (line in Coconut source)
                    _coconut_match_set_name_options = _coconut_match_args[0]  #406 (line in Coconut source)
                    _coconut_match_set_name_path = _coconut_match_args[1]  #406 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_args[2]  #406 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_8, WithResource):  #406 (line in Coconut source)
                        _coconut_match_temp_9 = _coconut_match_temp_8 if _coconut_type(_coconut_match_temp_8) is WithResource and _coconut.len(_coconut_match_temp_8) == 2 else _coconut_match_data_fields(_coconut_match_temp_8, WithResource, 'WithResource', 2)  #406 (line in Coconut source)
                        if _coconut_match_temp_9 is not None:  #406 (line in Coconut source)
                            _coconut_match_set_name_resource = _coconut_match_temp_9[0]  #406 (line in Coconut source)
                            _coconut_match_set_name_tree = _coconut_match_temp_9[1]  #406 (line in Coconut source)
                            if not _coconut_match_kwargs:  #406 (line in Coconut source)
                                _coconut_match_check_0 = True  #406 (line in Coconut source)
                if _coconut_match_check_0:  #406 (line in Coconut source)
                    options = _coconut_match_set_name_options  #406 (line in Coconut source)
                    path = _coconut_match_set_name_path  #406 (line in Coconut source)
                    resource = _coconut_match_set_name_resource  #406 (line in Coconut source)
                    tree = _coconut_match_set_name_tree  #406 (line in Coconut source)

                    return _Resource(options, resource, lambda get: _located(options, path, tree(get)))  #407 (line in Coconut source)

            if not _coconut_match_check_0:  #408 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("options" not in _coconut_match_kwargs) and ("path" not in _coconut_match_kwargs):  #408 (line in Coconut source)
                    _coconut_match_set_name_options = _coconut_match_args[0]  #408 (line in Coconut source)
                    _coconut_match_set_name_path = _coconut_match_args[1]  #408 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_args[2]  #408 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_10, AskOptions):  #408 (line in Coconut source)
                        _coconut_match_temp_11 = _coconut_match_temp_10 if _coconut_type(_coconut_match_temp_10) is AskOptions and _coconut.len(_coconut_match_temp_10) == 1 else _coconut_match_data_fields(_coconut_match_temp_10, AskOptions, 'AskOptions', 1)  #408 (line in Coconut source)
                        if _coconut_match_temp_11 is not None:  #408 (line in Coconut source)
                            _coconut_match_set_name_tree = _coconut_match_temp_11[0]  #408 (line in Coconut source)
                            if not _coconut_match_kwargs:  #408 (line in Coconut source)
                                _coconut_match_check_0 = True  #408 (line in Coconut source)
                if _coconut_match_check_0:  #408 (line in Coconut source)
                    options = _coconut_match_set_name_options  #408 (line in Coconut source)
                    path = _coconut_match_set_name_path  #408 (line in Coconut source)
                    tree = _coconut_match_set_name_tree  #408 (line in Coconut source)

                    return _coconut_tail_call_of(_located)(options, path, tree(options))  #408 (line in Coconut source)

            if not _coconut_match_check_0:  #409 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("options" not in _coconut_match_kwargs) and ("path" not in _coconut_match_kwargs):  #409 (line in Coconut source)
                    _coconut_match_set_name_options = _coconut_match_args[0]  #409 (line in Coconut source)
                    _coconut_match_set_name_path = _coconut_match_args[1]  #409 (line in Coconut source)
                    _coconut_match_temp_12 = _coconut_match_args[2]  #409 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_12, After):  #409 (line in Coconut source)
                        _coconut_match_temp_13 = _coconut_match_temp_12 if _coconut_type(_coconut_match_temp_12) is After and _coconut.len(_coconut_match_temp_12) == 3 else _coconut_match_data_fields(_coconut_match_temp_12, After, 'After', 3)  #409 (line in Coconut source)
                        if _coconut_match_temp_13 is not None:  #409 (line in Coconut source)
                            _coconut_match_set_name_dependency = _coconut_match_temp_13[0]  #409 (line in Coconut source)
                            _coconut_match_set_name_pattern = _coconut_match_temp_13[1]  #409 (line in Coconut source)
                            _coconut_match_set_name_tree = _coconut_match_temp_13[2]  #409 (line in Coconut source)
                            if not _coconut_match_kwargs:  #409 (line in Coconut source)
                                _coconut_match_check_0 = True  #409 (line in Coconut source)
                if _coconut_match_check_0:  #409 (line in Coconut source)
                    options = _coconut_match_set_name_options  #409 (line in Coconut source)
                    path = _coconut_match_set_name_path  #409 (line in Coconut source)
                    dependency = _coconut_match_set_name_dependency  #409 (line in Coconut source)
                    pattern = _coconut_match_set_name_pattern  #409 (line in Coconut source)
                    tree = _coconut_match_set_name_tree  #409 (line in Coconut source)

                    return _After(options, dependency, pattern, _located(options, path, tree))  #410 (line in Coconut source)



            if _coconut_match_check_0 is False:  #395 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def _located', _coconut_match_args, _coconut_match_kwargs)  #395 (line in Coconut source)
            return None  #395 (line in Coconut source)

    _coconut_recursive_func_0 = _located  #395 (line in Coconut source)



if TYPE_CHECKING:  #413 (line in Coconut source)
    _Selected = _coconut.TypeAliasType("_Selected", '(_coconut.typing.Tuple[bool, Maybe[_Located]])')  # type: _coconut.typing.TypeAlias  #413 (line in Coconut source)
else:  #413 (line in Coconut source)
    _Selected = _coconut_type_alias('_Selected', '(_coconut.typing.Tuple[bool, Maybe[_Located]])', _coconut.globals())  #413 (line in Coconut source)



if TYPE_CHECKING:  #416 (line in Coconut source)
    def _select(forced: bool, tree: _Located) -> _Selected:  #416 (line in Coconut source)
        """
    Whether any test in a tree is selected, and the tree with only those that
    are. If forced, all of them are, since a selected test depends on them.
    """  #416 (line in Coconut source)

        if _coconut.isinstance(tree, _Test):  #422 (line in Coconut source)
            _coconut_case_tree_4 = tree  #422 (line in Coconut source)
            _coconut_case_selected_0 = forced or testPatternMatches(  #423 (line in Coconut source)
                lookupOption(TestPattern, _coconut_case_tree_4.options), _coconut_case_tree_4.path)  #424 (line in Coconut source)
            return (_coconut_case_selected_0, Just(_coconut_case_tree_4) if _coconut_case_selected_0 else nothing)  #426 (line in Coconut source)
        if _coconut.isinstance(tree, _Group):  #427 (line in Coconut source)
            _coconut_case_options_0 = tree.options  #427 (line in Coconut source)
            path = tree.path  #427 (line in Coconut source)
            name = tree.name  #427 (line in Coconut source)
            trees = tree.trees  #427 (line in Coconut source)
            any_selected, _coconut_case_chosen_0 = _select_all(  #428 (line in Coconut source)
                forced, lookupOption(ExecutionMode, _coconut_case_options_0), trees)  #429 (line in Coconut source)
            return (any_selected, Just(_Group(_coconut_case_options_0, path, name, _coconut_case_chosen_0)) if _coconut_case_chosen_0 else nothing)  #431 (line in Coconut source)
        if _coconut.isinstance(tree, _Resource):  #432 (line in Coconut source)
            _coconut_case_options_1 = tree.options  #432 (line in Coconut source)
            resource = tree.resource  #432 (line in Coconut source)
            _coconut_case_tree_5 = tree.tree  #432 (line in Coconut source)
            _coconut_case_selected_1, _coconut_case_chosen_1 = _select(forced, _coconut_case_tree_5(_not_running))  #433 (line in Coconut source)
            return (_coconut_case_selected_1, (fmap)(const(_Resource(  #434 (line in Coconut source)
                _coconut_case_options_1, resource, lambda get: _just(_select(forced, _coconut_case_tree_5(get))[1]))), _coconut_case_chosen_1))  #435 (line in Coconut source)
        if _coconut.isinstance(tree, _After):  #437 (line in Coconut source)
            _coconut_case_options_2 = tree.options  #437 (line in Coconut source)
            dependency = tree.dependency  #437 (line in Coconut source)
            pattern = tree.pattern  #437 (line in Coconut source)
            _coconut_case_tree_6 = tree.tree  #437 (line in Coconut source)
            _coconut_case_selected_2, _coconut_case_chosen_2 = _select(forced, _coconut_case_tree_6)  #438 (line in Coconut source)
            return (_coconut_case_selected_2, (fmap)(_coconut_partial(_After, _coconut_case_options_2, dependency, pattern), _coconut_case_chosen_2))  #439 (line in Coconut source)


        raise _coconut.NotImplementedError  #416 (line in Coconut source)
else:  #416 (line in Coconut source)
    @_coconut_match_params('0 forced, tree', {"forced": 'bool', "tree": '_Located', "return": '_Selected'})  #416 (line in Coconut source)
    def _select(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #416 (line in Coconut source)
        """
    Whether any test in a tree is selected, and the tree with only those that
    are. If forced, all of them are, since a selected test depends on them.
    """  #416 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #416 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #416 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #416 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #416 (line in Coconut source)
        if not _coconut_match_check_1:  #422 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #422 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("forced" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("tree" in _coconut_match_kwargs)):  #422 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("forced")  #422 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("tree")  #422 (line in Coconut source)
                _coconut_match_set_name_forced = _coconut_match_temp_14  #422 (line in Coconut source)
                if (_coconut.isinstance)(_coconut_match_temp_15, _Test):  #422 (line in Coconut source)
                    _coconut_match_set_name_tree = _coconut_match_temp_15  #422 (line in Coconut source)
                    if not _coconut_match_kwargs:  #422 (line in Coconut source)
                        _coconut_match_check_1 = True  #422 (line in Coconut source)
            if _coconut_match_check_1:  #422 (line in Coconut source)
                forced = _coconut_match_set_name_forced  #422 (line in Coconut source)
                tree = _coconut_match_set_name_tree  #422 (line in Coconut source)

                selected = forced or testPatternMatches(  #423 (line in Coconut source)
                    lookupOption(TestPattern, tree.options), tree.path)  #424 (line in Coconut source)
                return (selected, Just(tree) if selected else nothing)  #426 (line in Coconut source)

        if not _coconut_match_check_1:  #427 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #427 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("forced" not in _coconut_match_kwargs):  #427 (line in Coconut source)
                _coconut_match_set_name_forced = _coconut_match_args[0]  #427 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_match_args[1]  #427 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_16, _Group):  #427 (line in Coconut source)
                    _coconut_match_temp_17 = _coconut_match_temp_16 if _coconut_type(_coconut_match_temp_16) is _Group and _coconut.len(_coconut_match_temp_16) == 4 else _coconut_match_data_fields(_coconut_match_temp_16, _Group, '_Group', 4)  #427 (line in Coconut source)
                    if _coconut_match_temp_17 is not None:  #427 (line in Coconut source)
                        _coconut_match_set_name_options = _coconut_match_temp_17[0]  #427 (line in Coconut source)
                        _coconut_match_set_name_path = _coconut_match_temp_17[1]  #427 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_17[2]  #427 (line in Coconut source)
                        _coconut_match_set_name_trees = _coconut_match_temp_17[3]  #427 (line in Coconut source)
                        if not _coconut_match_kwargs:  #427 (line in Coconut source)
                            _coconut_match_check_1 = True  #427 (line in Coconut source)
            if _coconut_match_check_1:  #427 (line in Coconut source)
                forced = _coconut_match_set_name_forced  #427 (line in Coconut source)
                options = _coconut_match_set_name_options  #427 (line in Coconut source)
                path = _coconut_match_set_name_path  #427 (line in Coconut source)
                name = _coconut_match_set_name_name  #427 (line in Coconut source)
                trees = _coconut_match_set_name_trees  #427 (line in Coconut source)

                any_selected, chosen = _select_all(  #428 (line in Coconut source)
                    forced, lookupOption(ExecutionMode, options), trees)  #429 (line in Coconut source)
                return (any_selected, Just(_Group(options, path, name, chosen)) if chosen else nothing)  #431 (line in Coconut source)

        if not _coconut_match_check_1:  #432 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #432 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("forced" not in _coconut_match_kwargs):  #432 (line in Coconut source)
                _coconut_match_set_name_forced = _coconut_match_args[0]  #432 (line in Coconut source)
                _coconut_match_temp_18 = _coconut_match_args[1]  #432 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_18, _Resource):  #432 (line in Coconut source)
                    _coconut_match_temp_19 = _coconut_match_temp_18 if _coconut_type(_coconut_match_temp_18) is _Resource and _coconut.len(_coconut_match_temp_18) == 3 else _coconut_match_data_fields(_coconut_match_temp_18, _Resource, '_Resource', 3)  #432 (line in Coconut source)
                    if _coconut_match_temp_19 is not None:  #432 (line in Coconut source)
                        _coconut_match_set_name_options = _coconut_match_temp_19[0]  #432 (line in Coconut source)
                        _coconut_match_set_name_resource = _coconut_match_temp_19[1]  #432 (line in Coconut source)
                        _coconut_match_set_name_tree = _coconut_match_temp_19[2]  #432 (line in Coconut source)
                        if not _coconut_match_kwargs:  #432 (line in Coconut source)
                            _coconut_match_check_1 = True  #432 (line in Coconut source)
            if _coconut_match_check_1:  #432 (line in Coconut source)
                forced = _coconut_match_set_name_forced  #432 (line in Coconut source)
                options = _coconut_match_set_name_options  #432 (line in Coconut source)
                resource = _coconut_match_set_name_resource  #432 (line in Coconut source)
                tree = _coconut_match_set_name_tree  #432 (line in Coconut source)

                selected, chosen = _select(forced, tree(_not_running))  #433 (line in Coconut source)
                return (selected, (fmap)(const(_Resource(  #434 (line in Coconut source)
                    options, resource, lambda get: _just(_select(forced, tree(get))[1]))), chosen))  #435 (line in Coconut source)

        if not _coconut_match_check_1:  #437 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #437 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("forced" not in _coconut_match_kwargs):  #437 (line in Coconut source)
                _coconut_match_set_name_forced = _coconut_match_args[0]  #437 (line in Coconut source)
                _coconut_match_temp_20 = _coconut_match_args[1]  #437 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_20, _After):  #437 (line in Coconut source)
                    _coconut_match_temp_21 = _coconut_match_temp_20 if _coconut_type(_coconut_match_temp_20) is _After and _coconut.len(_coconut_match_temp_20) == 4 else _coconut_match_data_fields(_coconut_match_temp_20, _After, '_After', 4)  #437 (line in Coconut source)
                    if _coconut_match_temp_21 is not None:  #437 (line in Coconut source)
                        _coconut_match_set_name_options = _coconut_match_temp_21[0]  #437 (line in Coconut source)
                        _coconut_match_set_name_dependency = _coconut_match_temp_21[1]  #437 (line in Coconut source)
                        _coconut_match_set_name_pattern = _coconut_match_temp_21[2]  #437 (line in Coconut source)
                        _coconut_match_set_name_tree = _coconut_match_temp_21[3]  #437 (line in Coconut source)
                        if not _coconut_match_kwargs:  #437 (line in Coconut source)
                            _coconut_match_check_1 = True  #437 (line in Coconut source)
            if _coconut_match_check_1:  #437 (line in Coconut source)
                forced = _coconut_match_set_name_forced  #437 (line in Coconut source)
                options = _coconut_match_set_name_options  #437 (line in Coconut source)
                dependency = _coconut_match_set_name_dependency  #437 (line in Coconut source)
                pattern = _coconut_match_set_name_pattern  #437 (line in Coconut source)
                tree = _coconut_match_set_name_tree  #437 (line in Coconut source)

                selected, chosen = _select(forced, tree)  #438 (line in Coconut source)
                return (selected, (fmap)(_coconut_partial(_After, options, dependency, pattern), chosen))  #439 (line in Coconut source)



        if _coconut_match_check_1 is False:  #416 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _select', _coconut_match_args, _coconut_match_kwargs)  #416 (line in Coconut source)




@_coconut_tco  #442 (line in Coconut source)
def _just(tree: Maybe[_Located]) -> _Located:  #442 (line in Coconut source)
    return _coconut_tail_call_of(maybe)(  #442 (line in Coconut source)
        _Group(OptionSet(), (), "", ()), ident, tree)  #443 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_just)  #442 (line in Coconut source)


if TYPE_CHECKING:  #447 (line in Coconut source)
    def _select_all(forced: bool, mode: ExecutionMode, trees: _coconut.typing.Sequence[_Located]) -> (_coconut.typing.Tuple[bool, T.List[_Located]]):  #447 (line in Coconut source)
        """_select for the trees in a group."""  #447 (line in Coconut source)

        if _coconut.isinstance(mode, Dependent):  #454 (line in Coconut source)
            # (from the last to the first, since each depends on those before it)
            _coconut_case_results_0 = list(scan(  #456 (line in Coconut source)
                lambda acc, tree: _select(acc[0], tree),  #457 (line in Coconut source)
                reversed(trees),  #458 (line in Coconut source)
                (forced, T.cast(Maybe[_Located], nothing))))  #459 (line in Coconut source)
            return (_coconut_case_results_0[-1][0], _chosen(reversed(_coconut_case_results_0)))  #461 (line in Coconut source)
        _coconut_case_results_1 = [_select(forced, tree) for tree in trees]  #463 (line in Coconut source)
        return (any((selected for selected, _ in _coconut_case_results_1)), _chosen(_coconut_case_results_1))  #464 (line in Coconut source)


else:  #447 (line in Coconut source)
    @_coconut_match_params('2 forced, mode, trees', {"forced": 'bool', "mode": 'ExecutionMode', "trees": '_coconut.typing.Sequence[_Located]', "return": '(_coconut.typing.Tuple[bool, T.List[_Located]])'})  #447 (line in Coconut source)
    def _select_all(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #447 (line in Coconut source)
        """_select for the trees in a group."""  #447 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #447 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #447 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #447 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #447 (line in Coconut source)
        if not _coconut_match_check_2:  #454 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #454 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("forced" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("trees" in _coconut_match_kwargs)):  #454 (line in Coconut source)
                _coconut_match_set_name_forced = _coconut_match_args[0]  #454 (line in Coconut source)
                _coconut_match_temp_22 = _coconut_match_args[1]  #454 (line in Coconut source)
                _coconut_match_temp_23 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("trees")  #454 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_22, Dependent):  #454 (line in Coconut source)
                    _coconut_match_temp_24 = _coconut_match_data_fields(_coconut_match_temp_22, Dependent, 'Dependent', 1)  #454 (line in Coconut source)
                    _coconut_match_set_name_trees = _coconut_match_temp_23  #454 (line in Coconut source)
                    if _coconut_match_temp_24 is not None:  #454 (line in Coconut source)
                        if not _coconut_match_kwargs:  #454 (line in Coconut source)
                            _coconut_match_check_2 = True  #454 (line in Coconut source)
            if _coconut_match_check_2:  #454 (line in Coconut source)
                forced = _coconut_match_set_name_forced  #454 (line in Coconut source)
                trees = _coconut_match_set_name_trees  #454 (line in Coconut source)

                results = list(scan(  #456 (line in Coconut source)
                    lambda acc, tree: _select(acc[0], tree),  #457 (line in Coconut source)
                    reversed(trees),  #458 (line in Coconut source)
                    (forced, T.cast(Maybe[_Located], nothing))))  #459 (line in Coconut source)
                return (results[-1][0], _chosen(reversed(results)))  #461 (line in Coconut source)

        if not _coconut_match_check_2:  #462 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #462 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("forced" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("trees" in _coconut_match_kwargs)):  #462 (line in Coconut source)
                _coconut_match_set_name_forced = _coconut_match_args[0]  #462 (line in Coconut source)
                _coconut_match_temp_25 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("trees")  #462 (line in Coconut source)
                _coconut_match_set_name_trees = _coconut_match_temp_25  #462 (line in Coconut source)
                if not _coconut_match_kwargs:  #462 (line in Coconut source)
                    _coconut_match_check_2 = True  #462 (line in Coconut source)
            if _coconut_match_check_2:  #462 (line in Coconut source)
                forced = _coconut_match_set_name_forced  #462 (line in Coconut source)
                trees = _coconut_match_set_name_trees  #462 (line in Coconut source)

                results = [_select(forced, tree) for tree in trees]  #463 (line in Coconut source)
                return (any((selected for selected, _ in results)), _chosen(results))  #464 (line in Coconut source)



        if _coconut_match_check_2 is False:  #447 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _select_all', _coconut_match_args, _coconut_match_kwargs)  #447 (line in Coconut source)




def _chosen(results: _coconut.typing.Iterable[_Selected]) -> T.List[_Located]:  #467 (line in Coconut source)
    return [tree for _, found in results for tree in found]  #468 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_chosen)  #467 (line in Coconut source)


if TYPE_CHECKING:  #472 (line in Coconut source)
    @_coconut_tco  #472 (line in Coconut source)
    def _fold_selected(fold: TreeFold, tree: _Located) -> T.Any:  #472 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_1() -> None:  #472 (line in Coconut source)
            if _coconut.isinstance(tree, _Test) or _coconut.isinstance(tree, _Group) or _coconut.isinstance(tree, _Resource) or _coconut.isinstance(tree, _After):  #472 (line in Coconut source)
                pass  #472 (line in Coconut source)
            else:  #472 (line in Coconut source)
                _coconut.match_must_be_total(tree)  #472 (line in Coconut source)
        if _coconut.isinstance(tree, _Test):  #474 (line in Coconut source)
            _coconut_case_options_3 = tree.options  #474 (line in Coconut source)
            path = tree.path  #474 (line in Coconut source)
            test = tree.test  #474 (line in Coconut source)
            return fold.foldSingle(_coconut_case_options_3, path[-1], test)  #474 (line in Coconut source)
        if _coconut.isinstance(tree, _Group):  #475 (line in Coconut source)
            _coconut_case_options_4 = tree.options  #475 (line in Coconut source)
            name = tree.name  #475 (line in Coconut source)
            trees = tree.trees  #475 (line in Coconut source)
            return fold.foldGroup(_coconut_case_options_4, name, [_fold_selected(fold, t) for t in trees])  #476 (line in Coconut source)
        if _coconut.isinstance(tree, _Resource):  #477 (line in Coconut source)
            _coconut_case_options_5 = tree.options  #477 (line in Coconut source)
            resource = tree.resource  #477 (line in Coconut source)
            _coconut_case_tree_7 = tree.tree  #477 (line in Coconut source)
            return fold.foldResource(_coconut_case_options_5, resource, lambda get: _fold_selected(fold, _coconut_case_tree_7(get)))  #478 (line in Coconut source)
        if _coconut.isinstance(tree, _After):  #479 (line in Coconut source)
            _coconut_case_options_6 = tree.options  #479 (line in Coconut source)
            dependency = tree.dependency  #479 (line in Coconut source)
            pattern = tree.pattern  #479 (line in Coconut source)
            _coconut_case_tree_8 = tree.tree  #479 (line in Coconut source)
            return fold.foldAfter(_coconut_case_options_6, dependency, pattern, _fold_selected(fold, _coconut_case_tree_8))  #480 (line in Coconut source)


        raise _coconut.NotImplementedError  #472 (line in Coconut source)
else:  #472 (line in Coconut source)
    @_coconut_tco  #472 (line in Coconut source)
    @_coconut_match_params('2 fold, tree', {"fold": 'TreeFold', "tree": '_Located', "return": 'T.Any'})  #472 (line in Coconut source)
    def _fold_selected(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #472 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #472 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #472 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #472 (line in Coconut source)
        if not _coconut_match_check_3:  #474 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("fold" not in _coconut_match_kwargs):  #474 (line in Coconut source)
                _coconut_match_set_name_fold = _coconut_match_args[0]  #474 (line in Coconut source)
                _coconut_match_temp_26 = _coconut_match_args[1]  #474 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_26, _Test):  #474 (line in Coconut source)
                    _coconut_match_temp_27 = _coconut_match_temp_26 if _coconut_type(_coconut_match_temp_26) is _Test and _coconut.len(_coconut_match_temp_26) == 3 else _coconut_match_data_fields(_coconut_match_temp_26, _Test, '_Test', 3)  #474 (line in Coconut source)
                    if _coconut_match_temp_27 is not None:  #474 (line in Coconut source)
                        _coconut_match_set_name_options = _coconut_match_temp_27[0]  #474 (line in Coconut source)
                        _coconut_match_set_name_path = _coconut_match_temp_27[1]  #474 (line in Coconut source)
                        _coconut_match_set_name_test = _coconut_match_temp_27[2]  #474 (line in Coconut source)
                        if not _coconut_match_kwargs:  #474 (line in Coconut source)
                            _coconut_match_check_3 = True  #474 (line in Coconut source)
            if _coconut_match_check_3:  #474 (line in Coconut source)
                fold = _coconut_match_set_name_fold  #474 (line in Coconut source)
                options = _coconut_match_set_name_options  #474 (line in Coconut source)
                path = _coconut_match_set_name_path  #474 (line in Coconut source)
                test = _coconut_match_set_name_test  #474 (line in Coconut source)

                return _coconut_tail_call_of(fold.foldSingle)(options, path[-1], test)  #474 (line in Coconut source)

        if not _coconut_match_check_3:  #475 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("fold" not in _coconut_match_kwargs):  #475 (line in Coconut source)
                _coconut_match_set_name_fold = _coconut_match_args[0]  #475 (line in Coconut source)
                _coconut_match_temp_28 = _coconut_match_args[1]  #475 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_28, _Group):  #475 (line in Coconut source)
                    _coconut_match_temp_29 = _coconut_match_temp_28 if _coconut_type(_coconut_match_temp_28) is _Group and _coconut.len(_coconut_match_temp_28) == 4 else _coconut_match_data_fields(_coconut_match_temp_28, _Group, '_Group', 4)  #475 (line in Coconut source)
                    if _coconut_match_temp_29 is not None:  #475 (line in Coconut source)
                        _coconut_match_set_name_options = _coconut_match_temp_29[0]  #475 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_29[2]  #475 (line in Coconut source)
                        _coconut_match_set_name_trees = _coconut_match_temp_29[3]  #475 (line in Coconut source)
                        if not _coconut_match_kwargs:  #475 (line in Coconut source)
                            _coconut_match_check_3 = True  #475 (line in Coconut source)
            if _coconut_match_check_3:  #475 (line in Coconut source)
                fold = _coconut_match_set_name_fold  #475 (line in Coconut source)
                options = _coconut_match_set_name_options  #475 (line in Coconut source)
                name = _coconut_match_set_name_name  #475 (line in Coconut source)
                trees = _coconut_match_set_name_trees  #475 (line in Coconut source)

                return _coconut_tail_call_of(fold.foldGroup)(options, name, [_fold_selected(fold, t) for t in trees])  #476 (line in Coconut source)

        if not _coconut_match_check_3:  #477 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("fold" not in _coconut_match_kwargs):  #477 (line in Coconut source)
                _coconut_match_set_name_fold = _coconut_match_args[0]  #477 (line in Coconut source)
                _coconut_match_temp_30 = _coconut_match_args[1]  #477 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_30, _Resource):  #477 (line in Coconut source)
                    _coconut_match_temp_31 = _coconut_match_temp_30 if _coconut_type(_coconut_match_temp_30) is _Resource and _coconut.len(_coconut_match_temp_30) == 3 else _coconut_match_data_fields(_coconut_match_temp_30, _Resource, '_Resource', 3)  #477 (line in Coconut source)
                    if _coconut_match_temp_31 is not None:  #477 (line in Coconut source)
                        _coconut_match_set_name_options = _coconut_match_temp_31[0]  #477 (line in Coconut source)
                        _coconut_match_set_name_resource = _coconut_match_temp_31[1]  #477 (line in Coconut source)
                        _coconut_match_set_name_tree = _coconut_match_temp_31[2]  #477 (line in Coconut source)
                        if not _coconut_match_kwargs:  #477 (line in Coconut source)
                            _coconut_match_check_3 = True  #477 (line in Coconut source)
            if _coconut_match_check_3:  #477 (line in Coconut source)
                fold = _coconut_match_set_name_fold  #477 (line in Coconut source)
                options = _coconut_match_set_name_options  #477 (line in Coconut source)
                resource = _coconut_match_set_name_resource  #477 (line in Coconut source)
                tree = _coconut_match_set_name_tree  #477 (line in Coconut source)

                return _coconut_tail_call_of(fold.foldResource)(options, resource, lambda get: _fold_selected(fold, tree(get)))  #478 (line in Coconut source)

        if not _coconut_match_check_3:  #479 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("fold" not in _coconut_match_kwargs):  #479 (line in Coconut source)
                _coconut_match_set_name_fold = _coconut_match_args[0]  #479 (line in Coconut source)
                _coconut_match_temp_32 = _coconut_match_args[1]  #479 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_32, _After):  #479 (line in Coconut source)
                    _coconut_match_temp_33 = _coconut_match_temp_32 if _coconut_type(_coconut_match_temp_32) is _After and _coconut.len(_coconut_match_temp_32) == 4 else _coconut_match_data_fields(_coconut_match_temp_32, _After, '_After', 4)  #479 (line in Coconut source)
                    if _coconut_match_temp_33 is not None:  #479 (line in Coconut source)
                        _coconut_match_set_name_options = _coconut_match_temp_33[0]  #479 (line in Coconut source)
                        _coconut_match_set_name_dependency = _coconut_match_temp_33[1]  #479 (line in Coconut source)
                        _coconut_match_set_name_pattern = _coconut_match_temp_33[2]  #479 (line in Coconut source)
                        _coconut_match_set_name_tree = _coconut_match_temp_33[3]  #479 (line in Coconut source)
                        if not _coconut_match_kwargs:  #479 (line in Coconut source)
                            _coconut_match_check_3 = True  #479 (line in Coconut source)
            if _coconut_match_check_3:  #479 (line in Coconut source)
                fold = _coconut_match_set_name_fold  #479 (line in Coconut source)
                options = _coconut_match_set_name_options  #479 (line in Coconut source)
                dependency = _coconut_match_set_name_dependency  #479 (line in Coconut source)
                pattern = _coconut_match_set_name_pattern  #479 (line in Coconut source)
                tree = _coconut_match_set_name_tree  #479 (line in Coconut source)

                return _coconut_tail_call_of(fold.foldAfter)(options, dependency, pattern, _fold_selected(fold, tree))  #480 (line in Coconut source)



        if _coconut_match_check_3 is False:  #472 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _fold_selected', _coconut_match_args, _coconut_match_kwargs)  #472 (line in Coconut source)




@_coconut_tco  #483 (line in Coconut source)
def treeOptions(tree: TestTree) -> T.List[Option]:  #483 (line in Coconut source)
    """
    treeOptions :: TestTree -> [OptionDescription]
    -- the options that the kinds of tests in a tree use
    """  #487 (line in Coconut source)
    return _coconut_tail_call_of(uniqueOptionDescriptions)([*foldTestTree0([], trivialFold._replace(  #488 (line in Coconut source)
        foldSingle=lambda _options, _name, test: list(test.__testOptions__),  #489 (line in Coconut source)
        foldGroup=lambda _options, _name, xs: list(flatten(xs))),  #490 (line in Coconut source)
        OptionSet(), tree),])  #491 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(treeOptions)  #483 (line in Coconut source)


__all__ = [  #494 (line in Coconut source)
    "ConsoleFormat",  #495 (line in Coconut source)
    "ConsoleFormatPrinter",  #496 (line in Coconut source)
    "ResultDetailsPrinter",  #497 (line in Coconut source)
    "noResultDetails",  #498 (line in Coconut source)
    "failFormat",  #499 (line in Coconut source)
    "infoFailFormat",  #500 (line in Coconut source)
    "okFormat",  #501 (line in Coconut source)
    "infoOkFormat",  #502 (line in Coconut source)
    "skippedFormat",  #503 (line in Coconut source)
    "FailureReason",  #504 (line in Coconut source)
    "TestThrewException",  #505 (line in Coconut source)
    "TestFailed",  #506 (line in Coconut source)
    "TestTimedOut",  #507 (line in Coconut source)
    "TestDepFailed",  #508 (line in Coconut source)
    "Outcome",  #509 (line in Coconut source)
    "Success",  #510 (line in Coconut source)
    "Failure",  #511 (line in Coconut source)
    "Result",  #512 (line in Coconut source)
    "resultSuccessful",  #513 (line in Coconut source)
    "exceptionResult",  #514 (line in Coconut source)
    "testFailed",  #515 (line in Coconut source)
    "Progress",  #516 (line in Coconut source)
    "emptyProgress",  #517 (line in Coconut source)
    "IsTest",  #518 (line in Coconut source)
    "ResourceSpec",  #519 (line in Coconut source)
    "ResourceError",  #520 (line in Coconut source)
    "NotRunningTests",  #521 (line in Coconut source)
    "UnexpectedState",  #522 (line in Coconut source)
    "UseOutsideOfTest",  #523 (line in Coconut source)
    "DependencyType",  #524 (line in Coconut source)
    "AllSucceed",  #525 (line in Coconut source)
    "AllFinish",  #526 (line in Coconut source)
    "Parallel",  #527 (line in Coconut source)
    "InParallel",  #528 (line in Coconut source)
    "NonParallel",  #529 (line in Coconut source)
    "ExecutionMode",  #530 (line in Coconut source)
    "Dependent",  #531 (line in Coconut source)
    "Independent",  #532 (line in Coconut source)
    "TestTree",  #533 (line in Coconut source)
    "SingleTest",  #534 (line in Coconut source)
    "TestGroup",  #535 (line in Coconut source)
    "PlusTestOptions",  #536 (line in Coconut source)
    "WithResource",  #537 (line in Coconut source)
    "AskOptions",  #538 (line in Coconut source)
    "After",  #539 (line in Coconut source)
    "TestName",  #540 (line in Coconut source)
    "Time",  #541 (line in Coconut source)
    "testGroup",  #542 (line in Coconut source)
    "dependentTestGroup",  #543 (line in Coconut source)
    "sequentialTestGroup",  #544 (line in Coconut source)
    "inOrderTestGroup",  #545 (line in Coconut source)
    "after_",  #546 (line in Coconut source)
    "after",  #547 (line in Coconut source)
    "TreeFold",  #548 (line in Coconut source)
    "trivialFold",  #549 (line in Coconut source)
    "foldTestTree",  #550 (line in Coconut source)
    "foldTestTree0",  #551 (line in Coconut source)
    "treeOptions"]  #552 (line in Coconut source)
