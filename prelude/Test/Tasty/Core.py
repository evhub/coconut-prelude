#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xded351b9

# Compiled with Coconut version 3.4.0-post_dev35
# This file was compiled from ../../../prelude-source/Test/Tasty/Core.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Test.Tasty.Core: test trees, and the results of tests.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
import os as _coconut_os
_coconut_header_info = ('3.4.0-post_dev35', '39', True)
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
if _coconut_pop_path:
    _coconut_sys.path.pop(0)
    _coconut_loaded_header = _coconut_sys.modules.get('__coconut__')
    if _coconut_loaded_header is not None:
        _coconut_headers = _coconut_sys.__dict__.setdefault("_coconut_headers", {})
        _coconut_headers.setdefault(getattr(_coconut_loaded_header, "_coconut_header_info", None), _coconut_loaded_header)
        _coconut_headers.setdefault(_coconut_os.path.dirname(getattr(_coconut_loaded_header, "__file__", None) or ""), _coconut_loaded_header)
if _coconut_other_header is not None:
    _coconut_sys.modules['__coconut__'] = _coconut_other_header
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
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #5 (line in Coconut source)
import traceback as _traceback  #6 (line in Coconut source)

from prelude.base.classes import mconcat  #8 (line in Coconut source)
from prelude.base.classes import mempty  #8 (line in Coconut source)
from prelude.base.classes import fmap  #8 (line in Coconut source)
from prelude.base.io import IO  #9 (line in Coconut source)
from prelude.base.types import Maybe  #10 (line in Coconut source)
from prelude.base.types import Just  #10 (line in Coconut source)
from prelude.base.types import Nothing  #10 (line in Coconut source)
from prelude.base.types import Unit  #10 (line in Coconut source)
from prelude.base.types import error  #10 (line in Coconut source)
from prelude.base.types import maybe  #10 (line in Coconut source)
from prelude.base.types import nothing  #10 (line in Coconut source)
from prelude.Control.Exception import throwIO  #11 (line in Coconut source)
from prelude.Text.Read import readMaybe  #12 (line in Coconut source)
from prelude.Options.Applicative import Parser  #13 (line in Coconut source)
from prelude.Options.Applicative import internal  #13 (line in Coconut source)
from prelude.Test.Tasty.Options import IsOption  #14 (line in Coconut source)
from prelude.Test.Tasty.Options import Option  #14 (line in Coconut source)
from prelude.Test.Tasty.Options import OptionSet  #14 (line in Coconut source)
from prelude.Test.Tasty.Options import lookupOption  #14 (line in Coconut source)
from prelude.Test.Tasty.Options import mkOptionCLParser  #14 (line in Coconut source)
from prelude.Test.Tasty.Options import setOption  #14 (line in Coconut source)
from prelude.Test.Tasty.Options import uniqueOptionDescriptions  #14 (line in Coconut source)
from prelude.Test.Tasty.Patterns import Expr  #17 (line in Coconut source)
from prelude.Test.Tasty.Patterns import Path  #17 (line in Coconut source)
from prelude.Test.Tasty.Patterns import TestPattern  #17 (line in Coconut source)
from prelude.Test.Tasty.Patterns import parseExpr  #17 (line in Coconut source)
from prelude.Test.Tasty.Patterns import testPatternMatches  #17 (line in Coconut source)
from prelude.util import deriving  #18 (line in Coconut source)


if TYPE_CHECKING:  #21 (line in Coconut source)
    TestName = _coconut.TypeAliasType("TestName", 'str')  # type: _coconut.typing.TypeAlias  #21 (line in Coconut source)
else:  #21 (line in Coconut source)
    TestName = _coconut_type_alias('TestName', 'str', _coconut.globals())  #21 (line in Coconut source)

if TYPE_CHECKING:  #22 (line in Coconut source)
    Time = _coconut.TypeAliasType("Time", 'float')  # type: _coconut.typing.TypeAlias  #22 (line in Coconut source)
else:  #22 (line in Coconut source)
    Time = _coconut_type_alias('Time', 'float', _coconut.globals())  #22 (line in Coconut source)



# Formats, for Test.Tasty.Providers.ConsoleFormat:


class ConsoleFormat(_coconut.typing.NamedTuple("ConsoleFormat", [("codes", 'str')])):  #28 (line in Coconut source)
    """
    data ConsoleFormat = ConsoleFormat {consoleIntensity :: ConsoleIntensity, colorIntensity :: ColorIntensity, color :: Color}
    -- here, the parameters of the terminal's escape sequence for them, such
    --  as "1;31"
    """  #33 (line in Coconut source)


    __slots__ = ()  #28 (line in Coconut source)
    _coconut_is_data = True  #28 (line in Coconut source)
    __match_args__ = ('codes',)  #28 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #28 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #28 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #28 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #28 (line in Coconut source)
    def __eq__(self, other):  #28 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #28 (line in Coconut source)
    def __hash__(self):  #28 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #28 (line in Coconut source)
    if not TYPE_CHECKING:  #28 (line in Coconut source)
        codes: str  #28 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #28 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #28 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #28 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #28 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #28 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (codes,) = _coconut.data_field_getters(1)  #28 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #28 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('codes',))  #28 (line in Coconut source)

if TYPE_CHECKING:  #36 (line in Coconut source)
    ConsoleFormatPrinter = _coconut.TypeAliasType("ConsoleFormatPrinter", '_coconut.typing.Callable[[ConsoleFormat, IO[T.Any]], IO[T.Any]]')  # type: _coconut.typing.TypeAlias  #36 (line in Coconut source)
else:  #36 (line in Coconut source)
    ConsoleFormatPrinter = _coconut_type_alias('ConsoleFormatPrinter', '_coconut.typing.Callable[[ConsoleFormat, IO[T.Any]], IO[T.Any]]', _coconut.globals())  #36 (line in Coconut source)



class ResultDetailsPrinter(_coconut.typing.NamedTuple("ResultDetailsPrinter", [("printDetails", '_coconut.typing.Callable[[int, ConsoleFormatPrinter], IO[T.Any]]')])):  #39 (line in Coconut source)
    """
    newtype ResultDetailsPrinter = ResultDetailsPrinter (Int -> ConsoleFormatPrinter -> IO ())
    -- prints more about a result, given how deep in the tree the test is,
    --  and something that runs an action whose output has a format
    """  #44 (line in Coconut source)

    __slots__ = ()  #39 (line in Coconut source)
    _coconut_is_data = True  #39 (line in Coconut source)
    __match_args__ = ('printDetails',)  #39 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #39 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #39 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #39 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #39 (line in Coconut source)
    def __eq__(self, other):  #39 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #39 (line in Coconut source)
    def __hash__(self):  #39 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #39 (line in Coconut source)
    if not TYPE_CHECKING:  #39 (line in Coconut source)
        printDetails: _coconut.typing.Callable[[int, ConsoleFormatPrinter], IO[T.Any]]  #39 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #39 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #39 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #39 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #39 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #39 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (printDetails,) = _coconut.data_field_getters(1)  #39 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #39 (line in Coconut source)

    def __show__(self) -> str:  #46 (line in Coconut source)
        return "ResultDetailsPrinter"  #46 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('printDetails',))  #46 (line in Coconut source)

@_coconut_tco  #49 (line in Coconut source)
def _no_details(level: int, printer: ConsoleFormatPrinter) -> IO[Unit]:  #49 (line in Coconut source)
    return _coconut_tail_call_of(IO.__pure__)(())  #49 (line in Coconut source)


#: noResultDetails :: ResultDetailsPrinter
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_no_details)  #49 (line in Coconut source)


noResultDetails = ResultDetailsPrinter(_no_details)  #53 (line in Coconut source)

#: failFormat, infoFailFormat, okFormat, infoOkFormat, skippedFormat :: ConsoleFormat
failFormat = ConsoleFormat("1;91")  #56 (line in Coconut source)
infoFailFormat = ConsoleFormat("31")  #57 (line in Coconut source)
okFormat = ConsoleFormat("32")  #58 (line in Coconut source)
infoOkFormat = ConsoleFormat("37")  #59 (line in Coconut source)
skippedFormat = ConsoleFormat("35")  #60 (line in Coconut source)


# Results:


class _coconut_union_FailureReason(_coconut.union_base):  #66 (line in Coconut source)
    """
    data FailureReason
      = TestFailed                         -- the code was wrong
      | TestThrewException SomeException
      | TestTimedOut Integer               -- after this many microseconds
      | TestDepFailed                      -- a test that it depends on failed
    """  #73 (line in Coconut source)
    __slots__ = ()  #66 (line in Coconut source)
    if TYPE_CHECKING:  #66 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[TestFailed], _coconut.typing.Type[TestThrewException], _coconut.typing.Type[TestTimedOut], _coconut.typing.Type[TestDepFailed]], ...]]'  #66 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_FailureReason]]'  #66 (line in Coconut source)
    else:  #66 (line in Coconut source)
        _coconut_union_variants = ('TestFailed', 'TestThrewException', 'TestTimedOut', 'TestDepFailed')  #66 (line in Coconut source)
_coconut.class_named(_coconut_py_str('FailureReason'))(_coconut_union_FailureReason)  #66 (line in Coconut source)
class TestFailed(_coconut_union_FailureReason, _coconut.collections.namedtuple("TestFailed", ()), _coconut.union_variant):  #74 (line in Coconut source)
    __slots__ = ()  #74 (line in Coconut source)
    _coconut_is_data = True  #74 (line in Coconut source)
    __match_args__ = ()  #74 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #74 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #74 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #74 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #74 (line in Coconut source)
    def __eq__(self, other):  #74 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #74 (line in Coconut source)
    def __hash__(self):  #74 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #74 (line in Coconut source)
    if not TYPE_CHECKING:  #74 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #74 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #74 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #74 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #74 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #74 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #74 (line in Coconut source)

class TestThrewException(_coconut_union_FailureReason, _coconut.typing.NamedTuple("TestThrewException", [("exception", 'BaseException')]), _coconut.union_variant):  #75 (line in Coconut source)
    __slots__ = ()  #75 (line in Coconut source)
    _coconut_is_data = True  #75 (line in Coconut source)
    __match_args__ = ('exception',)  #75 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #75 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #75 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #75 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #75 (line in Coconut source)
    def __eq__(self, other):  #75 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #75 (line in Coconut source)
    def __hash__(self):  #75 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #75 (line in Coconut source)
    if not TYPE_CHECKING:  #75 (line in Coconut source)
        exception: BaseException  #75 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #75 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #75 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #75 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #75 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #75 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (exception,) = _coconut.data_field_getters(1)  #75 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #75 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('exception',))  #75 (line in Coconut source)
class TestTimedOut(_coconut_union_FailureReason, _coconut.typing.NamedTuple("TestTimedOut", [("micros", 'int')]), _coconut.union_variant):  #76 (line in Coconut source)
    __slots__ = ()  #76 (line in Coconut source)
    _coconut_is_data = True  #76 (line in Coconut source)
    __match_args__ = ('micros',)  #76 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #76 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #76 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #76 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #76 (line in Coconut source)
    def __eq__(self, other):  #76 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #76 (line in Coconut source)
    def __hash__(self):  #76 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #76 (line in Coconut source)
    if not TYPE_CHECKING:  #76 (line in Coconut source)
        micros: int  #76 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #76 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #76 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #76 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #76 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #76 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (micros,) = _coconut.data_field_getters(1)  #76 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #76 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('micros',))  #76 (line in Coconut source)
class TestDepFailed(_coconut_union_FailureReason, _coconut.collections.namedtuple("TestDepFailed", ()), _coconut.union_variant):  #77 (line in Coconut source)
    __slots__ = ()  #77 (line in Coconut source)
    _coconut_is_data = True  #77 (line in Coconut source)
    __match_args__ = ()  #77 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #77 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #77 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #77 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #77 (line in Coconut source)
    def __eq__(self, other):  #77 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #77 (line in Coconut source)
    def __hash__(self):  #77 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #77 (line in Coconut source)
    if not TYPE_CHECKING:  #77 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #77 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #77 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #77 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #77 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #77 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #77 (line in Coconut source)



if TYPE_CHECKING:  #66 (line in Coconut source)
    FailureReason = TestFailed | TestThrewException | TestTimedOut | TestDepFailed  #66 (line in Coconut source)
else:  #66 (line in Coconut source)
    _coconut_union_FailureReason.__union_variants__ = (TestFailed, TestThrewException, TestTimedOut, TestDepFailed)  #66 (line in Coconut source)
    _coconut_union_FailureReason.__union__ = _coconut_union_FailureReason  #66 (line in Coconut source)
    FailureReason = _coconut_union_FailureReason  #66 (line in Coconut source)

class _coconut_union_Outcome(_coconut.union_base):  #80 (line in Coconut source)
    """
    data Outcome = Success | Failure FailureReason
    """  #83 (line in Coconut source)
    __slots__ = ()  #80 (line in Coconut source)
    if TYPE_CHECKING:  #80 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[Success], _coconut.typing.Type[Failure]], ...]]'  #80 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Outcome]]'  #80 (line in Coconut source)
    else:  #80 (line in Coconut source)
        _coconut_union_variants = ('Success', 'Failure')  #80 (line in Coconut source)
_coconut.class_named(_coconut_py_str('Outcome'))(_coconut_union_Outcome)  #80 (line in Coconut source)
class Success(_coconut_union_Outcome, _coconut.collections.namedtuple("Success", ()), _coconut.union_variant):  #84 (line in Coconut source)
    __slots__ = ()  #84 (line in Coconut source)
    _coconut_is_data = True  #84 (line in Coconut source)
    __match_args__ = ()  #84 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #84 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #84 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #84 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #84 (line in Coconut source)
    def __eq__(self, other):  #84 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #84 (line in Coconut source)
    def __hash__(self):  #84 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #84 (line in Coconut source)
    if not TYPE_CHECKING:  #84 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #84 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #84 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #84 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #84 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #84 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #84 (line in Coconut source)

class Failure(_coconut_union_Outcome, _coconut.typing.NamedTuple("Failure", [("reason", 'FailureReason')]), _coconut.union_variant):  #85 (line in Coconut source)
    __slots__ = ()  #85 (line in Coconut source)
    _coconut_is_data = True  #85 (line in Coconut source)
    __match_args__ = ('reason',)  #85 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #85 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #85 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #85 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #85 (line in Coconut source)
    def __eq__(self, other):  #85 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #85 (line in Coconut source)
    def __hash__(self):  #85 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #85 (line in Coconut source)
    if not TYPE_CHECKING:  #85 (line in Coconut source)
        reason: FailureReason  #85 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #85 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #85 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #85 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #85 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #85 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (reason,) = _coconut.data_field_getters(1)  #85 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #85 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('reason',))  #85 (line in Coconut source)


if TYPE_CHECKING:  #80 (line in Coconut source)
    Outcome = Success | Failure  #80 (line in Coconut source)
else:  #80 (line in Coconut source)
    _coconut_union_Outcome.__union_variants__ = (Success, Failure)  #80 (line in Coconut source)
    _coconut_union_Outcome.__union__ = _coconut_union_Outcome  #80 (line in Coconut source)
    Outcome = _coconut_union_Outcome  #80 (line in Coconut source)

class Result(_coconut.typing.NamedTuple("Result", [("resultOutcome", 'Outcome'), ("resultDescription", 'str'), ("resultShortDescription", 'str'), ("resultTime", 'Time'), ("resultDetailsPrinter", 'ResultDetailsPrinter')])):  #88 (line in Coconut source)
    """
    data Result = Result {resultOutcome :: Outcome, resultDescription :: String, resultShortDescription :: String, ...}
    -- the short description comes after the test's name, and the other one
    --  below it; the time is in seconds
    """  #99 (line in Coconut source)


    __slots__ = ()  #88 (line in Coconut source)
    _coconut_is_data = True  #88 (line in Coconut source)
    __match_args__ = ('resultOutcome', 'resultDescription', 'resultShortDescription', 'resultTime', 'resultDetailsPrinter')  #88 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #88 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #88 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #88 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #88 (line in Coconut source)
    def __eq__(self, other):  #88 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #88 (line in Coconut source)
    def __hash__(self):  #88 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #88 (line in Coconut source)
    if not TYPE_CHECKING:  #88 (line in Coconut source)
        resultOutcome: Outcome  #88 (line in Coconut source)
        resultDescription: str  #88 (line in Coconut source)
        resultShortDescription: str  #88 (line in Coconut source)
        resultTime: Time  #88 (line in Coconut source)
        resultDetailsPrinter: ResultDetailsPrinter  #88 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #88 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #88 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #88 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #88 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #88 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (resultOutcome, resultDescription, resultShortDescription, resultTime, resultDetailsPrinter,) = _coconut.data_field_getters(5)  #88 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #88 (line in Coconut source)
    def __new__(cls,  #88 (line in Coconut source)
        resultOutcome: Outcome,  #89 (line in Coconut source)
        resultDescription: str,  #90 (line in Coconut source)
        resultShortDescription: str,  #91 (line in Coconut source)
        resultTime: Time=0.0,  #92 (line in Coconut source)
        resultDetailsPrinter: ResultDetailsPrinter=noResultDetails):  #93 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (resultOutcome, resultDescription, resultShortDescription, resultTime, resultDetailsPrinter))  #88 (line in Coconut source)
    if not TYPE_CHECKING:  #88 (line in Coconut source)
        _coconut_data_defaults = {3: __new__.__defaults__[0], 4: __new__.__defaults__[1]}  #88 (line in Coconut source)
        _field_defaults = {"resultTime": __new__.__defaults__[0], "resultDetailsPrinter": __new__.__defaults__[1]}  #88 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('resultOutcome', 'resultDescription', 'resultShortDescription', 'resultTime', 'resultDetailsPrinter'))  #88 (line in Coconut source)

def resultSuccessful(result: Result) -> bool:  #102 (line in Coconut source)
    """
    resultSuccessful :: Result -> Bool
    """  #105 (line in Coconut source)
    return (isinstance)(result.resultOutcome, Success)  #106 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(resultSuccessful)  #102 (line in Coconut source)


def exceptionResult(exc: BaseException) -> Result:  #109 (line in Coconut source)
    """
    exceptionResult :: SomeException -> Result
    """  #112 (line in Coconut source)
    _coconut_where_shown_0 = "".join(_traceback.format_exception_only(type(exc), exc)).strip()  #114 (line in Coconut source)


    return Result(Failure(TestThrewException(exc)), "Exception: " + _coconut_where_shown_0, "FAIL")  #113 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(exceptionResult)  #109 (line in Coconut source)


def testFailed(description: str) -> Result:  #117 (line in Coconut source)
    """
    testFailed :: String -> Result
    """  #120 (line in Coconut source)
    return Result(Failure(TestFailed()), description, "FAIL")  #121 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(testFailed)  #117 (line in Coconut source)


class Progress(_coconut.typing.NamedTuple("Progress", [("progressText", 'str'), ("progressPercent", 'float')])):  #124 (line in Coconut source)
    """
    data Progress = Progress {progressText :: String, progressPercent :: Float}
    -- how far along a test is; the percentage is from 0 to 1
    """  #128 (line in Coconut source)


#: emptyProgress :: Progress
    __slots__ = ()  #124 (line in Coconut source)
    _coconut_is_data = True  #124 (line in Coconut source)
    __match_args__ = ('progressText', 'progressPercent')  #124 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #124 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #124 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #124 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #124 (line in Coconut source)
    def __eq__(self, other):  #124 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #124 (line in Coconut source)
    def __hash__(self):  #124 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #124 (line in Coconut source)
    if not TYPE_CHECKING:  #124 (line in Coconut source)
        progressText: str  #124 (line in Coconut source)
        progressPercent: float  #124 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #124 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #124 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #124 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #124 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #124 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (progressText, progressPercent,) = _coconut.data_field_getters(2)  #124 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #124 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('progressText', 'progressPercent'))  #124 (line in Coconut source)

emptyProgress = Progress("", 0.0)  #132 (line in Coconut source)


class IsTest():  #135 (line in Coconut source)
    """
    class Typeable t => IsTest t where
        run :: OptionSet -> t -> (Progress -> IO ()) -> IO Result
        testOptions :: Tagged t [OptionDescription]
    -- a base class for kinds of tests. __run__ takes the test's options, and
    --  a function to report progress with; __testOptions__, which can be left
    --  out, is a list of the options it uses
    """  #143 (line in Coconut source)
    __testOptions__: T.ClassVar[_coconut.typing.Sequence[Option]] = ()  #144 (line in Coconut source)

    def __run__(self, options: OptionSet, report: _coconut.typing.Callable[[Progress], IO[T.Any]]) -> IO[Result]:  #146 (line in Coconut source)
        raise NotImplementedError("a kind of test needs a __run__")  #147 (line in Coconut source)


# Trees:



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #147 (line in Coconut source)

class ResourceSpec(_coconut.typing.NamedTuple("ResourceSpec", [("acquire", 'IO[T.Any]'), ("release", '_coconut.typing.Callable[[T.Any], IO[T.Any]]')])):  #153 (line in Coconut source)
    """
    data ResourceSpec a = ResourceSpec (IO a) (a -> IO ())
    """  #156 (line in Coconut source)


    __slots__ = ()  #153 (line in Coconut source)
    _coconut_is_data = True  #153 (line in Coconut source)
    __match_args__ = ('acquire', 'release')  #153 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #153 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #153 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #153 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #153 (line in Coconut source)
    def __eq__(self, other):  #153 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #153 (line in Coconut source)
    def __hash__(self):  #153 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #153 (line in Coconut source)
    if not TYPE_CHECKING:  #153 (line in Coconut source)
        acquire: IO[T.Any]  #153 (line in Coconut source)
        release: _coconut.typing.Callable[[T.Any], IO[T.Any]]  #153 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #153 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #153 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #153 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #153 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #153 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (acquire, release,) = _coconut.data_field_getters(2)  #153 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #153 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('acquire', 'release'))  #153 (line in Coconut source)

class ResourceError(Exception):  #159 (line in Coconut source)
    """
    data ResourceError = NotRunningTests | UnexpectedState String String | UseOutsideOfTest
    """  #162 (line in Coconut source)


class NotRunningTests(ResourceError):  #165 (line in Coconut source)
    def __init__(self) -> None:  #166 (line in Coconut source)
        super().__init__("Unhandled resource. Probably a bug in the runner you're using.")  #167 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #167 (line in Coconut source)

class UnexpectedState(ResourceError):  #170 (line in Coconut source)
    def __init__(self, where_: str, what: str) -> None:  #171 (line in Coconut source)
        super().__init__(f"Unexpected state of the resource ({what}) in {where_}.")  #172 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #172 (line in Coconut source)

class UseOutsideOfTest(ResourceError):  #175 (line in Coconut source)
    def __init__(self) -> None:  #176 (line in Coconut source)
        super().__init__(  #177 (line in Coconut source)
            "It looks like you're attempting to use a resource outside of its test. Don't do that!")  #178 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #177 (line in Coconut source)

class _coconut_union_DependencyType(_coconut.union_base):  #182 (line in Coconut source)
    """
    data DependencyType = AllSucceed | AllFinish
    -- whether a test that depends on others is skipped if one of them fails
    """  #186 (line in Coconut source)
    __slots__ = ()  #182 (line in Coconut source)
    if TYPE_CHECKING:  #182 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[AllSucceed], _coconut.typing.Type[AllFinish]], ...]]'  #182 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_DependencyType]]'  #182 (line in Coconut source)
    else:  #182 (line in Coconut source)
        _coconut_union_variants = ('AllSucceed', 'AllFinish')  #182 (line in Coconut source)
_coconut.class_named(_coconut_py_str('DependencyType'))(_coconut_union_DependencyType)  #182 (line in Coconut source)
class AllSucceed(_coconut_union_DependencyType, _coconut.collections.namedtuple("AllSucceed", ()), _coconut.union_variant):  #187 (line in Coconut source)
    __slots__ = ()  #187 (line in Coconut source)
    _coconut_is_data = True  #187 (line in Coconut source)
    __match_args__ = ()  #187 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #187 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #187 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #187 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #187 (line in Coconut source)
    def __eq__(self, other):  #187 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #187 (line in Coconut source)
    def __hash__(self):  #187 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #187 (line in Coconut source)
    if not TYPE_CHECKING:  #187 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #187 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #187 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #187 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #187 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #187 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #187 (line in Coconut source)

class AllFinish(_coconut_union_DependencyType, _coconut.collections.namedtuple("AllFinish", ()), _coconut.union_variant):  #188 (line in Coconut source)
    __slots__ = ()  #188 (line in Coconut source)
    _coconut_is_data = True  #188 (line in Coconut source)
    __match_args__ = ()  #188 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #188 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #188 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #188 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #188 (line in Coconut source)
    def __eq__(self, other):  #188 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #188 (line in Coconut source)
    def __hash__(self):  #188 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #188 (line in Coconut source)
    if not TYPE_CHECKING:  #188 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #188 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #188 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #188 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #188 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #188 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #188 (line in Coconut source)



if TYPE_CHECKING:  #182 (line in Coconut source)
    DependencyType = AllSucceed | AllFinish  #182 (line in Coconut source)
else:  #182 (line in Coconut source)
    _coconut_union_DependencyType.__union_variants__ = (AllSucceed, AllFinish)  #182 (line in Coconut source)
    _coconut_union_DependencyType.__union__ = _coconut_union_DependencyType  #182 (line in Coconut source)
    DependencyType = _coconut_union_DependencyType  #182 (line in Coconut source)

deriving("Read")(DependencyType)  #191 (line in Coconut source)


class _coconut_union_Parallel(_coconut.union_base):  #194 (line in Coconut source)
    """
    data Parallel = Parallel | NonParallel
    -- the first constructor is InParallel here, since a union can't have a
    --  variant with its own name
    """  #199 (line in Coconut source)
    __slots__ = ()  #194 (line in Coconut source)
    if TYPE_CHECKING:  #194 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[InParallel], _coconut.typing.Type[NonParallel]], ...]]'  #194 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Parallel]]'  #194 (line in Coconut source)
    else:  #194 (line in Coconut source)
        _coconut_union_variants = ('InParallel', 'NonParallel')  #194 (line in Coconut source)
_coconut.class_named(_coconut_py_str('Parallel'))(_coconut_union_Parallel)  #194 (line in Coconut source)
class InParallel(_coconut_union_Parallel, _coconut.collections.namedtuple("InParallel", ()), _coconut.union_variant):  #200 (line in Coconut source)
    __slots__ = ()  #200 (line in Coconut source)
    _coconut_is_data = True  #200 (line in Coconut source)
    __match_args__ = ()  #200 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #200 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #200 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #200 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #200 (line in Coconut source)
    def __eq__(self, other):  #200 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #200 (line in Coconut source)
    def __hash__(self):  #200 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #200 (line in Coconut source)
    if not TYPE_CHECKING:  #200 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #200 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #200 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #200 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #200 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #200 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #200 (line in Coconut source)

class NonParallel(_coconut_union_Parallel, _coconut.collections.namedtuple("NonParallel", ()), _coconut.union_variant):  #201 (line in Coconut source)
    __slots__ = ()  #201 (line in Coconut source)
    _coconut_is_data = True  #201 (line in Coconut source)
    __match_args__ = ()  #201 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #201 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #201 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #201 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #201 (line in Coconut source)
    def __eq__(self, other):  #201 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #201 (line in Coconut source)
    def __hash__(self):  #201 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #201 (line in Coconut source)
    if not TYPE_CHECKING:  #201 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #201 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #201 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #201 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #201 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #201 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #201 (line in Coconut source)



if TYPE_CHECKING:  #194 (line in Coconut source)
    Parallel = InParallel | NonParallel  #194 (line in Coconut source)
else:  #194 (line in Coconut source)
    _coconut_union_Parallel.__union_variants__ = (InParallel, NonParallel)  #194 (line in Coconut source)
    _coconut_union_Parallel.__union__ = _coconut_union_Parallel  #194 (line in Coconut source)
    Parallel = _coconut_union_Parallel  #194 (line in Coconut source)

deriving("Read")(Parallel)  #204 (line in Coconut source)


class _coconut_union_ExecutionMode(_coconut.union_base, IsOption):  #207 (line in Coconut source)
    """
    data ExecutionMode = Dependent DependencyType | Independent Parallel
    -- how the tests in a group depend on each other
    """  #211 (line in Coconut source)
    __slots__ = ()  #207 (line in Coconut source)
    if TYPE_CHECKING:  #207 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[Dependent], _coconut.typing.Type[Independent]], ...]]'  #207 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_ExecutionMode]]'  #207 (line in Coconut source)
    else:  #207 (line in Coconut source)
        _coconut_union_variants = ('Dependent', 'Independent')  #207 (line in Coconut source)
    __optionName__ = "execution-mode"  #215 (line in Coconut source)
    __optionHelp__ = "Whether tests have dependencies or not"  #216 (line in Coconut source)

    @staticmethod  #218 (line in Coconut source)
    def __defaultValue__() -> ExecutionMode:  #219 (line in Coconut source)
        return Independent(InParallel())  #219 (line in Coconut source)


    @staticmethod  #221 (line in Coconut source)
    @_coconut_tco  #222 (line in Coconut source)
    def __parseValue__(text: str) -> Maybe[ExecutionMode]:  #222 (line in Coconut source)
        return _coconut_tail_call_of(readMaybe)(text, ExecutionMode)  #222 (line in Coconut source)


    @classmethod  #224 (line in Coconut source)
    @_coconut_tco  #225 (line in Coconut source)
    def __optionCLParser__(cls) -> Parser:  #225 (line in Coconut source)
        return _coconut_tail_call_of(mkOptionCLParser)(ExecutionMode, internal)  #225 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #207 (line in Coconut source)
_coconut.class_named(_coconut_py_str('ExecutionMode'))(_coconut_union_ExecutionMode)  #207 (line in Coconut source)
class Dependent(_coconut_union_ExecutionMode, _coconut.typing.NamedTuple("Dependent", [("dependency", 'DependencyType')]), _coconut.union_variant, IsOption):  #212 (line in Coconut source)
    __slots__ = ()  #212 (line in Coconut source)
    _coconut_is_data = True  #212 (line in Coconut source)
    __match_args__ = ('dependency',)  #212 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #212 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #212 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #212 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #212 (line in Coconut source)
    def __eq__(self, other):  #212 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #212 (line in Coconut source)
    def __hash__(self):  #212 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #212 (line in Coconut source)
    if not TYPE_CHECKING:  #212 (line in Coconut source)
        dependency: DependencyType  #212 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #212 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #212 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #212 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #212 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #212 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (dependency,) = _coconut.data_field_getters(1)  #212 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #212 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('dependency',))  #212 (line in Coconut source)
class Independent(_coconut_union_ExecutionMode, _coconut.typing.NamedTuple("Independent", [("parallel", 'Parallel')]), _coconut.union_variant, IsOption):  #213 (line in Coconut source)
    __slots__ = ()  #213 (line in Coconut source)
    _coconut_is_data = True  #213 (line in Coconut source)
    __match_args__ = ('parallel',)  #213 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #213 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #213 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #213 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #213 (line in Coconut source)
    def __eq__(self, other):  #213 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #213 (line in Coconut source)
    def __hash__(self):  #213 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #213 (line in Coconut source)
    if not TYPE_CHECKING:  #213 (line in Coconut source)
        parallel: Parallel  #213 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #213 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #213 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #213 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #213 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #213 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (parallel,) = _coconut.data_field_getters(1)  #213 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #213 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('parallel',))  #213 (line in Coconut source)
if TYPE_CHECKING:  #207 (line in Coconut source)
    ExecutionMode = Dependent | Independent  #207 (line in Coconut source)
else:  #207 (line in Coconut source)
    _coconut_union_ExecutionMode.__union_variants__ = (Dependent, Independent)  #207 (line in Coconut source)
    _coconut_union_ExecutionMode.__union__ = _coconut_union_ExecutionMode  #207 (line in Coconut source)
    ExecutionMode = _coconut_union_ExecutionMode  #207 (line in Coconut source)

deriving("Read")(ExecutionMode)  #228 (line in Coconut source)


class _coconut_union_TestTree(_coconut.union_base):  #231 (line in Coconut source)
    """
    data TestTree
      = forall t. IsTest t => SingleTest TestName t
      | TestGroup TestName [TestTree]
      | PlusTestOptions (OptionSet -> OptionSet) TestTree
      | forall a. WithResource (ResourceSpec a) (IO a -> TestTree)
      | AskOptions (OptionSet -> TestTree)
      | After DependencyType Expr TestTree
    """  #240 (line in Coconut source)
    __slots__ = ()  #231 (line in Coconut source)
    if TYPE_CHECKING:  #231 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[SingleTest], _coconut.typing.Type[TestGroup], _coconut.typing.Type[PlusTestOptions], _coconut.typing.Type[WithResource], _coconut.typing.Type[AskOptions], _coconut.typing.Type[After]], ...]]'  #231 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_TestTree]]'  #231 (line in Coconut source)
    else:  #231 (line in Coconut source)
        _coconut_union_variants = ('SingleTest', 'TestGroup', 'PlusTestOptions', 'WithResource', 'AskOptions', 'After')  #231 (line in Coconut source)
_coconut.class_named(_coconut_py_str('TestTree'))(_coconut_union_TestTree)  #231 (line in Coconut source)
class SingleTest(_coconut_union_TestTree, _coconut.typing.NamedTuple("SingleTest", [("name", 'TestName'), ("test", 'IsTest')]), _coconut.union_variant):  #241 (line in Coconut source)
    __slots__ = ()  #241 (line in Coconut source)
    _coconut_is_data = True  #241 (line in Coconut source)
    __match_args__ = ('name', 'test')  #241 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #241 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #241 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #241 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #241 (line in Coconut source)
    def __eq__(self, other):  #241 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #241 (line in Coconut source)
    def __hash__(self):  #241 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #241 (line in Coconut source)
    if not TYPE_CHECKING:  #241 (line in Coconut source)
        name: TestName  #241 (line in Coconut source)
        test: IsTest  #241 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #241 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #241 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #241 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #241 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #241 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (name, test,) = _coconut.data_field_getters(2)  #241 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #241 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('name', 'test'))  #241 (line in Coconut source)
class TestGroup(_coconut_union_TestTree, _coconut.typing.NamedTuple("TestGroup", [("name", 'TestName'), ("trees", '_coconut.typing.Sequence[TestTree]')]), _coconut.union_variant):  #242 (line in Coconut source)
    __slots__ = ()  #242 (line in Coconut source)
    _coconut_is_data = True  #242 (line in Coconut source)
    __match_args__ = ('name', 'trees')  #242 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #242 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #242 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #242 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #242 (line in Coconut source)
    def __eq__(self, other):  #242 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #242 (line in Coconut source)
    def __hash__(self):  #242 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #242 (line in Coconut source)
    if not TYPE_CHECKING:  #242 (line in Coconut source)
        name: TestName  #242 (line in Coconut source)
        trees: _coconut.typing.Sequence[TestTree]  #242 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #242 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #242 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #242 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #242 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #242 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (name, trees,) = _coconut.data_field_getters(2)  #242 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #242 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('name', 'trees'))  #242 (line in Coconut source)
class PlusTestOptions(_coconut_union_TestTree, _coconut.typing.NamedTuple("PlusTestOptions", [("change", '_coconut.typing.Callable[[OptionSet], OptionSet]'), ("tree", 'TestTree')]), _coconut.union_variant):  #243 (line in Coconut source)
    __slots__ = ()  #243 (line in Coconut source)
    _coconut_is_data = True  #243 (line in Coconut source)
    __match_args__ = ('change', 'tree')  #243 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #243 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #243 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #243 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #243 (line in Coconut source)
    def __eq__(self, other):  #243 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #243 (line in Coconut source)
    def __hash__(self):  #243 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #243 (line in Coconut source)
    if not TYPE_CHECKING:  #243 (line in Coconut source)
        change: _coconut.typing.Callable[[OptionSet], OptionSet]  #243 (line in Coconut source)
        tree: TestTree  #243 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #243 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #243 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #243 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #243 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #243 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (change, tree,) = _coconut.data_field_getters(2)  #243 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #243 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('change', 'tree'))  #243 (line in Coconut source)
class WithResource(_coconut_union_TestTree, _coconut.typing.NamedTuple("WithResource", [("resource", 'ResourceSpec'), ("tree", '_coconut.typing.Callable[[IO[T.Any]], TestTree]')]), _coconut.union_variant):  #244 (line in Coconut source)
    __slots__ = ()  #244 (line in Coconut source)
    _coconut_is_data = True  #244 (line in Coconut source)
    __match_args__ = ('resource', 'tree')  #244 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #244 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #244 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #244 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #244 (line in Coconut source)
    def __eq__(self, other):  #244 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #244 (line in Coconut source)
    def __hash__(self):  #244 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #244 (line in Coconut source)
    if not TYPE_CHECKING:  #244 (line in Coconut source)
        resource: ResourceSpec  #244 (line in Coconut source)
        tree: _coconut.typing.Callable[[IO[T.Any]], TestTree]  #244 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #244 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #244 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #244 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #244 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #244 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (resource, tree,) = _coconut.data_field_getters(2)  #244 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #244 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('resource', 'tree'))  #244 (line in Coconut source)
class AskOptions(_coconut_union_TestTree, _coconut.typing.NamedTuple("AskOptions", [("tree", '_coconut.typing.Callable[[OptionSet], TestTree]')]), _coconut.union_variant):  #245 (line in Coconut source)
    __slots__ = ()  #245 (line in Coconut source)
    _coconut_is_data = True  #245 (line in Coconut source)
    __match_args__ = ('tree',)  #245 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #245 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #245 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #245 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #245 (line in Coconut source)
    def __eq__(self, other):  #245 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #245 (line in Coconut source)
    def __hash__(self):  #245 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #245 (line in Coconut source)
    if not TYPE_CHECKING:  #245 (line in Coconut source)
        tree: _coconut.typing.Callable[[OptionSet], TestTree]  #245 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #245 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #245 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #245 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #245 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #245 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (tree,) = _coconut.data_field_getters(1)  #245 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #245 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('tree',))  #245 (line in Coconut source)
class After(_coconut_union_TestTree, _coconut.typing.NamedTuple("After", [("dependency", 'DependencyType'), ("pattern", 'Expr'), ("tree", 'TestTree')]), _coconut.union_variant):  #246 (line in Coconut source)
    __slots__ = ()  #246 (line in Coconut source)
    _coconut_is_data = True  #246 (line in Coconut source)
    __match_args__ = ('dependency', 'pattern', 'tree')  #246 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #246 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #246 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #246 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #246 (line in Coconut source)
    def __eq__(self, other):  #246 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #246 (line in Coconut source)
    def __hash__(self):  #246 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #246 (line in Coconut source)
    if not TYPE_CHECKING:  #246 (line in Coconut source)
        dependency: DependencyType  #246 (line in Coconut source)
        pattern: Expr  #246 (line in Coconut source)
        tree: TestTree  #246 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #246 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #246 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #246 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #246 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #246 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (dependency, pattern, tree,) = _coconut.data_field_getters(3)  #246 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #246 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('dependency', 'pattern', 'tree'))  #246 (line in Coconut source)


if TYPE_CHECKING:  #231 (line in Coconut source)
    TestTree = SingleTest | TestGroup | PlusTestOptions | WithResource | AskOptions | After  #231 (line in Coconut source)
else:  #231 (line in Coconut source)
    _coconut_union_TestTree.__union_variants__ = (SingleTest, TestGroup, PlusTestOptions, WithResource, AskOptions, After)  #231 (line in Coconut source)
    _coconut_union_TestTree.__union__ = _coconut_union_TestTree  #231 (line in Coconut source)
    TestTree = _coconut_union_TestTree  #231 (line in Coconut source)

def testGroup(name: TestName, trees: _coconut.typing.Iterable[TestTree]) -> TestTree:  #249 (line in Coconut source)
    """
    testGroup :: TestName -> [TestTree] -> TestTree
    """  #252 (line in Coconut source)
    return TestGroup(name, tuple(trees))  #253 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(testGroup)  #249 (line in Coconut source)


@_coconut_tco  #256 (line in Coconut source)
def _with_mode(outer: ExecutionMode, name: TestName, trees: _coconut.typing.Iterable[TestTree]) -> TestTree:  #256 (line in Coconut source)
    """A group with an execution mode, which the groups inside it don't have."""  #257 (line in Coconut source)
    def _coconut_where_in_mode_0(mode, tree):  #258 (line in Coconut source)
        return PlusTestOptions(_coconut_partial(setOption, mode), tree)  #259 (line in Coconut source)



    return _coconut_tail_call_of(_coconut_where_in_mode_0)(outer, testGroup(name, map(_coconut_partial(_coconut_where_in_mode_0, Independent(InParallel())), trees)))  #258 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_with_mode)  #256 (line in Coconut source)


@_coconut_tco  #262 (line in Coconut source)
def dependentTestGroup(name: TestName, dependency: DependencyType, trees: _coconut.typing.Iterable[TestTree]) -> TestTree:  #262 (line in Coconut source)
    """
    dependentTestGroup :: TestName -> DependencyType -> [TestTree] -> TestTree
    -- a group whose tests run in order, each depending on the one before it
    """  #266 (line in Coconut source)
    return _coconut_tail_call_of(_with_mode)(Dependent(dependency), name, trees)  #267 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(dependentTestGroup)  #262 (line in Coconut source)


@_coconut_tco  #270 (line in Coconut source)
def sequentialTestGroup(name: TestName, dependency: DependencyType, trees: _coconut.typing.Iterable[TestTree]) -> TestTree:  #270 (line in Coconut source)
    """
    sequentialTestGroup :: TestName -> DependencyType -> [TestTree] -> TestTree
    -- an older name of dependentTestGroup
    """  #274 (line in Coconut source)
    return _coconut_tail_call_of(dependentTestGroup)(name, dependency, trees)  #275 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sequentialTestGroup)  #270 (line in Coconut source)


@_coconut_tco  #278 (line in Coconut source)
def inOrderTestGroup(name: TestName, trees: _coconut.typing.Iterable[TestTree]) -> TestTree:  #278 (line in Coconut source)
    """
    inOrderTestGroup :: TestName -> [TestTree] -> TestTree
    -- a group whose tests run in order, without depending on each other: a
    --  pattern can select some of them
    """  #283 (line in Coconut source)
    return _coconut_tail_call_of(_with_mode)(Independent(NonParallel()), name, trees)  #284 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(inOrderTestGroup)  #278 (line in Coconut source)


def after_(dependency: DependencyType, pattern: Expr, tree: TestTree) -> TestTree:  #287 (line in Coconut source)
    """
    after_ :: DependencyType -> Expr -> TestTree -> TestTree
    """  #290 (line in Coconut source)
    return After(dependency, pattern, tree)  #291 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(after_)  #287 (line in Coconut source)


@_coconut_tco  #294 (line in Coconut source)
def after(dependency: DependencyType, pattern: str, tree: TestTree) -> TestTree:  #294 (line in Coconut source)
    """
    after :: DependencyType -> String -> TestTree -> TestTree
    -- runs tree after the tests that match a pattern
    """  #298 (line in Coconut source)
    _coconut_case_match_to_0 = parseExpr(pattern)  #299 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #300 (line in Coconut source)
    if TYPE_CHECKING:  #300 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #300 (line in Coconut source)
        _coconut_match_set_name_e = _coconut_sentinel  #300 (line in Coconut source)
        e = _coconut_sentinel  #300 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, Just):  #300 (line in Coconut source)
        _coconut_match_temp_0 = _coconut_match_fields(_coconut_case_match_to_0, Just, 'Just', 1)  # type: _coconut_matched_fields  #300 (line in Coconut source)
        if _coconut_match_temp_0 is not None:  #300 (line in Coconut source)
            _coconut_match_set_name_e = _coconut_match_temp_0[0]  #300 (line in Coconut source)
            _coconut_case_match_check_0 = True  #300 (line in Coconut source)
    if _coconut_case_match_check_0:  #300 (line in Coconut source)
        e = _coconut_match_set_name_e  #300 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #300 (line in Coconut source)
        return After(dependency, e, tree)  #300 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #301 (line in Coconut source)
        if TYPE_CHECKING:  #301 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #301 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Nothing):  #301 (line in Coconut source)
            _coconut_match_temp_1 = _coconut_match_fields(_coconut_case_match_to_0, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #301 (line in Coconut source)
            if _coconut_match_temp_1 is not None:  #301 (line in Coconut source)
                _coconut_case_match_check_0 = True  #301 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #301 (line in Coconut source)
            return _coconut_tail_call_of(error)(f"Could not parse pattern {pattern!r}")  #301 (line in Coconut source)


# Folding trees:


    if _coconut_case_match_check_0 is False:  #299 (line in Coconut source)
        if TYPE_CHECKING:  #299 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #299 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Just, 1)[0] or Just) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #299 (line in Coconut source)
                _coconut.match_already_handled()  #299 (line in Coconut source)
            else:  #299 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_0)  #299 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_0)  #299 (line in Coconut source)

    raise _coconut_MatchError('match parseExpr(pattern):', _coconut_case_match_to_0)  #299 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(after)  #294 (line in Coconut source)


class TreeFold(_coconut.typing.NamedTuple("TreeFold", [("foldSingle", '_coconut.typing.Callable[[OptionSet, TestName, T.Any], T.Any]'), ("foldGroup", '_coconut.typing.Callable[[OptionSet, TestName, T.List[T.Any]], T.Any]'), ("foldResource", '_coconut.typing.Callable[[OptionSet, ResourceSpec, _coconut.typing.Callable[[IO[T.Any]], T.Any]], T.Any]'), ("foldAfter", '_coconut.typing.Callable[[OptionSet, DependencyType, Expr, T.Any], T.Any]')])):  #307 (line in Coconut source)
    """
    data TreeFold b = TreeFold
      { foldSingle :: forall t. IsTest t => OptionSet -> TestName -> t -> b
      , foldGroup :: OptionSet -> TestName -> [b] -> b
      , foldResource :: forall a. OptionSet -> ResourceSpec a -> (IO a -> b) -> b
      , foldAfter :: OptionSet -> DependencyType -> Expr -> b -> b }
    -- an algebra for foldTestTree. Change trivialFold with _replace
    """  #320 (line in Coconut source)


#: what a tree uses for its resources when it's not being run
    __slots__ = ()  #307 (line in Coconut source)
    _coconut_is_data = True  #307 (line in Coconut source)
    __match_args__ = ('foldSingle', 'foldGroup', 'foldResource', 'foldAfter')  #307 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #307 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #307 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #307 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #307 (line in Coconut source)
    def __eq__(self, other):  #307 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #307 (line in Coconut source)
    def __hash__(self):  #307 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #307 (line in Coconut source)
    if not TYPE_CHECKING:  #307 (line in Coconut source)
        foldSingle: _coconut.typing.Callable[[OptionSet, TestName, T.Any], T.Any]  #307 (line in Coconut source)
        foldGroup: _coconut.typing.Callable[[OptionSet, TestName, T.List[T.Any]], T.Any]  #307 (line in Coconut source)
        foldResource: _coconut.typing.Callable[[OptionSet, ResourceSpec, _coconut.typing.Callable[[IO[T.Any]], T.Any]], T.Any]  #307 (line in Coconut source)
        foldAfter: _coconut.typing.Callable[[OptionSet, DependencyType, Expr, T.Any], T.Any]  #307 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #307 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #307 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #307 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #307 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #307 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (foldSingle, foldGroup, foldResource, foldAfter,) = _coconut.data_field_getters(4)  #307 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #307 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('foldSingle', 'foldGroup', 'foldResource', 'foldAfter'))  #307 (line in Coconut source)

_not_running: IO[T.Any] = throwIO(NotRunningTests())  #324 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #324 (line in Coconut source)

#: trivialFold :: Monoid b => TreeFold b
trivialFold = TreeFold(  #327 (line in Coconut source)
    lambda *_: mempty,  #328 (line in Coconut source)
    lambda _options, _name, xs: mconcat(xs),  #329 (line in Coconut source)
    lambda _options, _resource, func: func(_not_running),  #330 (line in Coconut source)
    lambda _options, _dependency, _pattern, x: x)  #331 (line in Coconut source)


@_coconut_tco  #335 (line in Coconut source)
def foldTestTree(fold: TreeFold, options: OptionSet, tree: TestTree) -> T.Any:  #335 (line in Coconut source)
    """
    foldTestTree :: Monoid b => TreeFold b -> OptionSet -> TestTree -> b
    -- folds the tests that the options' pattern selects
    """  #339 (line in Coconut source)
    return _coconut_tail_call_of(foldTestTree0)(mempty, fold, options, tree)  #340 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(foldTestTree)  #335 (line in Coconut source)


@_coconut_tco  #343 (line in Coconut source)
def foldTestTree0(empty: T.Any, fold: TreeFold, options: OptionSet, tree: TestTree) -> T.Any:  #343 (line in Coconut source)
    """
    foldTestTree0 :: b -> TreeFold b -> OptionSet -> TestTree -> b
    -- foldTestTree, with the result for a tree without any tests
    """  #347 (line in Coconut source)
    return _coconut_tail_call_of(maybe)(empty, _coconut_partial(_fold_selected, fold), _select(False, _located(options, (), tree))[1])  #348 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(foldTestTree0)  #343 (line in Coconut source)


class _coconut_union__Located(_coconut.union_base):  #351 (line in Coconut source)
    """A tree in which each node has its options and path, and options aren't changed or asked for any more."""  #352 (line in Coconut source)
    __slots__ = ()  #351 (line in Coconut source)
    if TYPE_CHECKING:  #351 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[_Test], _coconut.typing.Type[_Group], _coconut.typing.Type[_Resource], _coconut.typing.Type[_After]], ...]]'  #351 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union__Located]]'  #351 (line in Coconut source)
    else:  #351 (line in Coconut source)
        _coconut_union_variants = ('_Test', '_Group', '_Resource', '_After')  #351 (line in Coconut source)
_coconut.class_named(_coconut_py_str('_Located'))(_coconut_union__Located)  #351 (line in Coconut source)
class _Test(_coconut_union__Located, _coconut.typing.NamedTuple("_Test", [("options", 'OptionSet'), ("path", 'Path'), ("test", 'T.Any')]), _coconut.union_variant):  #353 (line in Coconut source)
    __slots__ = ()  #353 (line in Coconut source)
    _coconut_is_data = True  #353 (line in Coconut source)
    __match_args__ = ('options', 'path', 'test')  #353 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #353 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #353 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #353 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #353 (line in Coconut source)
    def __eq__(self, other):  #353 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #353 (line in Coconut source)
    def __hash__(self):  #353 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #353 (line in Coconut source)
    if not TYPE_CHECKING:  #353 (line in Coconut source)
        options: OptionSet  #353 (line in Coconut source)
        path: Path  #353 (line in Coconut source)
        test: T.Any  #353 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #353 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #353 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #353 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #353 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #353 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (options, path, test,) = _coconut.data_field_getters(3)  #353 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #353 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('options', 'path', 'test'))  #353 (line in Coconut source)
class _Group(_coconut_union__Located, _coconut.typing.NamedTuple("_Group", [("options", 'OptionSet'), ("path", 'Path'), ("name", 'str'), ("trees", '_coconut.typing.Sequence[_Located]')]), _coconut.union_variant):  #354 (line in Coconut source)
    __slots__ = ()  #354 (line in Coconut source)
    _coconut_is_data = True  #354 (line in Coconut source)
    __match_args__ = ('options', 'path', 'name', 'trees')  #354 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #354 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #354 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #354 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #354 (line in Coconut source)
    def __eq__(self, other):  #354 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #354 (line in Coconut source)
    def __hash__(self):  #354 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #354 (line in Coconut source)
    if not TYPE_CHECKING:  #354 (line in Coconut source)
        options: OptionSet  #354 (line in Coconut source)
        path: Path  #354 (line in Coconut source)
        name: str  #354 (line in Coconut source)
        trees: _coconut.typing.Sequence[_Located]  #354 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #354 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #354 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #354 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #354 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #354 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (options, path, name, trees,) = _coconut.data_field_getters(4)  #354 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #354 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('options', 'path', 'name', 'trees'))  #354 (line in Coconut source)
class _Resource(_coconut_union__Located, _coconut.typing.NamedTuple("_Resource", [("options", 'OptionSet'), ("resource", 'ResourceSpec'), ("tree", '_coconut.typing.Callable[[IO[T.Any]], _Located]')]), _coconut.union_variant):  #355 (line in Coconut source)
    __slots__ = ()  #355 (line in Coconut source)
    _coconut_is_data = True  #355 (line in Coconut source)
    __match_args__ = ('options', 'resource', 'tree')  #355 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #355 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #355 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #355 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #355 (line in Coconut source)
    def __eq__(self, other):  #355 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #355 (line in Coconut source)
    def __hash__(self):  #355 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #355 (line in Coconut source)
    if not TYPE_CHECKING:  #355 (line in Coconut source)
        options: OptionSet  #355 (line in Coconut source)
        resource: ResourceSpec  #355 (line in Coconut source)
        tree: _coconut.typing.Callable[[IO[T.Any]], _Located]  #355 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #355 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #355 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #355 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #355 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #355 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (options, resource, tree,) = _coconut.data_field_getters(3)  #355 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #355 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('options', 'resource', 'tree'))  #355 (line in Coconut source)
class _After(_coconut_union__Located, _coconut.typing.NamedTuple("_After", [("options", 'OptionSet'), ("dependency", 'DependencyType'), ("pattern", 'Expr'), ("tree", '_Located')]), _coconut.union_variant):  #356 (line in Coconut source)
    __slots__ = ()  #356 (line in Coconut source)
    _coconut_is_data = True  #356 (line in Coconut source)
    __match_args__ = ('options', 'dependency', 'pattern', 'tree')  #356 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #356 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #356 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #356 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #356 (line in Coconut source)
    def __eq__(self, other):  #356 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #356 (line in Coconut source)
    def __hash__(self):  #356 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #356 (line in Coconut source)
    if not TYPE_CHECKING:  #356 (line in Coconut source)
        options: OptionSet  #356 (line in Coconut source)
        dependency: DependencyType  #356 (line in Coconut source)
        pattern: Expr  #356 (line in Coconut source)
        tree: _Located  #356 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #356 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #356 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #356 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #356 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #356 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (options, dependency, pattern, tree,) = _coconut.data_field_getters(4)  #356 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #356 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('options', 'dependency', 'pattern', 'tree'))  #356 (line in Coconut source)


if TYPE_CHECKING:  #351 (line in Coconut source)
    _Located = _Test | _Group | _Resource | _After  #351 (line in Coconut source)
else:  #351 (line in Coconut source)
    _coconut_union__Located.__union_variants__ = (_Test, _Group, _Resource, _After)  #351 (line in Coconut source)
    _coconut_union__Located.__union__ = _coconut_union__Located  #351 (line in Coconut source)
    _Located = _coconut_union__Located  #351 (line in Coconut source)

if TYPE_CHECKING:  #359 (line in Coconut source)
    @_coconut_tco  #359 (line in Coconut source)
    def _located(options: OptionSet, path: Path, tree: TestTree) -> _Located:  #359 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #359 (line in Coconut source)
    def _coconut_case_def_exhaustiveness_check_0_0(options: OptionSet, path: Path, tree: TestTree) -> None:  #359 (line in Coconut source)
        if _coconut.isinstance(tree, SingleTest) or _coconut.isinstance(tree, TestGroup) or _coconut.isinstance(tree, PlusTestOptions) or _coconut.isinstance(tree, WithResource) or _coconut.isinstance(tree, AskOptions) or _coconut.isinstance(tree, After):  #359 (line in Coconut source)
            pass  #359 (line in Coconut source)
        else:  #359 (line in Coconut source)
            _coconut.match_must_be_total(tree)  #359 (line in Coconut source)

else:  #359 (line in Coconut source)
    @_coconut_tco  #359 (line in Coconut source)
    @_coconut_match_params('3 options, path, tree', {"options": 'OptionSet', "path": 'Path', "tree": 'TestTree', "return": '_Located'})  #360 (line in Coconut source)
    def _located(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #359 (line in Coconut source)

        def _coconut_mock_0(*_coconut_match_args, **_coconut_match_kwargs):  # type: (...) -> _coconut.typing.Any  #359 (line in Coconut source)
            return (_coconut_match_args, _coconut_match_kwargs,)  #359 (line in Coconut source)
        while True:  #359 (line in Coconut source)
            _coconut_match_check_0 = False  # type: _coconut.bool  #359 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #359 (line in Coconut source)

            if TYPE_CHECKING:  #359 (line in Coconut source)
                _coconut_match_args_orig = _coconut_match_args  #359 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #359 (line in Coconut source)
            if not _coconut_match_check_0:  #361 (line in Coconut source)
                if TYPE_CHECKING:  #361 (line in Coconut source)
                    _coconut_match_set_name_options = _coconut_sentinel  #361 (line in Coconut source)
                    _coconut_match_set_name_path = _coconut_sentinel  #361 (line in Coconut source)
                    _coconut_match_set_name_name = _coconut_sentinel  #361 (line in Coconut source)
                    _coconut_match_set_name_test = _coconut_sentinel  #361 (line in Coconut source)
                    options = _coconut_sentinel  #361 (line in Coconut source)
                    path = _coconut_sentinel  #361 (line in Coconut source)
                    name = _coconut_sentinel  #361 (line in Coconut source)
                    test = _coconut_sentinel  #361 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("options" not in _coconut_match_kwargs) and ("path" not in _coconut_match_kwargs):  #361 (line in Coconut source)
                    _coconut_match_set_name_options = _coconut_match_args[0]  #361 (line in Coconut source)
                    _coconut_match_set_name_path = _coconut_match_args[1]  #361 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_args[2]  #361 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_2, SingleTest):  #361 (line in Coconut source)
                        _coconut_match_temp_3 = _coconut_match_temp_2 if _coconut_type(_coconut_match_temp_2) is SingleTest and _coconut.len(_coconut_match_temp_2) == 2 else _coconut_match_data_fields(_coconut_match_temp_2, SingleTest, 'SingleTest', 2)  #361 (line in Coconut source)
                        if _coconut_match_temp_3 is not None:  #361 (line in Coconut source)
                            _coconut_match_set_name_name = _coconut_match_temp_3[0]  #361 (line in Coconut source)
                            _coconut_match_set_name_test = _coconut_match_temp_3[1]  #361 (line in Coconut source)
                            if not _coconut_match_kwargs:  #361 (line in Coconut source)
                                _coconut_match_check_0 = True  #361 (line in Coconut source)
                if _coconut_match_check_0:  #361 (line in Coconut source)
                    options = _coconut_match_set_name_options  #361 (line in Coconut source)
                    path = _coconut_match_set_name_path  #361 (line in Coconut source)
                    name = _coconut_match_set_name_name  #361 (line in Coconut source)
                    test = _coconut_match_set_name_test  #361 (line in Coconut source)

                    return _Test(options, (*path, name), test)  #361 (line in Coconut source)

            if not _coconut_match_check_0:  #362 (line in Coconut source)
                if TYPE_CHECKING:  #362 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #362 (line in Coconut source)
                    _coconut_match_set_name_options = _coconut_sentinel  #362 (line in Coconut source)
                    _coconut_match_set_name_path = _coconut_sentinel  #362 (line in Coconut source)
                    _coconut_match_set_name_name = _coconut_sentinel  #362 (line in Coconut source)
                    _coconut_match_set_name_trees = _coconut_sentinel  #362 (line in Coconut source)
                    options = _coconut_sentinel  #362 (line in Coconut source)
                    path = _coconut_sentinel  #362 (line in Coconut source)
                    name = _coconut_sentinel  #362 (line in Coconut source)
                    trees = _coconut_sentinel  #362 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("options" not in _coconut_match_kwargs) and ("path" not in _coconut_match_kwargs):  #362 (line in Coconut source)
                    _coconut_match_set_name_options = _coconut_match_args[0]  #362 (line in Coconut source)
                    _coconut_match_set_name_path = _coconut_match_args[1]  #362 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_args[2]  #362 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_4, TestGroup):  #362 (line in Coconut source)
                        _coconut_match_temp_5 = _coconut_match_temp_4 if _coconut_type(_coconut_match_temp_4) is TestGroup and _coconut.len(_coconut_match_temp_4) == 2 else _coconut_match_data_fields(_coconut_match_temp_4, TestGroup, 'TestGroup', 2)  #362 (line in Coconut source)
                        if _coconut_match_temp_5 is not None:  #362 (line in Coconut source)
                            _coconut_match_set_name_name = _coconut_match_temp_5[0]  #362 (line in Coconut source)
                            _coconut_match_set_name_trees = _coconut_match_temp_5[1]  #362 (line in Coconut source)
                            if not _coconut_match_kwargs:  #362 (line in Coconut source)
                                _coconut_match_check_0 = True  #362 (line in Coconut source)
                if _coconut_match_check_0:  #362 (line in Coconut source)
                    options = _coconut_match_set_name_options  #362 (line in Coconut source)
                    path = _coconut_match_set_name_path  #362 (line in Coconut source)
                    name = _coconut_match_set_name_name  #362 (line in Coconut source)
                    trees = _coconut_match_set_name_trees  #362 (line in Coconut source)

                    inside = (*path, name)  #363 (line in Coconut source)
                    return _Group(options, inside, name, [_located(options, inside, t) for t in trees])  #364 (line in Coconut source)

            if not _coconut_match_check_0:  #365 (line in Coconut source)
                if TYPE_CHECKING:  #365 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #365 (line in Coconut source)
                    _coconut_match_set_name_options = _coconut_sentinel  #365 (line in Coconut source)
                    _coconut_match_set_name_path = _coconut_sentinel  #365 (line in Coconut source)
                    _coconut_match_set_name_change = _coconut_sentinel  #365 (line in Coconut source)
                    _coconut_match_set_name_tree = _coconut_sentinel  #365 (line in Coconut source)
                    options = _coconut_sentinel  #365 (line in Coconut source)
                    path = _coconut_sentinel  #365 (line in Coconut source)
                    change = _coconut_sentinel  #365 (line in Coconut source)
                    tree = _coconut_sentinel  #365 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("options" not in _coconut_match_kwargs) and ("path" not in _coconut_match_kwargs):  #365 (line in Coconut source)
                    _coconut_match_set_name_options = _coconut_match_args[0]  #365 (line in Coconut source)
                    _coconut_match_set_name_path = _coconut_match_args[1]  #365 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_args[2]  #365 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_6, PlusTestOptions):  #365 (line in Coconut source)
                        _coconut_match_temp_7 = _coconut_match_temp_6 if _coconut_type(_coconut_match_temp_6) is PlusTestOptions and _coconut.len(_coconut_match_temp_6) == 2 else _coconut_match_data_fields(_coconut_match_temp_6, PlusTestOptions, 'PlusTestOptions', 2)  #365 (line in Coconut source)
                        if _coconut_match_temp_7 is not None:  #365 (line in Coconut source)
                            _coconut_match_set_name_change = _coconut_match_temp_7[0]  #365 (line in Coconut source)
                            _coconut_match_set_name_tree = _coconut_match_temp_7[1]  #365 (line in Coconut source)
                            if not _coconut_match_kwargs:  #365 (line in Coconut source)
                                _coconut_match_check_0 = True  #365 (line in Coconut source)
                if _coconut_match_check_0:  #365 (line in Coconut source)
                    options = _coconut_match_set_name_options  #365 (line in Coconut source)
                    path = _coconut_match_set_name_path  #365 (line in Coconut source)
                    change = _coconut_match_set_name_change  #365 (line in Coconut source)
                    tree = _coconut_match_set_name_tree  #365 (line in Coconut source)

                    try:  #365 (line in Coconut source)
                        _coconut_tre_check_0 = _located is _coconut_recursive_func_0  #365 (line in Coconut source)
                    except _coconut.NameError:  #365 (line in Coconut source)
                        _coconut_tre_check_0 = False  #365 (line in Coconut source)
                    if _coconut_tre_check_0:  #365 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_0(change(options), path, tree)  #365 (line in Coconut source)
                        continue  #365 (line in Coconut source)
                    else:  #365 (line in Coconut source)
                        return _coconut_tail_call_of(_located)(change(options), path, tree)  #365 (line in Coconut source)


            if not _coconut_match_check_0:  #366 (line in Coconut source)
                if TYPE_CHECKING:  #366 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #366 (line in Coconut source)
                    _coconut_match_set_name_options = _coconut_sentinel  #366 (line in Coconut source)
                    _coconut_match_set_name_path = _coconut_sentinel  #366 (line in Coconut source)
                    _coconut_match_set_name_resource = _coconut_sentinel  #366 (line in Coconut source)
                    _coconut_match_set_name_tree = _coconut_sentinel  #366 (line in Coconut source)
                    options = _coconut_sentinel  #366 (line in Coconut source)
                    path = _coconut_sentinel  #366 (line in Coconut source)
                    resource = _coconut_sentinel  #366 (line in Coconut source)
                    tree = _coconut_sentinel  #366 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("options" not in _coconut_match_kwargs) and ("path" not in _coconut_match_kwargs):  #366 (line in Coconut source)
                    _coconut_match_set_name_options = _coconut_match_args[0]  #366 (line in Coconut source)
                    _coconut_match_set_name_path = _coconut_match_args[1]  #366 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_args[2]  #366 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_8, WithResource):  #366 (line in Coconut source)
                        _coconut_match_temp_9 = _coconut_match_temp_8 if _coconut_type(_coconut_match_temp_8) is WithResource and _coconut.len(_coconut_match_temp_8) == 2 else _coconut_match_data_fields(_coconut_match_temp_8, WithResource, 'WithResource', 2)  #366 (line in Coconut source)
                        if _coconut_match_temp_9 is not None:  #366 (line in Coconut source)
                            _coconut_match_set_name_resource = _coconut_match_temp_9[0]  #366 (line in Coconut source)
                            _coconut_match_set_name_tree = _coconut_match_temp_9[1]  #366 (line in Coconut source)
                            if not _coconut_match_kwargs:  #366 (line in Coconut source)
                                _coconut_match_check_0 = True  #366 (line in Coconut source)
                if _coconut_match_check_0:  #366 (line in Coconut source)
                    options = _coconut_match_set_name_options  #366 (line in Coconut source)
                    path = _coconut_match_set_name_path  #366 (line in Coconut source)
                    resource = _coconut_match_set_name_resource  #366 (line in Coconut source)
                    tree = _coconut_match_set_name_tree  #366 (line in Coconut source)

                    return _Resource(options, resource, lambda get: _located(options, path, tree(get)))  #367 (line in Coconut source)

            if not _coconut_match_check_0:  #368 (line in Coconut source)
                if TYPE_CHECKING:  #368 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #368 (line in Coconut source)
                    _coconut_match_set_name_options = _coconut_sentinel  #368 (line in Coconut source)
                    _coconut_match_set_name_path = _coconut_sentinel  #368 (line in Coconut source)
                    _coconut_match_set_name_tree = _coconut_sentinel  #368 (line in Coconut source)
                    options = _coconut_sentinel  #368 (line in Coconut source)
                    path = _coconut_sentinel  #368 (line in Coconut source)
                    tree = _coconut_sentinel  #368 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("options" not in _coconut_match_kwargs) and ("path" not in _coconut_match_kwargs):  #368 (line in Coconut source)
                    _coconut_match_set_name_options = _coconut_match_args[0]  #368 (line in Coconut source)
                    _coconut_match_set_name_path = _coconut_match_args[1]  #368 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_args[2]  #368 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_10, AskOptions):  #368 (line in Coconut source)
                        _coconut_match_temp_11 = _coconut_match_temp_10 if _coconut_type(_coconut_match_temp_10) is AskOptions and _coconut.len(_coconut_match_temp_10) == 1 else _coconut_match_data_fields(_coconut_match_temp_10, AskOptions, 'AskOptions', 1)  #368 (line in Coconut source)
                        if _coconut_match_temp_11 is not None:  #368 (line in Coconut source)
                            _coconut_match_set_name_tree = _coconut_match_temp_11[0]  #368 (line in Coconut source)
                            if not _coconut_match_kwargs:  #368 (line in Coconut source)
                                _coconut_match_check_0 = True  #368 (line in Coconut source)
                if _coconut_match_check_0:  #368 (line in Coconut source)
                    options = _coconut_match_set_name_options  #368 (line in Coconut source)
                    path = _coconut_match_set_name_path  #368 (line in Coconut source)
                    tree = _coconut_match_set_name_tree  #368 (line in Coconut source)

                    return _coconut_tail_call_of(_located)(options, path, tree(options))  #368 (line in Coconut source)

            if not _coconut_match_check_0:  #369 (line in Coconut source)
                if TYPE_CHECKING:  #369 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #369 (line in Coconut source)
                    _coconut_match_set_name_options = _coconut_sentinel  #369 (line in Coconut source)
                    _coconut_match_set_name_path = _coconut_sentinel  #369 (line in Coconut source)
                    _coconut_match_set_name_dependency = _coconut_sentinel  #369 (line in Coconut source)
                    _coconut_match_set_name_pattern = _coconut_sentinel  #369 (line in Coconut source)
                    _coconut_match_set_name_tree = _coconut_sentinel  #369 (line in Coconut source)
                    options = _coconut_sentinel  #369 (line in Coconut source)
                    path = _coconut_sentinel  #369 (line in Coconut source)
                    dependency = _coconut_sentinel  #369 (line in Coconut source)
                    pattern = _coconut_sentinel  #369 (line in Coconut source)
                    tree = _coconut_sentinel  #369 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("options" not in _coconut_match_kwargs) and ("path" not in _coconut_match_kwargs):  #369 (line in Coconut source)
                    _coconut_match_set_name_options = _coconut_match_args[0]  #369 (line in Coconut source)
                    _coconut_match_set_name_path = _coconut_match_args[1]  #369 (line in Coconut source)
                    _coconut_match_temp_12 = _coconut_match_args[2]  #369 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_12, After):  #369 (line in Coconut source)
                        _coconut_match_temp_13 = _coconut_match_temp_12 if _coconut_type(_coconut_match_temp_12) is After and _coconut.len(_coconut_match_temp_12) == 3 else _coconut_match_data_fields(_coconut_match_temp_12, After, 'After', 3)  #369 (line in Coconut source)
                        if _coconut_match_temp_13 is not None:  #369 (line in Coconut source)
                            _coconut_match_set_name_dependency = _coconut_match_temp_13[0]  #369 (line in Coconut source)
                            _coconut_match_set_name_pattern = _coconut_match_temp_13[1]  #369 (line in Coconut source)
                            _coconut_match_set_name_tree = _coconut_match_temp_13[2]  #369 (line in Coconut source)
                            if not _coconut_match_kwargs:  #369 (line in Coconut source)
                                _coconut_match_check_0 = True  #369 (line in Coconut source)
                if _coconut_match_check_0:  #369 (line in Coconut source)
                    options = _coconut_match_set_name_options  #369 (line in Coconut source)
                    path = _coconut_match_set_name_path  #369 (line in Coconut source)
                    dependency = _coconut_match_set_name_dependency  #369 (line in Coconut source)
                    pattern = _coconut_match_set_name_pattern  #369 (line in Coconut source)
                    tree = _coconut_match_set_name_tree  #369 (line in Coconut source)

                    return _After(options, dependency, pattern, _located(options, path, tree))  #370 (line in Coconut source)



            if _coconut_match_check_0 is False:  #359 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def _located:', _coconut_match_args, _coconut_match_kwargs)  #359 (line in Coconut source)
            return None  #359 (line in Coconut source)

    _coconut_recursive_func_0 = _located  #359 (line in Coconut source)



if TYPE_CHECKING:  #373 (line in Coconut source)
    _Selected = _coconut.TypeAliasType("_Selected", '(_coconut.typing.Tuple[bool, Maybe[_Located]])')  # type: _coconut.typing.TypeAlias  #373 (line in Coconut source)
else:  #373 (line in Coconut source)
    _Selected = _coconut_type_alias('_Selected', '(_coconut.typing.Tuple[bool, Maybe[_Located]])', _coconut.globals())  #373 (line in Coconut source)



if TYPE_CHECKING:  #376 (line in Coconut source)
    def _select(forced: bool, tree: _Located) -> _Selected:  #376 (line in Coconut source)
        """
    Whether any test in a tree is selected, and the tree with only those that
    are. If forced, all of them are, since a selected test depends on them.
    """  #376 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #376 (line in Coconut source)
else:  #376 (line in Coconut source)
    @_coconut_match_params('0 forced, tree', {"forced": 'bool', "tree": '_Located', "return": '_Selected'})  #376 (line in Coconut source)
    def _select(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #376 (line in Coconut source)
        """
    Whether any test in a tree is selected, and the tree with only those that
    are. If forced, all of them are, since a selected test depends on them.
    """  #376 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #376 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #376 (line in Coconut source)

        if TYPE_CHECKING:  #376 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #376 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #376 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #376 (line in Coconut source)
        if not _coconut_match_check_1:  #382 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #382 (line in Coconut source)
            if TYPE_CHECKING:  #382 (line in Coconut source)
                _coconut_match_set_name_forced = _coconut_sentinel  #382 (line in Coconut source)
                _coconut_match_set_name_tree = _coconut_sentinel  #382 (line in Coconut source)
                forced = _coconut_sentinel  #382 (line in Coconut source)
                tree = _coconut_sentinel  #382 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("forced" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("tree" in _coconut_match_kwargs)):  #382 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("forced")  #382 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("tree")  #382 (line in Coconut source)
                _coconut_match_set_name_forced = _coconut_match_temp_14  #382 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_15, _Test):  #382 (line in Coconut source)
                    _coconut_match_set_name_tree = _coconut_match_temp_15  #382 (line in Coconut source)
                    if not _coconut_match_kwargs:  #382 (line in Coconut source)
                        _coconut_match_check_1 = True  #382 (line in Coconut source)
            if _coconut_match_check_1:  #382 (line in Coconut source)
                forced = _coconut_match_set_name_forced  #382 (line in Coconut source)
                tree = _coconut_match_set_name_tree  #382 (line in Coconut source)

                selected = forced or testPatternMatches(lookupOption(TestPattern, tree.options), tree.path)  #383 (line in Coconut source)
                return (selected, Just(tree) if selected else nothing)  #384 (line in Coconut source)

        if not _coconut_match_check_1:  #385 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #385 (line in Coconut source)
            if TYPE_CHECKING:  #385 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #385 (line in Coconut source)
                _coconut_match_set_name_forced = _coconut_sentinel  #385 (line in Coconut source)
                _coconut_match_set_name_options = _coconut_sentinel  #385 (line in Coconut source)
                _coconut_match_set_name_path = _coconut_sentinel  #385 (line in Coconut source)
                _coconut_match_set_name_name = _coconut_sentinel  #385 (line in Coconut source)
                _coconut_match_set_name_trees = _coconut_sentinel  #385 (line in Coconut source)
                forced = _coconut_sentinel  #385 (line in Coconut source)
                options = _coconut_sentinel  #385 (line in Coconut source)
                path = _coconut_sentinel  #385 (line in Coconut source)
                name = _coconut_sentinel  #385 (line in Coconut source)
                trees = _coconut_sentinel  #385 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("forced" not in _coconut_match_kwargs):  #385 (line in Coconut source)
                _coconut_match_set_name_forced = _coconut_match_args[0]  #385 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_match_args[1]  #385 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_16, _Group):  #385 (line in Coconut source)
                    _coconut_match_temp_17 = _coconut_match_temp_16 if _coconut_type(_coconut_match_temp_16) is _Group and _coconut.len(_coconut_match_temp_16) == 4 else _coconut_match_data_fields(_coconut_match_temp_16, _Group, '_Group', 4)  #385 (line in Coconut source)
                    if _coconut_match_temp_17 is not None:  #385 (line in Coconut source)
                        _coconut_match_set_name_options = _coconut_match_temp_17[0]  #385 (line in Coconut source)
                        _coconut_match_set_name_path = _coconut_match_temp_17[1]  #385 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_17[2]  #385 (line in Coconut source)
                        _coconut_match_set_name_trees = _coconut_match_temp_17[3]  #385 (line in Coconut source)
                        if not _coconut_match_kwargs:  #385 (line in Coconut source)
                            _coconut_match_check_1 = True  #385 (line in Coconut source)
            if _coconut_match_check_1:  #385 (line in Coconut source)
                forced = _coconut_match_set_name_forced  #385 (line in Coconut source)
                options = _coconut_match_set_name_options  #385 (line in Coconut source)
                path = _coconut_match_set_name_path  #385 (line in Coconut source)
                name = _coconut_match_set_name_name  #385 (line in Coconut source)
                trees = _coconut_match_set_name_trees  #385 (line in Coconut source)

                any_selected, chosen = _select_all(forced, lookupOption(ExecutionMode, options), trees)  #386 (line in Coconut source)
                return (any_selected, Just(_Group(options, path, name, chosen)) if chosen else nothing)  #387 (line in Coconut source)

        if not _coconut_match_check_1:  #388 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #388 (line in Coconut source)
            if TYPE_CHECKING:  #388 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #388 (line in Coconut source)
                _coconut_match_set_name_forced = _coconut_sentinel  #388 (line in Coconut source)
                _coconut_match_set_name_options = _coconut_sentinel  #388 (line in Coconut source)
                _coconut_match_set_name_resource = _coconut_sentinel  #388 (line in Coconut source)
                _coconut_match_set_name_tree = _coconut_sentinel  #388 (line in Coconut source)
                forced = _coconut_sentinel  #388 (line in Coconut source)
                options = _coconut_sentinel  #388 (line in Coconut source)
                resource = _coconut_sentinel  #388 (line in Coconut source)
                tree = _coconut_sentinel  #388 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("forced" not in _coconut_match_kwargs):  #388 (line in Coconut source)
                _coconut_match_set_name_forced = _coconut_match_args[0]  #388 (line in Coconut source)
                _coconut_match_temp_18 = _coconut_match_args[1]  #388 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_18, _Resource):  #388 (line in Coconut source)
                    _coconut_match_temp_19 = _coconut_match_temp_18 if _coconut_type(_coconut_match_temp_18) is _Resource and _coconut.len(_coconut_match_temp_18) == 3 else _coconut_match_data_fields(_coconut_match_temp_18, _Resource, '_Resource', 3)  #388 (line in Coconut source)
                    if _coconut_match_temp_19 is not None:  #388 (line in Coconut source)
                        _coconut_match_set_name_options = _coconut_match_temp_19[0]  #388 (line in Coconut source)
                        _coconut_match_set_name_resource = _coconut_match_temp_19[1]  #388 (line in Coconut source)
                        _coconut_match_set_name_tree = _coconut_match_temp_19[2]  #388 (line in Coconut source)
                        if not _coconut_match_kwargs:  #388 (line in Coconut source)
                            _coconut_match_check_1 = True  #388 (line in Coconut source)
            if _coconut_match_check_1:  #388 (line in Coconut source)
                forced = _coconut_match_set_name_forced  #388 (line in Coconut source)
                options = _coconut_match_set_name_options  #388 (line in Coconut source)
                resource = _coconut_match_set_name_resource  #388 (line in Coconut source)
                tree = _coconut_match_set_name_tree  #388 (line in Coconut source)

                selected, chosen = _select(forced, tree(_not_running))  #389 (line in Coconut source)
                return (selected, (fmap)(const(_Resource(  #390 (line in Coconut source)
                    options, resource, lambda get: _just(_select(forced, tree(get))[1]))), chosen))  #391 (line in Coconut source)

        if not _coconut_match_check_1:  #393 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #393 (line in Coconut source)
            if TYPE_CHECKING:  #393 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #393 (line in Coconut source)
                _coconut_match_set_name_forced = _coconut_sentinel  #393 (line in Coconut source)
                _coconut_match_set_name_options = _coconut_sentinel  #393 (line in Coconut source)
                _coconut_match_set_name_dependency = _coconut_sentinel  #393 (line in Coconut source)
                _coconut_match_set_name_pattern = _coconut_sentinel  #393 (line in Coconut source)
                _coconut_match_set_name_tree = _coconut_sentinel  #393 (line in Coconut source)
                forced = _coconut_sentinel  #393 (line in Coconut source)
                options = _coconut_sentinel  #393 (line in Coconut source)
                dependency = _coconut_sentinel  #393 (line in Coconut source)
                pattern = _coconut_sentinel  #393 (line in Coconut source)
                tree = _coconut_sentinel  #393 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("forced" not in _coconut_match_kwargs):  #393 (line in Coconut source)
                _coconut_match_set_name_forced = _coconut_match_args[0]  #393 (line in Coconut source)
                _coconut_match_temp_20 = _coconut_match_args[1]  #393 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_20, _After):  #393 (line in Coconut source)
                    _coconut_match_temp_21 = _coconut_match_temp_20 if _coconut_type(_coconut_match_temp_20) is _After and _coconut.len(_coconut_match_temp_20) == 4 else _coconut_match_data_fields(_coconut_match_temp_20, _After, '_After', 4)  #393 (line in Coconut source)
                    if _coconut_match_temp_21 is not None:  #393 (line in Coconut source)
                        _coconut_match_set_name_options = _coconut_match_temp_21[0]  #393 (line in Coconut source)
                        _coconut_match_set_name_dependency = _coconut_match_temp_21[1]  #393 (line in Coconut source)
                        _coconut_match_set_name_pattern = _coconut_match_temp_21[2]  #393 (line in Coconut source)
                        _coconut_match_set_name_tree = _coconut_match_temp_21[3]  #393 (line in Coconut source)
                        if not _coconut_match_kwargs:  #393 (line in Coconut source)
                            _coconut_match_check_1 = True  #393 (line in Coconut source)
            if _coconut_match_check_1:  #393 (line in Coconut source)
                forced = _coconut_match_set_name_forced  #393 (line in Coconut source)
                options = _coconut_match_set_name_options  #393 (line in Coconut source)
                dependency = _coconut_match_set_name_dependency  #393 (line in Coconut source)
                pattern = _coconut_match_set_name_pattern  #393 (line in Coconut source)
                tree = _coconut_match_set_name_tree  #393 (line in Coconut source)

                selected, chosen = _select(forced, tree)  #394 (line in Coconut source)
                return (selected, (fmap)(_coconut_partial(_After, options, dependency, pattern), chosen))  #395 (line in Coconut source)



        if _coconut_match_check_1 is False:  #376 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _select:', _coconut_match_args, _coconut_match_kwargs)  #376 (line in Coconut source)




@_coconut_tco  #398 (line in Coconut source)
def _just(tree: Maybe[_Located]) -> _Located:  #398 (line in Coconut source)
    return _coconut_tail_call_of(maybe)(_Group(OptionSet(), (), "", ()), ident, tree)  #398 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_just)  #398 (line in Coconut source)


if TYPE_CHECKING:  #401 (line in Coconut source)
    def _select_all(forced: bool, mode: ExecutionMode, trees: _coconut.typing.Sequence[_Located]) -> (_coconut.typing.Tuple[bool, T.List[_Located]]):  #401 (line in Coconut source)
        """_select for the trees in a group."""  #401 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #401 (line in Coconut source)
else:  #401 (line in Coconut source)
    @_coconut_match_params('2 forced, mode, trees', {"forced": 'bool', "mode": 'ExecutionMode', "trees": '_coconut.typing.Sequence[_Located]', "return": '(_coconut.typing.Tuple[bool, T.List[_Located]])'})  #401 (line in Coconut source)
    def _select_all(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #401 (line in Coconut source)
        """_select for the trees in a group."""  #401 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #401 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #401 (line in Coconut source)

        if TYPE_CHECKING:  #401 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #401 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #401 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #401 (line in Coconut source)
        if not _coconut_match_check_2:  #404 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #404 (line in Coconut source)
            if TYPE_CHECKING:  #404 (line in Coconut source)
                _coconut_match_set_name_forced = _coconut_sentinel  #404 (line in Coconut source)
                _coconut_match_set_name_trees = _coconut_sentinel  #404 (line in Coconut source)
                forced = _coconut_sentinel  #404 (line in Coconut source)
                trees = _coconut_sentinel  #404 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("forced" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("trees" in _coconut_match_kwargs)):  #404 (line in Coconut source)
                _coconut_match_set_name_forced = _coconut_match_args[0]  #404 (line in Coconut source)
                _coconut_match_temp_22 = _coconut_match_args[1]  #404 (line in Coconut source)
                _coconut_match_temp_23 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("trees")  #404 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_22, Dependent):  #404 (line in Coconut source)
                    _coconut_match_temp_24 = _coconut_match_data_fields(_coconut_match_temp_22, Dependent, 'Dependent', 1)  #404 (line in Coconut source)
                    _coconut_match_set_name_trees = _coconut_match_temp_23  #404 (line in Coconut source)
                    if _coconut_match_temp_24 is not None:  #404 (line in Coconut source)
                        if not _coconut_match_kwargs:  #404 (line in Coconut source)
                            _coconut_match_check_2 = True  #404 (line in Coconut source)
            if _coconut_match_check_2:  #404 (line in Coconut source)
                forced = _coconut_match_set_name_forced  #404 (line in Coconut source)
                trees = _coconut_match_set_name_trees  #404 (line in Coconut source)
# (from the last to the first, since each depends on those before it)
                results = list(scan(  #406 (line in Coconut source)
                    lambda acc, tree: _select(acc[0], tree), reversed(trees), (forced, T.cast(Maybe[_Located], nothing))))  #407 (line in Coconut source)
                return (results[-1][0], _chosen(reversed(results)))  #409 (line in Coconut source)

        if not _coconut_match_check_2:  #410 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #410 (line in Coconut source)
            if TYPE_CHECKING:  #410 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #410 (line in Coconut source)
                _coconut_match_set_name_forced = _coconut_sentinel  #410 (line in Coconut source)
                _coconut_match_set_name_trees = _coconut_sentinel  #410 (line in Coconut source)
                forced = _coconut_sentinel  #410 (line in Coconut source)
                trees = _coconut_sentinel  #410 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("forced" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("trees" in _coconut_match_kwargs)):  #410 (line in Coconut source)
                _coconut_match_set_name_forced = _coconut_match_args[0]  #410 (line in Coconut source)
                _coconut_match_temp_25 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("trees")  #410 (line in Coconut source)
                _coconut_match_set_name_trees = _coconut_match_temp_25  #410 (line in Coconut source)
                if not _coconut_match_kwargs:  #410 (line in Coconut source)
                    _coconut_match_check_2 = True  #410 (line in Coconut source)
            if _coconut_match_check_2:  #410 (line in Coconut source)
                forced = _coconut_match_set_name_forced  #410 (line in Coconut source)
                trees = _coconut_match_set_name_trees  #410 (line in Coconut source)

                results = [_select(forced, tree) for tree in trees]  #411 (line in Coconut source)
                return (any((selected for selected, _ in results)), _chosen(results))  #412 (line in Coconut source)



        if _coconut_match_check_2 is False:  #401 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _select_all:', _coconut_match_args, _coconut_match_kwargs)  #401 (line in Coconut source)




def _chosen(results: _coconut.typing.Iterable[_Selected]) -> T.List[_Located]:  #415 (line in Coconut source)
    return [tree for _, found in results for tree in found]  #415 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_chosen)  #415 (line in Coconut source)


if TYPE_CHECKING:  #418 (line in Coconut source)
    @_coconut_tco  #418 (line in Coconut source)
    def _fold_selected(fold: TreeFold, tree: _Located) -> T.Any:  #418 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #418 (line in Coconut source)
    def _coconut_case_def_exhaustiveness_check_0_1(fold: TreeFold, tree: _Located) -> None:  #418 (line in Coconut source)
        if _coconut.isinstance(tree, _Test) or _coconut.isinstance(tree, _Group) or _coconut.isinstance(tree, _Resource) or _coconut.isinstance(tree, _After):  #418 (line in Coconut source)
            pass  #418 (line in Coconut source)
        else:  #418 (line in Coconut source)
            _coconut.match_must_be_total(tree)  #418 (line in Coconut source)

else:  #418 (line in Coconut source)
    @_coconut_tco  #418 (line in Coconut source)
    @_coconut_match_params('2 fold, tree', {"fold": 'TreeFold', "tree": '_Located', "return": 'T.Any'})  #419 (line in Coconut source)
    def _fold_selected(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #418 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #418 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #418 (line in Coconut source)

        if TYPE_CHECKING:  #418 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #418 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #418 (line in Coconut source)
        if not _coconut_match_check_3:  #420 (line in Coconut source)
            if TYPE_CHECKING:  #420 (line in Coconut source)
                _coconut_match_set_name_fold = _coconut_sentinel  #420 (line in Coconut source)
                _coconut_match_set_name_options = _coconut_sentinel  #420 (line in Coconut source)
                _coconut_match_set_name_path = _coconut_sentinel  #420 (line in Coconut source)
                _coconut_match_set_name_test = _coconut_sentinel  #420 (line in Coconut source)
                fold = _coconut_sentinel  #420 (line in Coconut source)
                options = _coconut_sentinel  #420 (line in Coconut source)
                path = _coconut_sentinel  #420 (line in Coconut source)
                test = _coconut_sentinel  #420 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("fold" not in _coconut_match_kwargs):  #420 (line in Coconut source)
                _coconut_match_set_name_fold = _coconut_match_args[0]  #420 (line in Coconut source)
                _coconut_match_temp_26 = _coconut_match_args[1]  #420 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_26, _Test):  #420 (line in Coconut source)
                    _coconut_match_temp_27 = _coconut_match_temp_26 if _coconut_type(_coconut_match_temp_26) is _Test and _coconut.len(_coconut_match_temp_26) == 3 else _coconut_match_data_fields(_coconut_match_temp_26, _Test, '_Test', 3)  #420 (line in Coconut source)
                    if _coconut_match_temp_27 is not None:  #420 (line in Coconut source)
                        _coconut_match_set_name_options = _coconut_match_temp_27[0]  #420 (line in Coconut source)
                        _coconut_match_set_name_path = _coconut_match_temp_27[1]  #420 (line in Coconut source)
                        _coconut_match_set_name_test = _coconut_match_temp_27[2]  #420 (line in Coconut source)
                        if not _coconut_match_kwargs:  #420 (line in Coconut source)
                            _coconut_match_check_3 = True  #420 (line in Coconut source)
            if _coconut_match_check_3:  #420 (line in Coconut source)
                fold = _coconut_match_set_name_fold  #420 (line in Coconut source)
                options = _coconut_match_set_name_options  #420 (line in Coconut source)
                path = _coconut_match_set_name_path  #420 (line in Coconut source)
                test = _coconut_match_set_name_test  #420 (line in Coconut source)

                return _coconut_tail_call_of(fold.foldSingle)(options, path[-1], test)  #420 (line in Coconut source)

        if not _coconut_match_check_3:  #421 (line in Coconut source)
            if TYPE_CHECKING:  #421 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #421 (line in Coconut source)
                _coconut_match_set_name_fold = _coconut_sentinel  #421 (line in Coconut source)
                _coconut_match_set_name_options = _coconut_sentinel  #421 (line in Coconut source)
                _coconut_match_set_name_name = _coconut_sentinel  #421 (line in Coconut source)
                _coconut_match_set_name_trees = _coconut_sentinel  #421 (line in Coconut source)
                fold = _coconut_sentinel  #421 (line in Coconut source)
                options = _coconut_sentinel  #421 (line in Coconut source)
                name = _coconut_sentinel  #421 (line in Coconut source)
                trees = _coconut_sentinel  #421 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("fold" not in _coconut_match_kwargs):  #421 (line in Coconut source)
                _coconut_match_set_name_fold = _coconut_match_args[0]  #421 (line in Coconut source)
                _coconut_match_temp_28 = _coconut_match_args[1]  #421 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_28, _Group):  #421 (line in Coconut source)
                    _coconut_match_temp_29 = _coconut_match_temp_28 if _coconut_type(_coconut_match_temp_28) is _Group and _coconut.len(_coconut_match_temp_28) == 4 else _coconut_match_data_fields(_coconut_match_temp_28, _Group, '_Group', 4)  #421 (line in Coconut source)
                    if _coconut_match_temp_29 is not None:  #421 (line in Coconut source)
                        _coconut_match_set_name_options = _coconut_match_temp_29[0]  #421 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_29[2]  #421 (line in Coconut source)
                        _coconut_match_set_name_trees = _coconut_match_temp_29[3]  #421 (line in Coconut source)
                        if not _coconut_match_kwargs:  #421 (line in Coconut source)
                            _coconut_match_check_3 = True  #421 (line in Coconut source)
            if _coconut_match_check_3:  #421 (line in Coconut source)
                fold = _coconut_match_set_name_fold  #421 (line in Coconut source)
                options = _coconut_match_set_name_options  #421 (line in Coconut source)
                name = _coconut_match_set_name_name  #421 (line in Coconut source)
                trees = _coconut_match_set_name_trees  #421 (line in Coconut source)

                return _coconut_tail_call_of(fold.foldGroup)(options, name, [_fold_selected(fold, t) for t in trees])  #422 (line in Coconut source)

        if not _coconut_match_check_3:  #423 (line in Coconut source)
            if TYPE_CHECKING:  #423 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #423 (line in Coconut source)
                _coconut_match_set_name_fold = _coconut_sentinel  #423 (line in Coconut source)
                _coconut_match_set_name_options = _coconut_sentinel  #423 (line in Coconut source)
                _coconut_match_set_name_resource = _coconut_sentinel  #423 (line in Coconut source)
                _coconut_match_set_name_tree = _coconut_sentinel  #423 (line in Coconut source)
                fold = _coconut_sentinel  #423 (line in Coconut source)
                options = _coconut_sentinel  #423 (line in Coconut source)
                resource = _coconut_sentinel  #423 (line in Coconut source)
                tree = _coconut_sentinel  #423 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("fold" not in _coconut_match_kwargs):  #423 (line in Coconut source)
                _coconut_match_set_name_fold = _coconut_match_args[0]  #423 (line in Coconut source)
                _coconut_match_temp_30 = _coconut_match_args[1]  #423 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_30, _Resource):  #423 (line in Coconut source)
                    _coconut_match_temp_31 = _coconut_match_temp_30 if _coconut_type(_coconut_match_temp_30) is _Resource and _coconut.len(_coconut_match_temp_30) == 3 else _coconut_match_data_fields(_coconut_match_temp_30, _Resource, '_Resource', 3)  #423 (line in Coconut source)
                    if _coconut_match_temp_31 is not None:  #423 (line in Coconut source)
                        _coconut_match_set_name_options = _coconut_match_temp_31[0]  #423 (line in Coconut source)
                        _coconut_match_set_name_resource = _coconut_match_temp_31[1]  #423 (line in Coconut source)
                        _coconut_match_set_name_tree = _coconut_match_temp_31[2]  #423 (line in Coconut source)
                        if not _coconut_match_kwargs:  #423 (line in Coconut source)
                            _coconut_match_check_3 = True  #423 (line in Coconut source)
            if _coconut_match_check_3:  #423 (line in Coconut source)
                fold = _coconut_match_set_name_fold  #423 (line in Coconut source)
                options = _coconut_match_set_name_options  #423 (line in Coconut source)
                resource = _coconut_match_set_name_resource  #423 (line in Coconut source)
                tree = _coconut_match_set_name_tree  #423 (line in Coconut source)

                return _coconut_tail_call_of(fold.foldResource)(options, resource, lambda get: _fold_selected(fold, tree(get)))  #424 (line in Coconut source)

        if not _coconut_match_check_3:  #425 (line in Coconut source)
            if TYPE_CHECKING:  #425 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #425 (line in Coconut source)
                _coconut_match_set_name_fold = _coconut_sentinel  #425 (line in Coconut source)
                _coconut_match_set_name_options = _coconut_sentinel  #425 (line in Coconut source)
                _coconut_match_set_name_dependency = _coconut_sentinel  #425 (line in Coconut source)
                _coconut_match_set_name_pattern = _coconut_sentinel  #425 (line in Coconut source)
                _coconut_match_set_name_tree = _coconut_sentinel  #425 (line in Coconut source)
                fold = _coconut_sentinel  #425 (line in Coconut source)
                options = _coconut_sentinel  #425 (line in Coconut source)
                dependency = _coconut_sentinel  #425 (line in Coconut source)
                pattern = _coconut_sentinel  #425 (line in Coconut source)
                tree = _coconut_sentinel  #425 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("fold" not in _coconut_match_kwargs):  #425 (line in Coconut source)
                _coconut_match_set_name_fold = _coconut_match_args[0]  #425 (line in Coconut source)
                _coconut_match_temp_32 = _coconut_match_args[1]  #425 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_32, _After):  #425 (line in Coconut source)
                    _coconut_match_temp_33 = _coconut_match_temp_32 if _coconut_type(_coconut_match_temp_32) is _After and _coconut.len(_coconut_match_temp_32) == 4 else _coconut_match_data_fields(_coconut_match_temp_32, _After, '_After', 4)  #425 (line in Coconut source)
                    if _coconut_match_temp_33 is not None:  #425 (line in Coconut source)
                        _coconut_match_set_name_options = _coconut_match_temp_33[0]  #425 (line in Coconut source)
                        _coconut_match_set_name_dependency = _coconut_match_temp_33[1]  #425 (line in Coconut source)
                        _coconut_match_set_name_pattern = _coconut_match_temp_33[2]  #425 (line in Coconut source)
                        _coconut_match_set_name_tree = _coconut_match_temp_33[3]  #425 (line in Coconut source)
                        if not _coconut_match_kwargs:  #425 (line in Coconut source)
                            _coconut_match_check_3 = True  #425 (line in Coconut source)
            if _coconut_match_check_3:  #425 (line in Coconut source)
                fold = _coconut_match_set_name_fold  #425 (line in Coconut source)
                options = _coconut_match_set_name_options  #425 (line in Coconut source)
                dependency = _coconut_match_set_name_dependency  #425 (line in Coconut source)
                pattern = _coconut_match_set_name_pattern  #425 (line in Coconut source)
                tree = _coconut_match_set_name_tree  #425 (line in Coconut source)

                return _coconut_tail_call_of(fold.foldAfter)(options, dependency, pattern, _fold_selected(fold, tree))  #426 (line in Coconut source)



        if _coconut_match_check_3 is False:  #418 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _fold_selected:', _coconut_match_args, _coconut_match_kwargs)  #418 (line in Coconut source)




@_coconut_tco  #429 (line in Coconut source)
def treeOptions(tree: TestTree) -> T.List[Option]:  #429 (line in Coconut source)
    """
    treeOptions :: TestTree -> [OptionDescription]
    -- the options that the kinds of tests in a tree use
    """  #433 (line in Coconut source)
    return _coconut_tail_call_of(uniqueOptionDescriptions)([*foldTestTree0([], trivialFold._replace(  #434 (line in Coconut source)
        foldSingle=lambda _options, _name, test: list(test.__testOptions__),  #435 (line in Coconut source)
        foldGroup=lambda _options, _name, xs: list(flatten(xs))),  #436 (line in Coconut source)
        OptionSet(), tree),])  #437 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(treeOptions)  #429 (line in Coconut source)


__all__ = [  #440 (line in Coconut source)
    "ConsoleFormat",  #441 (line in Coconut source)
    "ConsoleFormatPrinter",  #442 (line in Coconut source)
    "ResultDetailsPrinter",  #443 (line in Coconut source)
    "noResultDetails",  #444 (line in Coconut source)
    "failFormat",  #445 (line in Coconut source)
    "infoFailFormat",  #446 (line in Coconut source)
    "okFormat",  #447 (line in Coconut source)
    "infoOkFormat",  #448 (line in Coconut source)
    "skippedFormat",  #449 (line in Coconut source)
    "FailureReason",  #450 (line in Coconut source)
    "TestThrewException",  #451 (line in Coconut source)
    "TestFailed",  #452 (line in Coconut source)
    "TestTimedOut",  #453 (line in Coconut source)
    "TestDepFailed",  #454 (line in Coconut source)
    "Outcome",  #455 (line in Coconut source)
    "Success",  #456 (line in Coconut source)
    "Failure",  #457 (line in Coconut source)
    "Result",  #458 (line in Coconut source)
    "resultSuccessful",  #459 (line in Coconut source)
    "exceptionResult",  #460 (line in Coconut source)
    "testFailed",  #461 (line in Coconut source)
    "Progress",  #462 (line in Coconut source)
    "emptyProgress",  #463 (line in Coconut source)
    "IsTest",  #464 (line in Coconut source)
    "ResourceSpec",  #465 (line in Coconut source)
    "ResourceError",  #466 (line in Coconut source)
    "NotRunningTests",  #467 (line in Coconut source)
    "UnexpectedState",  #468 (line in Coconut source)
    "UseOutsideOfTest",  #469 (line in Coconut source)
    "DependencyType",  #470 (line in Coconut source)
    "AllSucceed",  #471 (line in Coconut source)
    "AllFinish",  #472 (line in Coconut source)
    "Parallel",  #473 (line in Coconut source)
    "InParallel",  #474 (line in Coconut source)
    "NonParallel",  #475 (line in Coconut source)
    "ExecutionMode",  #476 (line in Coconut source)
    "Dependent",  #477 (line in Coconut source)
    "Independent",  #478 (line in Coconut source)
    "TestTree",  #479 (line in Coconut source)
    "SingleTest",  #480 (line in Coconut source)
    "TestGroup",  #481 (line in Coconut source)
    "PlusTestOptions",  #482 (line in Coconut source)
    "WithResource",  #483 (line in Coconut source)
    "AskOptions",  #484 (line in Coconut source)
    "After",  #485 (line in Coconut source)
    "TestName",  #486 (line in Coconut source)
    "Time",  #487 (line in Coconut source)
    "testGroup",  #488 (line in Coconut source)
    "dependentTestGroup",  #489 (line in Coconut source)
    "sequentialTestGroup",  #490 (line in Coconut source)
    "inOrderTestGroup",  #491 (line in Coconut source)
    "after_",  #492 (line in Coconut source)
    "after",  #493 (line in Coconut source)
    "TreeFold",  #494 (line in Coconut source)
    "trivialFold",  #495 (line in Coconut source)
    "foldTestTree",  #496 (line in Coconut source)
    "foldTestTree0",  #497 (line in Coconut source)
    "treeOptions"]  #498 (line in Coconut source)
