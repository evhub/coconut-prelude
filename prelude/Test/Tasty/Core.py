#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xe2cde333

# Compiled with Coconut version 3.4.0-post_dev37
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
    _coconut_header_info = ('3.4.0-post_dev37', '39', True)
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
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #5 (line in Coconut source)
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
from prelude.Test.Tasty.Patterns import Expr  #18 (line in Coconut source)
from prelude.Test.Tasty.Patterns import Path  #18 (line in Coconut source)
from prelude.Test.Tasty.Patterns import TestPattern  #18 (line in Coconut source)
from prelude.Test.Tasty.Patterns import parseExpr  #18 (line in Coconut source)
from prelude.Test.Tasty.Patterns import testPatternMatches  #18 (line in Coconut source)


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



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #167 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #167 (line in Coconut source)

class UnexpectedState(ResourceError):  #170 (line in Coconut source)
    def __init__(self, where_: str, what: str) -> None:  #171 (line in Coconut source)
        super().__init__(f"Unexpected state of the resource ({what}) in {where_}.")  #172 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #172 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #172 (line in Coconut source)

class UseOutsideOfTest(ResourceError):  #175 (line in Coconut source)
    def __init__(self) -> None:  #176 (line in Coconut source)
        super().__init__(  #177 (line in Coconut source)
            "It looks like you're attempting to use a resource outside of its test. Don't do that!")  #178 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #177 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #177 (line in Coconut source)

@deriving(Read)  #182 (line in Coconut source)
@_coconut.class_named(_coconut_py_str('DependencyType'))  #183 (line in Coconut source)
class _coconut_union_DependencyType(_coconut.union_base):  #183 (line in Coconut source)
    """
    data DependencyType = AllSucceed | AllFinish
    -- whether a test that depends on others is skipped if one of them fails
    """  #187 (line in Coconut source)
    __slots__ = ()  #183 (line in Coconut source)
    if TYPE_CHECKING:  #183 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[AllSucceed], _coconut.typing.Type[AllFinish]], ...]]'  #183 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_DependencyType]]'  #183 (line in Coconut source)
    else:  #183 (line in Coconut source)
        _coconut_union_variants = ('AllSucceed', 'AllFinish')  #183 (line in Coconut source)
class AllSucceed(_coconut_union_DependencyType, _coconut.collections.namedtuple("AllSucceed", ()), _coconut.union_variant):  #188 (line in Coconut source)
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

class AllFinish(_coconut_union_DependencyType, _coconut.collections.namedtuple("AllFinish", ()), _coconut.union_variant):  #189 (line in Coconut source)
    __slots__ = ()  #189 (line in Coconut source)
    _coconut_is_data = True  #189 (line in Coconut source)
    __match_args__ = ()  #189 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #189 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #189 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #189 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #189 (line in Coconut source)
    def __eq__(self, other):  #189 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #189 (line in Coconut source)
    def __hash__(self):  #189 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #189 (line in Coconut source)
    if not TYPE_CHECKING:  #189 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #189 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #189 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #189 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #189 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #189 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #189 (line in Coconut source)



if TYPE_CHECKING:  #183 (line in Coconut source)
    DependencyType = AllSucceed | AllFinish  #183 (line in Coconut source)
else:  #183 (line in Coconut source)
    _coconut_union_DependencyType.__union_variants__ = (AllSucceed, AllFinish)  #183 (line in Coconut source)
    _coconut_union_DependencyType.__union__ = _coconut_union_DependencyType  #183 (line in Coconut source)
    DependencyType = _coconut_union_DependencyType  #183 (line in Coconut source)

@deriving(Read)  #192 (line in Coconut source)
@_coconut.class_named(_coconut_py_str('Parallel'))  #193 (line in Coconut source)
class _coconut_union_Parallel(_coconut.union_base):  #193 (line in Coconut source)
    """
    data Parallel = Parallel | NonParallel
    -- the first constructor is InParallel here, since a union can't have a
    --  variant with its own name
    """  #198 (line in Coconut source)
    __slots__ = ()  #193 (line in Coconut source)
    if TYPE_CHECKING:  #193 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[InParallel], _coconut.typing.Type[NonParallel]], ...]]'  #193 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Parallel]]'  #193 (line in Coconut source)
    else:  #193 (line in Coconut source)
        _coconut_union_variants = ('InParallel', 'NonParallel')  #193 (line in Coconut source)
class InParallel(_coconut_union_Parallel, _coconut.collections.namedtuple("InParallel", ()), _coconut.union_variant):  #199 (line in Coconut source)
    __slots__ = ()  #199 (line in Coconut source)
    _coconut_is_data = True  #199 (line in Coconut source)
    __match_args__ = ()  #199 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #199 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #199 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #199 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #199 (line in Coconut source)
    def __eq__(self, other):  #199 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #199 (line in Coconut source)
    def __hash__(self):  #199 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #199 (line in Coconut source)
    if not TYPE_CHECKING:  #199 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #199 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #199 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #199 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #199 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #199 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #199 (line in Coconut source)

class NonParallel(_coconut_union_Parallel, _coconut.collections.namedtuple("NonParallel", ()), _coconut.union_variant):  #200 (line in Coconut source)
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



if TYPE_CHECKING:  #193 (line in Coconut source)
    Parallel = InParallel | NonParallel  #193 (line in Coconut source)
else:  #193 (line in Coconut source)
    _coconut_union_Parallel.__union_variants__ = (InParallel, NonParallel)  #193 (line in Coconut source)
    _coconut_union_Parallel.__union__ = _coconut_union_Parallel  #193 (line in Coconut source)
    Parallel = _coconut_union_Parallel  #193 (line in Coconut source)

@deriving(Read)  #203 (line in Coconut source)
@_coconut.class_named(_coconut_py_str('ExecutionMode'))  #204 (line in Coconut source)
class _coconut_union_ExecutionMode(_coconut.union_base, IsOption):  #204 (line in Coconut source)
    """
    data ExecutionMode = Dependent DependencyType | Independent Parallel
    -- how the tests in a group depend on each other
    """  #208 (line in Coconut source)
    __slots__ = ()  #204 (line in Coconut source)
    if TYPE_CHECKING:  #204 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[Dependent], _coconut.typing.Type[Independent]], ...]]'  #204 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_ExecutionMode]]'  #204 (line in Coconut source)
    else:  #204 (line in Coconut source)
        _coconut_union_variants = ('Dependent', 'Independent')  #204 (line in Coconut source)
    __optionName__ = "execution-mode"  #212 (line in Coconut source)
    __optionHelp__ = "Whether tests have dependencies or not"  #213 (line in Coconut source)

    @staticmethod  #215 (line in Coconut source)
    def __defaultValue__() -> ExecutionMode:  #216 (line in Coconut source)
        return Independent(InParallel())  #216 (line in Coconut source)


    @staticmethod  #218 (line in Coconut source)
    @_coconut_tco  #219 (line in Coconut source)
    def __parseValue__(text: str) -> Maybe[ExecutionMode]:  #219 (line in Coconut source)
        return _coconut_tail_call_of(readMaybe)(text, ExecutionMode)  #219 (line in Coconut source)


    @classmethod  #221 (line in Coconut source)
    @_coconut_tco  #222 (line in Coconut source)
    def __optionCLParser__(cls) -> Parser:  #222 (line in Coconut source)
        return _coconut_tail_call_of(mkOptionCLParser)(ExecutionMode, internal)  #222 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #204 (line in Coconut source)
class Dependent(_coconut_union_ExecutionMode, _coconut.typing.NamedTuple("Dependent", [("dependency", 'DependencyType')]), _coconut.union_variant, IsOption):  #209 (line in Coconut source)
    __slots__ = ()  #209 (line in Coconut source)
    _coconut_is_data = True  #209 (line in Coconut source)
    __match_args__ = ('dependency',)  #209 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #209 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #209 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #209 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #209 (line in Coconut source)
    def __eq__(self, other):  #209 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #209 (line in Coconut source)
    def __hash__(self):  #209 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #209 (line in Coconut source)
    if not TYPE_CHECKING:  #209 (line in Coconut source)
        dependency: DependencyType  #209 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #209 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #209 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #209 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #209 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #209 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (dependency,) = _coconut.data_field_getters(1)  #209 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #209 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('dependency',))  #209 (line in Coconut source)
class Independent(_coconut_union_ExecutionMode, _coconut.typing.NamedTuple("Independent", [("parallel", 'Parallel')]), _coconut.union_variant, IsOption):  #210 (line in Coconut source)
    __slots__ = ()  #210 (line in Coconut source)
    _coconut_is_data = True  #210 (line in Coconut source)
    __match_args__ = ('parallel',)  #210 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #210 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #210 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #210 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #210 (line in Coconut source)
    def __eq__(self, other):  #210 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #210 (line in Coconut source)
    def __hash__(self):  #210 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #210 (line in Coconut source)
    if not TYPE_CHECKING:  #210 (line in Coconut source)
        parallel: Parallel  #210 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #210 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #210 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #210 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #210 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #210 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (parallel,) = _coconut.data_field_getters(1)  #210 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #210 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('parallel',))  #210 (line in Coconut source)
if TYPE_CHECKING:  #204 (line in Coconut source)
    ExecutionMode = Dependent | Independent  #204 (line in Coconut source)
else:  #204 (line in Coconut source)
    _coconut_union_ExecutionMode.__union_variants__ = (Dependent, Independent)  #204 (line in Coconut source)
    _coconut_union_ExecutionMode.__union__ = _coconut_union_ExecutionMode  #204 (line in Coconut source)
    ExecutionMode = _coconut_union_ExecutionMode  #204 (line in Coconut source)

class _coconut_union_TestTree(_coconut.union_base):  #225 (line in Coconut source)
    """
    data TestTree
      = forall t. IsTest t => SingleTest TestName t
      | TestGroup TestName [TestTree]
      | PlusTestOptions (OptionSet -> OptionSet) TestTree
      | forall a. WithResource (ResourceSpec a) (IO a -> TestTree)
      | AskOptions (OptionSet -> TestTree)
      | After DependencyType Expr TestTree
    """  #234 (line in Coconut source)
    __slots__ = ()  #225 (line in Coconut source)
    if TYPE_CHECKING:  #225 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[SingleTest], _coconut.typing.Type[TestGroup], _coconut.typing.Type[PlusTestOptions], _coconut.typing.Type[WithResource], _coconut.typing.Type[AskOptions], _coconut.typing.Type[After]], ...]]'  #225 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_TestTree]]'  #225 (line in Coconut source)
    else:  #225 (line in Coconut source)
        _coconut_union_variants = ('SingleTest', 'TestGroup', 'PlusTestOptions', 'WithResource', 'AskOptions', 'After')  #225 (line in Coconut source)
_coconut.class_named(_coconut_py_str('TestTree'))(_coconut_union_TestTree)  #225 (line in Coconut source)
class SingleTest(_coconut_union_TestTree, _coconut.typing.NamedTuple("SingleTest", [("name", 'TestName'), ("test", 'IsTest')]), _coconut.union_variant):  #235 (line in Coconut source)
    __slots__ = ()  #235 (line in Coconut source)
    _coconut_is_data = True  #235 (line in Coconut source)
    __match_args__ = ('name', 'test')  #235 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #235 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #235 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #235 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #235 (line in Coconut source)
    def __eq__(self, other):  #235 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #235 (line in Coconut source)
    def __hash__(self):  #235 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #235 (line in Coconut source)
    if not TYPE_CHECKING:  #235 (line in Coconut source)
        name: TestName  #235 (line in Coconut source)
        test: IsTest  #235 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #235 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #235 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #235 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #235 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #235 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (name, test,) = _coconut.data_field_getters(2)  #235 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #235 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('name', 'test'))  #235 (line in Coconut source)
class TestGroup(_coconut_union_TestTree, _coconut.typing.NamedTuple("TestGroup", [("name", 'TestName'), ("trees", '_coconut.typing.Sequence[TestTree]')]), _coconut.union_variant):  #236 (line in Coconut source)
    __slots__ = ()  #236 (line in Coconut source)
    _coconut_is_data = True  #236 (line in Coconut source)
    __match_args__ = ('name', 'trees')  #236 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #236 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #236 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #236 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #236 (line in Coconut source)
    def __eq__(self, other):  #236 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #236 (line in Coconut source)
    def __hash__(self):  #236 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #236 (line in Coconut source)
    if not TYPE_CHECKING:  #236 (line in Coconut source)
        name: TestName  #236 (line in Coconut source)
        trees: _coconut.typing.Sequence[TestTree]  #236 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #236 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #236 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #236 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #236 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #236 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (name, trees,) = _coconut.data_field_getters(2)  #236 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #236 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('name', 'trees'))  #236 (line in Coconut source)
class PlusTestOptions(_coconut_union_TestTree, _coconut.typing.NamedTuple("PlusTestOptions", [("change", '_coconut.typing.Callable[[OptionSet], OptionSet]'), ("tree", 'TestTree')]), _coconut.union_variant):  #237 (line in Coconut source)
    __slots__ = ()  #237 (line in Coconut source)
    _coconut_is_data = True  #237 (line in Coconut source)
    __match_args__ = ('change', 'tree')  #237 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #237 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #237 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #237 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #237 (line in Coconut source)
    def __eq__(self, other):  #237 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #237 (line in Coconut source)
    def __hash__(self):  #237 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #237 (line in Coconut source)
    if not TYPE_CHECKING:  #237 (line in Coconut source)
        change: _coconut.typing.Callable[[OptionSet], OptionSet]  #237 (line in Coconut source)
        tree: TestTree  #237 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #237 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #237 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #237 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #237 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #237 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (change, tree,) = _coconut.data_field_getters(2)  #237 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #237 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('change', 'tree'))  #237 (line in Coconut source)
class WithResource(_coconut_union_TestTree, _coconut.typing.NamedTuple("WithResource", [("resource", 'ResourceSpec'), ("tree", '_coconut.typing.Callable[[IO[T.Any]], TestTree]')]), _coconut.union_variant):  #238 (line in Coconut source)
    __slots__ = ()  #238 (line in Coconut source)
    _coconut_is_data = True  #238 (line in Coconut source)
    __match_args__ = ('resource', 'tree')  #238 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #238 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #238 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #238 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #238 (line in Coconut source)
    def __eq__(self, other):  #238 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #238 (line in Coconut source)
    def __hash__(self):  #238 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #238 (line in Coconut source)
    if not TYPE_CHECKING:  #238 (line in Coconut source)
        resource: ResourceSpec  #238 (line in Coconut source)
        tree: _coconut.typing.Callable[[IO[T.Any]], TestTree]  #238 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #238 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #238 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #238 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #238 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #238 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (resource, tree,) = _coconut.data_field_getters(2)  #238 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #238 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('resource', 'tree'))  #238 (line in Coconut source)
class AskOptions(_coconut_union_TestTree, _coconut.typing.NamedTuple("AskOptions", [("tree", '_coconut.typing.Callable[[OptionSet], TestTree]')]), _coconut.union_variant):  #239 (line in Coconut source)
    __slots__ = ()  #239 (line in Coconut source)
    _coconut_is_data = True  #239 (line in Coconut source)
    __match_args__ = ('tree',)  #239 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #239 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #239 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #239 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #239 (line in Coconut source)
    def __eq__(self, other):  #239 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #239 (line in Coconut source)
    def __hash__(self):  #239 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #239 (line in Coconut source)
    if not TYPE_CHECKING:  #239 (line in Coconut source)
        tree: _coconut.typing.Callable[[OptionSet], TestTree]  #239 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #239 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #239 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #239 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #239 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #239 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (tree,) = _coconut.data_field_getters(1)  #239 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #239 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('tree',))  #239 (line in Coconut source)
class After(_coconut_union_TestTree, _coconut.typing.NamedTuple("After", [("dependency", 'DependencyType'), ("pattern", 'Expr'), ("tree", 'TestTree')]), _coconut.union_variant):  #240 (line in Coconut source)
    __slots__ = ()  #240 (line in Coconut source)
    _coconut_is_data = True  #240 (line in Coconut source)
    __match_args__ = ('dependency', 'pattern', 'tree')  #240 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #240 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #240 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #240 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #240 (line in Coconut source)
    def __eq__(self, other):  #240 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #240 (line in Coconut source)
    def __hash__(self):  #240 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #240 (line in Coconut source)
    if not TYPE_CHECKING:  #240 (line in Coconut source)
        dependency: DependencyType  #240 (line in Coconut source)
        pattern: Expr  #240 (line in Coconut source)
        tree: TestTree  #240 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #240 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #240 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #240 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #240 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #240 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (dependency, pattern, tree,) = _coconut.data_field_getters(3)  #240 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #240 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('dependency', 'pattern', 'tree'))  #240 (line in Coconut source)


if TYPE_CHECKING:  #225 (line in Coconut source)
    TestTree = SingleTest | TestGroup | PlusTestOptions | WithResource | AskOptions | After  #225 (line in Coconut source)
else:  #225 (line in Coconut source)
    _coconut_union_TestTree.__union_variants__ = (SingleTest, TestGroup, PlusTestOptions, WithResource, AskOptions, After)  #225 (line in Coconut source)
    _coconut_union_TestTree.__union__ = _coconut_union_TestTree  #225 (line in Coconut source)
    TestTree = _coconut_union_TestTree  #225 (line in Coconut source)

def testGroup(name: TestName, trees: _coconut.typing.Iterable[TestTree]) -> TestTree:  #243 (line in Coconut source)
    """
    testGroup :: TestName -> [TestTree] -> TestTree
    """  #246 (line in Coconut source)
    return TestGroup(name, tuple(trees))  #247 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(testGroup)  #243 (line in Coconut source)


@_coconut_tco  #250 (line in Coconut source)
def _with_mode(outer: ExecutionMode, name: TestName, trees: _coconut.typing.Iterable[TestTree]) -> TestTree:  #250 (line in Coconut source)
    """A group with an execution mode, which the groups inside it don't have."""  #251 (line in Coconut source)
    def _coconut_where_in_mode_0(mode, tree):  #252 (line in Coconut source)
        return PlusTestOptions(_coconut_partial(setOption, mode), tree)  #253 (line in Coconut source)



    return _coconut_tail_call_of(_coconut_where_in_mode_0)(outer, testGroup(name, map(_coconut_partial(_coconut_where_in_mode_0, Independent(InParallel())), trees)))  #252 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_with_mode)  #250 (line in Coconut source)


@_coconut_tco  #256 (line in Coconut source)
def dependentTestGroup(name: TestName, dependency: DependencyType, trees: _coconut.typing.Iterable[TestTree]) -> TestTree:  #256 (line in Coconut source)
    """
    dependentTestGroup :: TestName -> DependencyType -> [TestTree] -> TestTree
    -- a group whose tests run in order, each depending on the one before it
    """  #260 (line in Coconut source)
    return _coconut_tail_call_of(_with_mode)(Dependent(dependency), name, trees)  #261 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(dependentTestGroup)  #256 (line in Coconut source)


@_coconut_tco  #264 (line in Coconut source)
def sequentialTestGroup(name: TestName, dependency: DependencyType, trees: _coconut.typing.Iterable[TestTree]) -> TestTree:  #264 (line in Coconut source)
    """
    sequentialTestGroup :: TestName -> DependencyType -> [TestTree] -> TestTree
    -- an older name of dependentTestGroup
    """  #268 (line in Coconut source)
    return _coconut_tail_call_of(dependentTestGroup)(name, dependency, trees)  #269 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sequentialTestGroup)  #264 (line in Coconut source)


@_coconut_tco  #272 (line in Coconut source)
def inOrderTestGroup(name: TestName, trees: _coconut.typing.Iterable[TestTree]) -> TestTree:  #272 (line in Coconut source)
    """
    inOrderTestGroup :: TestName -> [TestTree] -> TestTree
    -- a group whose tests run in order, without depending on each other: a
    --  pattern can select some of them
    """  #277 (line in Coconut source)
    return _coconut_tail_call_of(_with_mode)(Independent(NonParallel()), name, trees)  #278 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(inOrderTestGroup)  #272 (line in Coconut source)


def after_(dependency: DependencyType, pattern: Expr, tree: TestTree) -> TestTree:  #281 (line in Coconut source)
    """
    after_ :: DependencyType -> Expr -> TestTree -> TestTree
    """  #284 (line in Coconut source)
    return After(dependency, pattern, tree)  #285 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(after_)  #281 (line in Coconut source)


@_coconut_tco  #288 (line in Coconut source)
def after(dependency: DependencyType, pattern: str, tree: TestTree) -> TestTree:  #288 (line in Coconut source)
    """
    after :: DependencyType -> String -> TestTree -> TestTree
    -- runs tree after the tests that match a pattern
    """  #292 (line in Coconut source)
    _coconut_case_match_to_0 = parseExpr(pattern)  #293 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #294 (line in Coconut source)
    if TYPE_CHECKING:  #294 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #294 (line in Coconut source)
        _coconut_match_set_name_e = _coconut_sentinel  #294 (line in Coconut source)
        e = _coconut_sentinel  #294 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, Just):  #294 (line in Coconut source)
        _coconut_match_temp_0 = _coconut_match_fields(_coconut_case_match_to_0, Just, 'Just', 1)  # type: _coconut_matched_fields  #294 (line in Coconut source)
        if _coconut_match_temp_0 is not None:  #294 (line in Coconut source)
            _coconut_match_set_name_e = _coconut_match_temp_0[0]  #294 (line in Coconut source)
            _coconut_case_match_check_0 = True  #294 (line in Coconut source)
    if _coconut_case_match_check_0:  #294 (line in Coconut source)
        e = _coconut_match_set_name_e  #294 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #294 (line in Coconut source)
        return After(dependency, e, tree)  #294 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #295 (line in Coconut source)
        if TYPE_CHECKING:  #295 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #295 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Nothing):  #295 (line in Coconut source)
            _coconut_match_temp_1 = _coconut_match_fields(_coconut_case_match_to_0, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #295 (line in Coconut source)
            if _coconut_match_temp_1 is not None:  #295 (line in Coconut source)
                _coconut_case_match_check_0 = True  #295 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #295 (line in Coconut source)
            return _coconut_tail_call_of(error)(f"Could not parse pattern {pattern!r}")  #295 (line in Coconut source)


# Folding trees:


    if _coconut_case_match_check_0 is False:  #293 (line in Coconut source)
        if TYPE_CHECKING:  #293 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #293 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Just, 1)[0] or Just) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #293 (line in Coconut source)
                _coconut.match_already_handled()  #293 (line in Coconut source)
            else:  #293 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_0)  #293 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_0)  #293 (line in Coconut source)

    raise _coconut_MatchError('match parseExpr(pattern):', _coconut_case_match_to_0)  #293 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(after)  #288 (line in Coconut source)


class TreeFold(_coconut.typing.NamedTuple("TreeFold", [("foldSingle", '_coconut.typing.Callable[[OptionSet, TestName, T.Any], T.Any]'), ("foldGroup", '_coconut.typing.Callable[[OptionSet, TestName, T.List[T.Any]], T.Any]'), ("foldResource", '_coconut.typing.Callable[[OptionSet, ResourceSpec, _coconut.typing.Callable[[IO[T.Any]], T.Any]], T.Any]'), ("foldAfter", '_coconut.typing.Callable[[OptionSet, DependencyType, Expr, T.Any], T.Any]')])):  #301 (line in Coconut source)
    """
    data TreeFold b = TreeFold
      { foldSingle :: forall t. IsTest t => OptionSet -> TestName -> t -> b
      , foldGroup :: OptionSet -> TestName -> [b] -> b
      , foldResource :: forall a. OptionSet -> ResourceSpec a -> (IO a -> b) -> b
      , foldAfter :: OptionSet -> DependencyType -> Expr -> b -> b }
    -- an algebra for foldTestTree. Change trivialFold with _replace
    """  #314 (line in Coconut source)


#: what a tree uses for its resources when it's not being run
    __slots__ = ()  #301 (line in Coconut source)
    _coconut_is_data = True  #301 (line in Coconut source)
    __match_args__ = ('foldSingle', 'foldGroup', 'foldResource', 'foldAfter')  #301 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #301 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #301 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #301 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #301 (line in Coconut source)
    def __eq__(self, other):  #301 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #301 (line in Coconut source)
    def __hash__(self):  #301 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #301 (line in Coconut source)
    if not TYPE_CHECKING:  #301 (line in Coconut source)
        foldSingle: _coconut.typing.Callable[[OptionSet, TestName, T.Any], T.Any]  #301 (line in Coconut source)
        foldGroup: _coconut.typing.Callable[[OptionSet, TestName, T.List[T.Any]], T.Any]  #301 (line in Coconut source)
        foldResource: _coconut.typing.Callable[[OptionSet, ResourceSpec, _coconut.typing.Callable[[IO[T.Any]], T.Any]], T.Any]  #301 (line in Coconut source)
        foldAfter: _coconut.typing.Callable[[OptionSet, DependencyType, Expr, T.Any], T.Any]  #301 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #301 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #301 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #301 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #301 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #301 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (foldSingle, foldGroup, foldResource, foldAfter,) = _coconut.data_field_getters(4)  #301 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #301 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('foldSingle', 'foldGroup', 'foldResource', 'foldAfter'))  #301 (line in Coconut source)

_not_running: IO[T.Any] = throwIO(NotRunningTests())  #318 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #318 (line in Coconut source)

#: trivialFold :: Monoid b => TreeFold b
trivialFold = TreeFold(  #321 (line in Coconut source)
    lambda *_: mempty,  #322 (line in Coconut source)
    lambda _options, _name, xs: mconcat(xs),  #323 (line in Coconut source)
    lambda _options, _resource, func: func(_not_running),  #324 (line in Coconut source)
    lambda _options, _dependency, _pattern, x: x)  #325 (line in Coconut source)


@_coconut_tco  #329 (line in Coconut source)
def foldTestTree(fold: TreeFold, options: OptionSet, tree: TestTree) -> T.Any:  #329 (line in Coconut source)
    """
    foldTestTree :: Monoid b => TreeFold b -> OptionSet -> TestTree -> b
    -- folds the tests that the options' pattern selects
    """  #333 (line in Coconut source)
    return _coconut_tail_call_of(foldTestTree0)(mempty, fold, options, tree)  #334 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(foldTestTree)  #329 (line in Coconut source)


@_coconut_tco  #337 (line in Coconut source)
def foldTestTree0(empty: T.Any, fold: TreeFold, options: OptionSet, tree: TestTree) -> T.Any:  #337 (line in Coconut source)
    """
    foldTestTree0 :: b -> TreeFold b -> OptionSet -> TestTree -> b
    -- foldTestTree, with the result for a tree without any tests
    """  #341 (line in Coconut source)
    return _coconut_tail_call_of(maybe)(empty, _coconut_partial(_fold_selected, fold), _select(False, _located(options, (), tree))[1])  #342 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(foldTestTree0)  #337 (line in Coconut source)


class _coconut_union__Located(_coconut.union_base):  #345 (line in Coconut source)
    """A tree in which each node has its options and path, and options aren't changed or asked for any more."""  #346 (line in Coconut source)
    __slots__ = ()  #345 (line in Coconut source)
    if TYPE_CHECKING:  #345 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[_Test], _coconut.typing.Type[_Group], _coconut.typing.Type[_Resource], _coconut.typing.Type[_After]], ...]]'  #345 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union__Located]]'  #345 (line in Coconut source)
    else:  #345 (line in Coconut source)
        _coconut_union_variants = ('_Test', '_Group', '_Resource', '_After')  #345 (line in Coconut source)
_coconut.class_named(_coconut_py_str('_Located'))(_coconut_union__Located)  #345 (line in Coconut source)
class _Test(_coconut_union__Located, _coconut.typing.NamedTuple("_Test", [("options", 'OptionSet'), ("path", 'Path'), ("test", 'T.Any')]), _coconut.union_variant):  #347 (line in Coconut source)
    __slots__ = ()  #347 (line in Coconut source)
    _coconut_is_data = True  #347 (line in Coconut source)
    __match_args__ = ('options', 'path', 'test')  #347 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #347 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #347 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #347 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #347 (line in Coconut source)
    def __eq__(self, other):  #347 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #347 (line in Coconut source)
    def __hash__(self):  #347 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #347 (line in Coconut source)
    if not TYPE_CHECKING:  #347 (line in Coconut source)
        options: OptionSet  #347 (line in Coconut source)
        path: Path  #347 (line in Coconut source)
        test: T.Any  #347 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #347 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #347 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #347 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #347 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #347 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (options, path, test,) = _coconut.data_field_getters(3)  #347 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #347 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('options', 'path', 'test'))  #347 (line in Coconut source)
class _Group(_coconut_union__Located, _coconut.typing.NamedTuple("_Group", [("options", 'OptionSet'), ("path", 'Path'), ("name", 'str'), ("trees", '_coconut.typing.Sequence[_Located]')]), _coconut.union_variant):  #348 (line in Coconut source)
    __slots__ = ()  #348 (line in Coconut source)
    _coconut_is_data = True  #348 (line in Coconut source)
    __match_args__ = ('options', 'path', 'name', 'trees')  #348 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #348 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #348 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #348 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #348 (line in Coconut source)
    def __eq__(self, other):  #348 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #348 (line in Coconut source)
    def __hash__(self):  #348 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #348 (line in Coconut source)
    if not TYPE_CHECKING:  #348 (line in Coconut source)
        options: OptionSet  #348 (line in Coconut source)
        path: Path  #348 (line in Coconut source)
        name: str  #348 (line in Coconut source)
        trees: _coconut.typing.Sequence[_Located]  #348 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #348 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #348 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #348 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #348 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #348 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (options, path, name, trees,) = _coconut.data_field_getters(4)  #348 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #348 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('options', 'path', 'name', 'trees'))  #348 (line in Coconut source)
class _Resource(_coconut_union__Located, _coconut.typing.NamedTuple("_Resource", [("options", 'OptionSet'), ("resource", 'ResourceSpec'), ("tree", '_coconut.typing.Callable[[IO[T.Any]], _Located]')]), _coconut.union_variant):  #349 (line in Coconut source)
    __slots__ = ()  #349 (line in Coconut source)
    _coconut_is_data = True  #349 (line in Coconut source)
    __match_args__ = ('options', 'resource', 'tree')  #349 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #349 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #349 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #349 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #349 (line in Coconut source)
    def __eq__(self, other):  #349 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #349 (line in Coconut source)
    def __hash__(self):  #349 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #349 (line in Coconut source)
    if not TYPE_CHECKING:  #349 (line in Coconut source)
        options: OptionSet  #349 (line in Coconut source)
        resource: ResourceSpec  #349 (line in Coconut source)
        tree: _coconut.typing.Callable[[IO[T.Any]], _Located]  #349 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #349 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #349 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #349 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #349 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #349 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (options, resource, tree,) = _coconut.data_field_getters(3)  #349 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #349 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('options', 'resource', 'tree'))  #349 (line in Coconut source)
class _After(_coconut_union__Located, _coconut.typing.NamedTuple("_After", [("options", 'OptionSet'), ("dependency", 'DependencyType'), ("pattern", 'Expr'), ("tree", '_Located')]), _coconut.union_variant):  #350 (line in Coconut source)
    __slots__ = ()  #350 (line in Coconut source)
    _coconut_is_data = True  #350 (line in Coconut source)
    __match_args__ = ('options', 'dependency', 'pattern', 'tree')  #350 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #350 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #350 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #350 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #350 (line in Coconut source)
    def __eq__(self, other):  #350 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #350 (line in Coconut source)
    def __hash__(self):  #350 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #350 (line in Coconut source)
    if not TYPE_CHECKING:  #350 (line in Coconut source)
        options: OptionSet  #350 (line in Coconut source)
        dependency: DependencyType  #350 (line in Coconut source)
        pattern: Expr  #350 (line in Coconut source)
        tree: _Located  #350 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #350 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #350 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #350 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #350 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #350 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (options, dependency, pattern, tree,) = _coconut.data_field_getters(4)  #350 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #350 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('options', 'dependency', 'pattern', 'tree'))  #350 (line in Coconut source)


if TYPE_CHECKING:  #345 (line in Coconut source)
    _Located = _Test | _Group | _Resource | _After  #345 (line in Coconut source)
else:  #345 (line in Coconut source)
    _coconut_union__Located.__union_variants__ = (_Test, _Group, _Resource, _After)  #345 (line in Coconut source)
    _coconut_union__Located.__union__ = _coconut_union__Located  #345 (line in Coconut source)
    _Located = _coconut_union__Located  #345 (line in Coconut source)

if TYPE_CHECKING:  #353 (line in Coconut source)
    @_coconut_tco  #353 (line in Coconut source)
    def _located(options: OptionSet, path: Path, tree: TestTree) -> _Located:  #353 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #353 (line in Coconut source)
            if _coconut.isinstance(tree, SingleTest) or _coconut.isinstance(tree, TestGroup) or _coconut.isinstance(tree, PlusTestOptions) or _coconut.isinstance(tree, WithResource) or _coconut.isinstance(tree, AskOptions) or _coconut.isinstance(tree, After):  #353 (line in Coconut source)
                pass  #353 (line in Coconut source)
            else:  #353 (line in Coconut source)
                _coconut.match_must_be_total(tree)  #353 (line in Coconut source)
        if _coconut.isinstance(tree, SingleTest):  #355 (line in Coconut source)
            _coconut_case_name_0 = tree.name  #355 (line in Coconut source)
            test = tree.test  #355 (line in Coconut source)
            return _Test(options, (*path, _coconut_case_name_0), test)  #355 (line in Coconut source)
        if _coconut.isinstance(tree, TestGroup):  #356 (line in Coconut source)
            _coconut_case_name_1 = tree.name  #356 (line in Coconut source)
            trees = tree.trees  #356 (line in Coconut source)
            inside = (*path, _coconut_case_name_1)  #357 (line in Coconut source)
            return _Group(options, inside, _coconut_case_name_1, [_located(options, inside, t) for t in trees])  #358 (line in Coconut source)
        if _coconut.isinstance(tree, PlusTestOptions):  #359 (line in Coconut source)
            change = tree.change  #359 (line in Coconut source)
            _coconut_case_tree_0 = tree.tree  #359 (line in Coconut source)
            return _located(change(options), path, _coconut_case_tree_0)  #359 (line in Coconut source)
        if _coconut.isinstance(tree, WithResource):  #360 (line in Coconut source)
            resource = tree.resource  #360 (line in Coconut source)
            _coconut_case_tree_1 = tree.tree  #360 (line in Coconut source)
            return _Resource(options, resource, lambda get: _located(options, path, _coconut_case_tree_1(get)))  #361 (line in Coconut source)
        if _coconut.isinstance(tree, AskOptions):  #362 (line in Coconut source)
            _coconut_case_tree_2 = tree.tree  #362 (line in Coconut source)
            return _located(options, path, _coconut_case_tree_2(options))  #362 (line in Coconut source)
        if _coconut.isinstance(tree, After):  #363 (line in Coconut source)
            dependency = tree.dependency  #363 (line in Coconut source)
            pattern = tree.pattern  #363 (line in Coconut source)
            _coconut_case_tree_3 = tree.tree  #363 (line in Coconut source)
            return _After(options, dependency, pattern, _located(options, path, _coconut_case_tree_3))  #364 (line in Coconut source)


        raise _coconut.NotImplementedError  #353 (line in Coconut source)
else:  #353 (line in Coconut source)
    @_coconut_tco  #353 (line in Coconut source)
    @_coconut_match_params('3 options, path, tree', {"options": 'OptionSet', "path": 'Path', "tree": 'TestTree', "return": '_Located'})  #354 (line in Coconut source)
    def _located(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #353 (line in Coconut source)

        def _coconut_mock_0(*_coconut_match_args, **_coconut_match_kwargs):  # type: (...) -> _coconut.typing.Any  #353 (line in Coconut source)
            return (_coconut_match_args, _coconut_match_kwargs,)  #353 (line in Coconut source)
        while True:  #353 (line in Coconut source)
            _coconut_match_check_0 = False  # type: _coconut.bool  #353 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #353 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #353 (line in Coconut source)
            if not _coconut_match_check_0:  #355 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("options" not in _coconut_match_kwargs) and ("path" not in _coconut_match_kwargs):  #355 (line in Coconut source)
                    _coconut_match_set_name_options = _coconut_match_args[0]  #355 (line in Coconut source)
                    _coconut_match_set_name_path = _coconut_match_args[1]  #355 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_args[2]  #355 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_2, SingleTest):  #355 (line in Coconut source)
                        _coconut_match_temp_3 = _coconut_match_temp_2 if _coconut_type(_coconut_match_temp_2) is SingleTest and _coconut.len(_coconut_match_temp_2) == 2 else _coconut_match_data_fields(_coconut_match_temp_2, SingleTest, 'SingleTest', 2)  #355 (line in Coconut source)
                        if _coconut_match_temp_3 is not None:  #355 (line in Coconut source)
                            _coconut_match_set_name_name = _coconut_match_temp_3[0]  #355 (line in Coconut source)
                            _coconut_match_set_name_test = _coconut_match_temp_3[1]  #355 (line in Coconut source)
                            if not _coconut_match_kwargs:  #355 (line in Coconut source)
                                _coconut_match_check_0 = True  #355 (line in Coconut source)
                if _coconut_match_check_0:  #355 (line in Coconut source)
                    options = _coconut_match_set_name_options  #355 (line in Coconut source)
                    path = _coconut_match_set_name_path  #355 (line in Coconut source)
                    name = _coconut_match_set_name_name  #355 (line in Coconut source)
                    test = _coconut_match_set_name_test  #355 (line in Coconut source)

                    return _Test(options, (*path, name), test)  #355 (line in Coconut source)

            if not _coconut_match_check_0:  #356 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("options" not in _coconut_match_kwargs) and ("path" not in _coconut_match_kwargs):  #356 (line in Coconut source)
                    _coconut_match_set_name_options = _coconut_match_args[0]  #356 (line in Coconut source)
                    _coconut_match_set_name_path = _coconut_match_args[1]  #356 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_args[2]  #356 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_4, TestGroup):  #356 (line in Coconut source)
                        _coconut_match_temp_5 = _coconut_match_temp_4 if _coconut_type(_coconut_match_temp_4) is TestGroup and _coconut.len(_coconut_match_temp_4) == 2 else _coconut_match_data_fields(_coconut_match_temp_4, TestGroup, 'TestGroup', 2)  #356 (line in Coconut source)
                        if _coconut_match_temp_5 is not None:  #356 (line in Coconut source)
                            _coconut_match_set_name_name = _coconut_match_temp_5[0]  #356 (line in Coconut source)
                            _coconut_match_set_name_trees = _coconut_match_temp_5[1]  #356 (line in Coconut source)
                            if not _coconut_match_kwargs:  #356 (line in Coconut source)
                                _coconut_match_check_0 = True  #356 (line in Coconut source)
                if _coconut_match_check_0:  #356 (line in Coconut source)
                    options = _coconut_match_set_name_options  #356 (line in Coconut source)
                    path = _coconut_match_set_name_path  #356 (line in Coconut source)
                    name = _coconut_match_set_name_name  #356 (line in Coconut source)
                    trees = _coconut_match_set_name_trees  #356 (line in Coconut source)

                    inside = (*path, name)  #357 (line in Coconut source)
                    return _Group(options, inside, name, [_located(options, inside, t) for t in trees])  #358 (line in Coconut source)

            if not _coconut_match_check_0:  #359 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("options" not in _coconut_match_kwargs) and ("path" not in _coconut_match_kwargs):  #359 (line in Coconut source)
                    _coconut_match_set_name_options = _coconut_match_args[0]  #359 (line in Coconut source)
                    _coconut_match_set_name_path = _coconut_match_args[1]  #359 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_args[2]  #359 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_6, PlusTestOptions):  #359 (line in Coconut source)
                        _coconut_match_temp_7 = _coconut_match_temp_6 if _coconut_type(_coconut_match_temp_6) is PlusTestOptions and _coconut.len(_coconut_match_temp_6) == 2 else _coconut_match_data_fields(_coconut_match_temp_6, PlusTestOptions, 'PlusTestOptions', 2)  #359 (line in Coconut source)
                        if _coconut_match_temp_7 is not None:  #359 (line in Coconut source)
                            _coconut_match_set_name_change = _coconut_match_temp_7[0]  #359 (line in Coconut source)
                            _coconut_match_set_name_tree = _coconut_match_temp_7[1]  #359 (line in Coconut source)
                            if not _coconut_match_kwargs:  #359 (line in Coconut source)
                                _coconut_match_check_0 = True  #359 (line in Coconut source)
                if _coconut_match_check_0:  #359 (line in Coconut source)
                    options = _coconut_match_set_name_options  #359 (line in Coconut source)
                    path = _coconut_match_set_name_path  #359 (line in Coconut source)
                    change = _coconut_match_set_name_change  #359 (line in Coconut source)
                    tree = _coconut_match_set_name_tree  #359 (line in Coconut source)

                    try:  #359 (line in Coconut source)
                        _coconut_tre_check_0 = _located is _coconut_recursive_func_0  #359 (line in Coconut source)
                    except _coconut.NameError:  #359 (line in Coconut source)
                        _coconut_tre_check_0 = False  #359 (line in Coconut source)
                    if _coconut_tre_check_0:  #359 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_0(change(options), path, tree)  #359 (line in Coconut source)
                        continue  #359 (line in Coconut source)
                    else:  #359 (line in Coconut source)
                        return _coconut_tail_call_of(_located)(change(options), path, tree)  #359 (line in Coconut source)


            if not _coconut_match_check_0:  #360 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("options" not in _coconut_match_kwargs) and ("path" not in _coconut_match_kwargs):  #360 (line in Coconut source)
                    _coconut_match_set_name_options = _coconut_match_args[0]  #360 (line in Coconut source)
                    _coconut_match_set_name_path = _coconut_match_args[1]  #360 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_args[2]  #360 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_8, WithResource):  #360 (line in Coconut source)
                        _coconut_match_temp_9 = _coconut_match_temp_8 if _coconut_type(_coconut_match_temp_8) is WithResource and _coconut.len(_coconut_match_temp_8) == 2 else _coconut_match_data_fields(_coconut_match_temp_8, WithResource, 'WithResource', 2)  #360 (line in Coconut source)
                        if _coconut_match_temp_9 is not None:  #360 (line in Coconut source)
                            _coconut_match_set_name_resource = _coconut_match_temp_9[0]  #360 (line in Coconut source)
                            _coconut_match_set_name_tree = _coconut_match_temp_9[1]  #360 (line in Coconut source)
                            if not _coconut_match_kwargs:  #360 (line in Coconut source)
                                _coconut_match_check_0 = True  #360 (line in Coconut source)
                if _coconut_match_check_0:  #360 (line in Coconut source)
                    options = _coconut_match_set_name_options  #360 (line in Coconut source)
                    path = _coconut_match_set_name_path  #360 (line in Coconut source)
                    resource = _coconut_match_set_name_resource  #360 (line in Coconut source)
                    tree = _coconut_match_set_name_tree  #360 (line in Coconut source)

                    return _Resource(options, resource, lambda get: _located(options, path, tree(get)))  #361 (line in Coconut source)

            if not _coconut_match_check_0:  #362 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("options" not in _coconut_match_kwargs) and ("path" not in _coconut_match_kwargs):  #362 (line in Coconut source)
                    _coconut_match_set_name_options = _coconut_match_args[0]  #362 (line in Coconut source)
                    _coconut_match_set_name_path = _coconut_match_args[1]  #362 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_args[2]  #362 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_10, AskOptions):  #362 (line in Coconut source)
                        _coconut_match_temp_11 = _coconut_match_temp_10 if _coconut_type(_coconut_match_temp_10) is AskOptions and _coconut.len(_coconut_match_temp_10) == 1 else _coconut_match_data_fields(_coconut_match_temp_10, AskOptions, 'AskOptions', 1)  #362 (line in Coconut source)
                        if _coconut_match_temp_11 is not None:  #362 (line in Coconut source)
                            _coconut_match_set_name_tree = _coconut_match_temp_11[0]  #362 (line in Coconut source)
                            if not _coconut_match_kwargs:  #362 (line in Coconut source)
                                _coconut_match_check_0 = True  #362 (line in Coconut source)
                if _coconut_match_check_0:  #362 (line in Coconut source)
                    options = _coconut_match_set_name_options  #362 (line in Coconut source)
                    path = _coconut_match_set_name_path  #362 (line in Coconut source)
                    tree = _coconut_match_set_name_tree  #362 (line in Coconut source)

                    return _coconut_tail_call_of(_located)(options, path, tree(options))  #362 (line in Coconut source)

            if not _coconut_match_check_0:  #363 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("options" not in _coconut_match_kwargs) and ("path" not in _coconut_match_kwargs):  #363 (line in Coconut source)
                    _coconut_match_set_name_options = _coconut_match_args[0]  #363 (line in Coconut source)
                    _coconut_match_set_name_path = _coconut_match_args[1]  #363 (line in Coconut source)
                    _coconut_match_temp_12 = _coconut_match_args[2]  #363 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_12, After):  #363 (line in Coconut source)
                        _coconut_match_temp_13 = _coconut_match_temp_12 if _coconut_type(_coconut_match_temp_12) is After and _coconut.len(_coconut_match_temp_12) == 3 else _coconut_match_data_fields(_coconut_match_temp_12, After, 'After', 3)  #363 (line in Coconut source)
                        if _coconut_match_temp_13 is not None:  #363 (line in Coconut source)
                            _coconut_match_set_name_dependency = _coconut_match_temp_13[0]  #363 (line in Coconut source)
                            _coconut_match_set_name_pattern = _coconut_match_temp_13[1]  #363 (line in Coconut source)
                            _coconut_match_set_name_tree = _coconut_match_temp_13[2]  #363 (line in Coconut source)
                            if not _coconut_match_kwargs:  #363 (line in Coconut source)
                                _coconut_match_check_0 = True  #363 (line in Coconut source)
                if _coconut_match_check_0:  #363 (line in Coconut source)
                    options = _coconut_match_set_name_options  #363 (line in Coconut source)
                    path = _coconut_match_set_name_path  #363 (line in Coconut source)
                    dependency = _coconut_match_set_name_dependency  #363 (line in Coconut source)
                    pattern = _coconut_match_set_name_pattern  #363 (line in Coconut source)
                    tree = _coconut_match_set_name_tree  #363 (line in Coconut source)

                    return _After(options, dependency, pattern, _located(options, path, tree))  #364 (line in Coconut source)



            if _coconut_match_check_0 is False:  #353 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def _located:', _coconut_match_args, _coconut_match_kwargs)  #353 (line in Coconut source)
            return None  #353 (line in Coconut source)

    _coconut_recursive_func_0 = _located  #353 (line in Coconut source)



if TYPE_CHECKING:  #367 (line in Coconut source)
    _Selected = _coconut.TypeAliasType("_Selected", '(_coconut.typing.Tuple[bool, Maybe[_Located]])')  # type: _coconut.typing.TypeAlias  #367 (line in Coconut source)
else:  #367 (line in Coconut source)
    _Selected = _coconut_type_alias('_Selected', '(_coconut.typing.Tuple[bool, Maybe[_Located]])', _coconut.globals())  #367 (line in Coconut source)



if TYPE_CHECKING:  #370 (line in Coconut source)
    def _select(forced: bool, tree: _Located) -> _Selected:  #370 (line in Coconut source)
        """
    Whether any test in a tree is selected, and the tree with only those that
    are. If forced, all of them are, since a selected test depends on them.
    """  #370 (line in Coconut source)

        if _coconut.isinstance(tree, _Test):  #376 (line in Coconut source)
            _coconut_case_tree_4 = tree  #376 (line in Coconut source)
            _coconut_case_selected_0 = forced or testPatternMatches(lookupOption(TestPattern, _coconut_case_tree_4.options), _coconut_case_tree_4.path)  #377 (line in Coconut source)
            return (_coconut_case_selected_0, Just(_coconut_case_tree_4) if _coconut_case_selected_0 else nothing)  #378 (line in Coconut source)
        if _coconut.isinstance(tree, _Group):  #379 (line in Coconut source)
            _coconut_case_options_0 = tree.options  #379 (line in Coconut source)
            path = tree.path  #379 (line in Coconut source)
            name = tree.name  #379 (line in Coconut source)
            trees = tree.trees  #379 (line in Coconut source)
            any_selected, _coconut_case_chosen_0 = _select_all(forced, lookupOption(ExecutionMode, _coconut_case_options_0), trees)  #380 (line in Coconut source)
            return (any_selected, Just(_Group(_coconut_case_options_0, path, name, _coconut_case_chosen_0)) if _coconut_case_chosen_0 else nothing)  #381 (line in Coconut source)
        if _coconut.isinstance(tree, _Resource):  #382 (line in Coconut source)
            _coconut_case_options_1 = tree.options  #382 (line in Coconut source)
            resource = tree.resource  #382 (line in Coconut source)
            _coconut_case_tree_5 = tree.tree  #382 (line in Coconut source)
            _coconut_case_selected_1, _coconut_case_chosen_1 = _select(forced, _coconut_case_tree_5(_not_running))  #383 (line in Coconut source)
            return (_coconut_case_selected_1, (fmap)(const(_Resource(  #384 (line in Coconut source)
                _coconut_case_options_1, resource, lambda get: _just(_select(forced, _coconut_case_tree_5(get))[1]))), _coconut_case_chosen_1))  #385 (line in Coconut source)
        if _coconut.isinstance(tree, _After):  #387 (line in Coconut source)
            _coconut_case_options_2 = tree.options  #387 (line in Coconut source)
            dependency = tree.dependency  #387 (line in Coconut source)
            pattern = tree.pattern  #387 (line in Coconut source)
            _coconut_case_tree_6 = tree.tree  #387 (line in Coconut source)
            _coconut_case_selected_2, _coconut_case_chosen_2 = _select(forced, _coconut_case_tree_6)  #388 (line in Coconut source)
            return (_coconut_case_selected_2, (fmap)(_coconut_partial(_After, _coconut_case_options_2, dependency, pattern), _coconut_case_chosen_2))  #389 (line in Coconut source)


        raise _coconut.NotImplementedError  #370 (line in Coconut source)
else:  #370 (line in Coconut source)
    @_coconut_match_params('0 forced, tree', {"forced": 'bool', "tree": '_Located', "return": '_Selected'})  #370 (line in Coconut source)
    def _select(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #370 (line in Coconut source)
        """
    Whether any test in a tree is selected, and the tree with only those that
    are. If forced, all of them are, since a selected test depends on them.
    """  #370 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #370 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #370 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #370 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #370 (line in Coconut source)
        if not _coconut_match_check_1:  #376 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #376 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("forced" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("tree" in _coconut_match_kwargs)):  #376 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("forced")  #376 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("tree")  #376 (line in Coconut source)
                _coconut_match_set_name_forced = _coconut_match_temp_14  #376 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_15, _Test):  #376 (line in Coconut source)
                    _coconut_match_set_name_tree = _coconut_match_temp_15  #376 (line in Coconut source)
                    if not _coconut_match_kwargs:  #376 (line in Coconut source)
                        _coconut_match_check_1 = True  #376 (line in Coconut source)
            if _coconut_match_check_1:  #376 (line in Coconut source)
                forced = _coconut_match_set_name_forced  #376 (line in Coconut source)
                tree = _coconut_match_set_name_tree  #376 (line in Coconut source)

                selected = forced or testPatternMatches(lookupOption(TestPattern, tree.options), tree.path)  #377 (line in Coconut source)
                return (selected, Just(tree) if selected else nothing)  #378 (line in Coconut source)

        if not _coconut_match_check_1:  #379 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #379 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("forced" not in _coconut_match_kwargs):  #379 (line in Coconut source)
                _coconut_match_set_name_forced = _coconut_match_args[0]  #379 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_match_args[1]  #379 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_16, _Group):  #379 (line in Coconut source)
                    _coconut_match_temp_17 = _coconut_match_temp_16 if _coconut_type(_coconut_match_temp_16) is _Group and _coconut.len(_coconut_match_temp_16) == 4 else _coconut_match_data_fields(_coconut_match_temp_16, _Group, '_Group', 4)  #379 (line in Coconut source)
                    if _coconut_match_temp_17 is not None:  #379 (line in Coconut source)
                        _coconut_match_set_name_options = _coconut_match_temp_17[0]  #379 (line in Coconut source)
                        _coconut_match_set_name_path = _coconut_match_temp_17[1]  #379 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_17[2]  #379 (line in Coconut source)
                        _coconut_match_set_name_trees = _coconut_match_temp_17[3]  #379 (line in Coconut source)
                        if not _coconut_match_kwargs:  #379 (line in Coconut source)
                            _coconut_match_check_1 = True  #379 (line in Coconut source)
            if _coconut_match_check_1:  #379 (line in Coconut source)
                forced = _coconut_match_set_name_forced  #379 (line in Coconut source)
                options = _coconut_match_set_name_options  #379 (line in Coconut source)
                path = _coconut_match_set_name_path  #379 (line in Coconut source)
                name = _coconut_match_set_name_name  #379 (line in Coconut source)
                trees = _coconut_match_set_name_trees  #379 (line in Coconut source)

                any_selected, chosen = _select_all(forced, lookupOption(ExecutionMode, options), trees)  #380 (line in Coconut source)
                return (any_selected, Just(_Group(options, path, name, chosen)) if chosen else nothing)  #381 (line in Coconut source)

        if not _coconut_match_check_1:  #382 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #382 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("forced" not in _coconut_match_kwargs):  #382 (line in Coconut source)
                _coconut_match_set_name_forced = _coconut_match_args[0]  #382 (line in Coconut source)
                _coconut_match_temp_18 = _coconut_match_args[1]  #382 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_18, _Resource):  #382 (line in Coconut source)
                    _coconut_match_temp_19 = _coconut_match_temp_18 if _coconut_type(_coconut_match_temp_18) is _Resource and _coconut.len(_coconut_match_temp_18) == 3 else _coconut_match_data_fields(_coconut_match_temp_18, _Resource, '_Resource', 3)  #382 (line in Coconut source)
                    if _coconut_match_temp_19 is not None:  #382 (line in Coconut source)
                        _coconut_match_set_name_options = _coconut_match_temp_19[0]  #382 (line in Coconut source)
                        _coconut_match_set_name_resource = _coconut_match_temp_19[1]  #382 (line in Coconut source)
                        _coconut_match_set_name_tree = _coconut_match_temp_19[2]  #382 (line in Coconut source)
                        if not _coconut_match_kwargs:  #382 (line in Coconut source)
                            _coconut_match_check_1 = True  #382 (line in Coconut source)
            if _coconut_match_check_1:  #382 (line in Coconut source)
                forced = _coconut_match_set_name_forced  #382 (line in Coconut source)
                options = _coconut_match_set_name_options  #382 (line in Coconut source)
                resource = _coconut_match_set_name_resource  #382 (line in Coconut source)
                tree = _coconut_match_set_name_tree  #382 (line in Coconut source)

                selected, chosen = _select(forced, tree(_not_running))  #383 (line in Coconut source)
                return (selected, (fmap)(const(_Resource(  #384 (line in Coconut source)
                    options, resource, lambda get: _just(_select(forced, tree(get))[1]))), chosen))  #385 (line in Coconut source)

        if not _coconut_match_check_1:  #387 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #387 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("forced" not in _coconut_match_kwargs):  #387 (line in Coconut source)
                _coconut_match_set_name_forced = _coconut_match_args[0]  #387 (line in Coconut source)
                _coconut_match_temp_20 = _coconut_match_args[1]  #387 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_20, _After):  #387 (line in Coconut source)
                    _coconut_match_temp_21 = _coconut_match_temp_20 if _coconut_type(_coconut_match_temp_20) is _After and _coconut.len(_coconut_match_temp_20) == 4 else _coconut_match_data_fields(_coconut_match_temp_20, _After, '_After', 4)  #387 (line in Coconut source)
                    if _coconut_match_temp_21 is not None:  #387 (line in Coconut source)
                        _coconut_match_set_name_options = _coconut_match_temp_21[0]  #387 (line in Coconut source)
                        _coconut_match_set_name_dependency = _coconut_match_temp_21[1]  #387 (line in Coconut source)
                        _coconut_match_set_name_pattern = _coconut_match_temp_21[2]  #387 (line in Coconut source)
                        _coconut_match_set_name_tree = _coconut_match_temp_21[3]  #387 (line in Coconut source)
                        if not _coconut_match_kwargs:  #387 (line in Coconut source)
                            _coconut_match_check_1 = True  #387 (line in Coconut source)
            if _coconut_match_check_1:  #387 (line in Coconut source)
                forced = _coconut_match_set_name_forced  #387 (line in Coconut source)
                options = _coconut_match_set_name_options  #387 (line in Coconut source)
                dependency = _coconut_match_set_name_dependency  #387 (line in Coconut source)
                pattern = _coconut_match_set_name_pattern  #387 (line in Coconut source)
                tree = _coconut_match_set_name_tree  #387 (line in Coconut source)

                selected, chosen = _select(forced, tree)  #388 (line in Coconut source)
                return (selected, (fmap)(_coconut_partial(_After, options, dependency, pattern), chosen))  #389 (line in Coconut source)



        if _coconut_match_check_1 is False:  #370 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _select:', _coconut_match_args, _coconut_match_kwargs)  #370 (line in Coconut source)




@_coconut_tco  #392 (line in Coconut source)
def _just(tree: Maybe[_Located]) -> _Located:  #392 (line in Coconut source)
    return _coconut_tail_call_of(maybe)(_Group(OptionSet(), (), "", ()), ident, tree)  #392 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_just)  #392 (line in Coconut source)


if TYPE_CHECKING:  #395 (line in Coconut source)
    def _select_all(forced: bool, mode: ExecutionMode, trees: _coconut.typing.Sequence[_Located]) -> (_coconut.typing.Tuple[bool, T.List[_Located]]):  #395 (line in Coconut source)
        """_select for the trees in a group."""  #395 (line in Coconut source)

        if _coconut.isinstance(mode, Dependent):  #398 (line in Coconut source)
            _coconut_case_results_0 = list(scan(  #400 (line in Coconut source)
                lambda acc, tree: _select(acc[0], tree), reversed(trees), (forced, T.cast(Maybe[_Located], nothing))))  #401 (line in Coconut source)
            return (_coconut_case_results_0[-1][0], _chosen(reversed(_coconut_case_results_0)))  #403 (line in Coconut source)
        _coconut_case_results_1 = [_select(forced, tree) for tree in trees]  #405 (line in Coconut source)
        return (any((selected for selected, _ in _coconut_case_results_1)), _chosen(_coconut_case_results_1))  #406 (line in Coconut source)


else:  #395 (line in Coconut source)
    @_coconut_match_params('2 forced, mode, trees', {"forced": 'bool', "mode": 'ExecutionMode', "trees": '_coconut.typing.Sequence[_Located]', "return": '(_coconut.typing.Tuple[bool, T.List[_Located]])'})  #395 (line in Coconut source)
    def _select_all(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #395 (line in Coconut source)
        """_select for the trees in a group."""  #395 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #395 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #395 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #395 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #395 (line in Coconut source)
        if not _coconut_match_check_2:  #398 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #398 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("forced" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("trees" in _coconut_match_kwargs)):  #398 (line in Coconut source)
                _coconut_match_set_name_forced = _coconut_match_args[0]  #398 (line in Coconut source)
                _coconut_match_temp_22 = _coconut_match_args[1]  #398 (line in Coconut source)
                _coconut_match_temp_23 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("trees")  #398 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_22, Dependent):  #398 (line in Coconut source)
                    _coconut_match_temp_24 = _coconut_match_data_fields(_coconut_match_temp_22, Dependent, 'Dependent', 1)  #398 (line in Coconut source)
                    _coconut_match_set_name_trees = _coconut_match_temp_23  #398 (line in Coconut source)
                    if _coconut_match_temp_24 is not None:  #398 (line in Coconut source)
                        if not _coconut_match_kwargs:  #398 (line in Coconut source)
                            _coconut_match_check_2 = True  #398 (line in Coconut source)
            if _coconut_match_check_2:  #398 (line in Coconut source)
                forced = _coconut_match_set_name_forced  #398 (line in Coconut source)
                trees = _coconut_match_set_name_trees  #398 (line in Coconut source)
# (from the last to the first, since each depends on those before it)
                results = list(scan(  #400 (line in Coconut source)
                    lambda acc, tree: _select(acc[0], tree), reversed(trees), (forced, T.cast(Maybe[_Located], nothing))))  #401 (line in Coconut source)
                return (results[-1][0], _chosen(reversed(results)))  #403 (line in Coconut source)

        if not _coconut_match_check_2:  #404 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #404 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("forced" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("trees" in _coconut_match_kwargs)):  #404 (line in Coconut source)
                _coconut_match_set_name_forced = _coconut_match_args[0]  #404 (line in Coconut source)
                _coconut_match_temp_25 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("trees")  #404 (line in Coconut source)
                _coconut_match_set_name_trees = _coconut_match_temp_25  #404 (line in Coconut source)
                if not _coconut_match_kwargs:  #404 (line in Coconut source)
                    _coconut_match_check_2 = True  #404 (line in Coconut source)
            if _coconut_match_check_2:  #404 (line in Coconut source)
                forced = _coconut_match_set_name_forced  #404 (line in Coconut source)
                trees = _coconut_match_set_name_trees  #404 (line in Coconut source)

                results = [_select(forced, tree) for tree in trees]  #405 (line in Coconut source)
                return (any((selected for selected, _ in results)), _chosen(results))  #406 (line in Coconut source)



        if _coconut_match_check_2 is False:  #395 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _select_all:', _coconut_match_args, _coconut_match_kwargs)  #395 (line in Coconut source)




def _chosen(results: _coconut.typing.Iterable[_Selected]) -> T.List[_Located]:  #409 (line in Coconut source)
    return [tree for _, found in results for tree in found]  #409 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_chosen)  #409 (line in Coconut source)


if TYPE_CHECKING:  #412 (line in Coconut source)
    @_coconut_tco  #412 (line in Coconut source)
    def _fold_selected(fold: TreeFold, tree: _Located) -> T.Any:  #412 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_1() -> None:  #412 (line in Coconut source)
            if _coconut.isinstance(tree, _Test) or _coconut.isinstance(tree, _Group) or _coconut.isinstance(tree, _Resource) or _coconut.isinstance(tree, _After):  #412 (line in Coconut source)
                pass  #412 (line in Coconut source)
            else:  #412 (line in Coconut source)
                _coconut.match_must_be_total(tree)  #412 (line in Coconut source)
        if _coconut.isinstance(tree, _Test):  #414 (line in Coconut source)
            _coconut_case_options_3 = tree.options  #414 (line in Coconut source)
            path = tree.path  #414 (line in Coconut source)
            test = tree.test  #414 (line in Coconut source)
            return fold.foldSingle(_coconut_case_options_3, path[-1], test)  #414 (line in Coconut source)
        if _coconut.isinstance(tree, _Group):  #415 (line in Coconut source)
            _coconut_case_options_4 = tree.options  #415 (line in Coconut source)
            name = tree.name  #415 (line in Coconut source)
            trees = tree.trees  #415 (line in Coconut source)
            return fold.foldGroup(_coconut_case_options_4, name, [_fold_selected(fold, t) for t in trees])  #416 (line in Coconut source)
        if _coconut.isinstance(tree, _Resource):  #417 (line in Coconut source)
            _coconut_case_options_5 = tree.options  #417 (line in Coconut source)
            resource = tree.resource  #417 (line in Coconut source)
            _coconut_case_tree_7 = tree.tree  #417 (line in Coconut source)
            return fold.foldResource(_coconut_case_options_5, resource, lambda get: _fold_selected(fold, _coconut_case_tree_7(get)))  #418 (line in Coconut source)
        if _coconut.isinstance(tree, _After):  #419 (line in Coconut source)
            _coconut_case_options_6 = tree.options  #419 (line in Coconut source)
            dependency = tree.dependency  #419 (line in Coconut source)
            pattern = tree.pattern  #419 (line in Coconut source)
            _coconut_case_tree_8 = tree.tree  #419 (line in Coconut source)
            return fold.foldAfter(_coconut_case_options_6, dependency, pattern, _fold_selected(fold, _coconut_case_tree_8))  #420 (line in Coconut source)


        raise _coconut.NotImplementedError  #412 (line in Coconut source)
else:  #412 (line in Coconut source)
    @_coconut_tco  #412 (line in Coconut source)
    @_coconut_match_params('2 fold, tree', {"fold": 'TreeFold', "tree": '_Located', "return": 'T.Any'})  #413 (line in Coconut source)
    def _fold_selected(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #412 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #412 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #412 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #412 (line in Coconut source)
        if not _coconut_match_check_3:  #414 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("fold" not in _coconut_match_kwargs):  #414 (line in Coconut source)
                _coconut_match_set_name_fold = _coconut_match_args[0]  #414 (line in Coconut source)
                _coconut_match_temp_26 = _coconut_match_args[1]  #414 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_26, _Test):  #414 (line in Coconut source)
                    _coconut_match_temp_27 = _coconut_match_temp_26 if _coconut_type(_coconut_match_temp_26) is _Test and _coconut.len(_coconut_match_temp_26) == 3 else _coconut_match_data_fields(_coconut_match_temp_26, _Test, '_Test', 3)  #414 (line in Coconut source)
                    if _coconut_match_temp_27 is not None:  #414 (line in Coconut source)
                        _coconut_match_set_name_options = _coconut_match_temp_27[0]  #414 (line in Coconut source)
                        _coconut_match_set_name_path = _coconut_match_temp_27[1]  #414 (line in Coconut source)
                        _coconut_match_set_name_test = _coconut_match_temp_27[2]  #414 (line in Coconut source)
                        if not _coconut_match_kwargs:  #414 (line in Coconut source)
                            _coconut_match_check_3 = True  #414 (line in Coconut source)
            if _coconut_match_check_3:  #414 (line in Coconut source)
                fold = _coconut_match_set_name_fold  #414 (line in Coconut source)
                options = _coconut_match_set_name_options  #414 (line in Coconut source)
                path = _coconut_match_set_name_path  #414 (line in Coconut source)
                test = _coconut_match_set_name_test  #414 (line in Coconut source)

                return _coconut_tail_call_of(fold.foldSingle)(options, path[-1], test)  #414 (line in Coconut source)

        if not _coconut_match_check_3:  #415 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("fold" not in _coconut_match_kwargs):  #415 (line in Coconut source)
                _coconut_match_set_name_fold = _coconut_match_args[0]  #415 (line in Coconut source)
                _coconut_match_temp_28 = _coconut_match_args[1]  #415 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_28, _Group):  #415 (line in Coconut source)
                    _coconut_match_temp_29 = _coconut_match_temp_28 if _coconut_type(_coconut_match_temp_28) is _Group and _coconut.len(_coconut_match_temp_28) == 4 else _coconut_match_data_fields(_coconut_match_temp_28, _Group, '_Group', 4)  #415 (line in Coconut source)
                    if _coconut_match_temp_29 is not None:  #415 (line in Coconut source)
                        _coconut_match_set_name_options = _coconut_match_temp_29[0]  #415 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_29[2]  #415 (line in Coconut source)
                        _coconut_match_set_name_trees = _coconut_match_temp_29[3]  #415 (line in Coconut source)
                        if not _coconut_match_kwargs:  #415 (line in Coconut source)
                            _coconut_match_check_3 = True  #415 (line in Coconut source)
            if _coconut_match_check_3:  #415 (line in Coconut source)
                fold = _coconut_match_set_name_fold  #415 (line in Coconut source)
                options = _coconut_match_set_name_options  #415 (line in Coconut source)
                name = _coconut_match_set_name_name  #415 (line in Coconut source)
                trees = _coconut_match_set_name_trees  #415 (line in Coconut source)

                return _coconut_tail_call_of(fold.foldGroup)(options, name, [_fold_selected(fold, t) for t in trees])  #416 (line in Coconut source)

        if not _coconut_match_check_3:  #417 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("fold" not in _coconut_match_kwargs):  #417 (line in Coconut source)
                _coconut_match_set_name_fold = _coconut_match_args[0]  #417 (line in Coconut source)
                _coconut_match_temp_30 = _coconut_match_args[1]  #417 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_30, _Resource):  #417 (line in Coconut source)
                    _coconut_match_temp_31 = _coconut_match_temp_30 if _coconut_type(_coconut_match_temp_30) is _Resource and _coconut.len(_coconut_match_temp_30) == 3 else _coconut_match_data_fields(_coconut_match_temp_30, _Resource, '_Resource', 3)  #417 (line in Coconut source)
                    if _coconut_match_temp_31 is not None:  #417 (line in Coconut source)
                        _coconut_match_set_name_options = _coconut_match_temp_31[0]  #417 (line in Coconut source)
                        _coconut_match_set_name_resource = _coconut_match_temp_31[1]  #417 (line in Coconut source)
                        _coconut_match_set_name_tree = _coconut_match_temp_31[2]  #417 (line in Coconut source)
                        if not _coconut_match_kwargs:  #417 (line in Coconut source)
                            _coconut_match_check_3 = True  #417 (line in Coconut source)
            if _coconut_match_check_3:  #417 (line in Coconut source)
                fold = _coconut_match_set_name_fold  #417 (line in Coconut source)
                options = _coconut_match_set_name_options  #417 (line in Coconut source)
                resource = _coconut_match_set_name_resource  #417 (line in Coconut source)
                tree = _coconut_match_set_name_tree  #417 (line in Coconut source)

                return _coconut_tail_call_of(fold.foldResource)(options, resource, lambda get: _fold_selected(fold, tree(get)))  #418 (line in Coconut source)

        if not _coconut_match_check_3:  #419 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("fold" not in _coconut_match_kwargs):  #419 (line in Coconut source)
                _coconut_match_set_name_fold = _coconut_match_args[0]  #419 (line in Coconut source)
                _coconut_match_temp_32 = _coconut_match_args[1]  #419 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_32, _After):  #419 (line in Coconut source)
                    _coconut_match_temp_33 = _coconut_match_temp_32 if _coconut_type(_coconut_match_temp_32) is _After and _coconut.len(_coconut_match_temp_32) == 4 else _coconut_match_data_fields(_coconut_match_temp_32, _After, '_After', 4)  #419 (line in Coconut source)
                    if _coconut_match_temp_33 is not None:  #419 (line in Coconut source)
                        _coconut_match_set_name_options = _coconut_match_temp_33[0]  #419 (line in Coconut source)
                        _coconut_match_set_name_dependency = _coconut_match_temp_33[1]  #419 (line in Coconut source)
                        _coconut_match_set_name_pattern = _coconut_match_temp_33[2]  #419 (line in Coconut source)
                        _coconut_match_set_name_tree = _coconut_match_temp_33[3]  #419 (line in Coconut source)
                        if not _coconut_match_kwargs:  #419 (line in Coconut source)
                            _coconut_match_check_3 = True  #419 (line in Coconut source)
            if _coconut_match_check_3:  #419 (line in Coconut source)
                fold = _coconut_match_set_name_fold  #419 (line in Coconut source)
                options = _coconut_match_set_name_options  #419 (line in Coconut source)
                dependency = _coconut_match_set_name_dependency  #419 (line in Coconut source)
                pattern = _coconut_match_set_name_pattern  #419 (line in Coconut source)
                tree = _coconut_match_set_name_tree  #419 (line in Coconut source)

                return _coconut_tail_call_of(fold.foldAfter)(options, dependency, pattern, _fold_selected(fold, tree))  #420 (line in Coconut source)



        if _coconut_match_check_3 is False:  #412 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _fold_selected:', _coconut_match_args, _coconut_match_kwargs)  #412 (line in Coconut source)




@_coconut_tco  #423 (line in Coconut source)
def treeOptions(tree: TestTree) -> T.List[Option]:  #423 (line in Coconut source)
    """
    treeOptions :: TestTree -> [OptionDescription]
    -- the options that the kinds of tests in a tree use
    """  #427 (line in Coconut source)
    return _coconut_tail_call_of(uniqueOptionDescriptions)([*foldTestTree0([], trivialFold._replace(  #428 (line in Coconut source)
        foldSingle=lambda _options, _name, test: list(test.__testOptions__),  #429 (line in Coconut source)
        foldGroup=lambda _options, _name, xs: list(flatten(xs))),  #430 (line in Coconut source)
        OptionSet(), tree),])  #431 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(treeOptions)  #423 (line in Coconut source)


__all__ = [  #434 (line in Coconut source)
    "ConsoleFormat",  #435 (line in Coconut source)
    "ConsoleFormatPrinter",  #436 (line in Coconut source)
    "ResultDetailsPrinter",  #437 (line in Coconut source)
    "noResultDetails",  #438 (line in Coconut source)
    "failFormat",  #439 (line in Coconut source)
    "infoFailFormat",  #440 (line in Coconut source)
    "okFormat",  #441 (line in Coconut source)
    "infoOkFormat",  #442 (line in Coconut source)
    "skippedFormat",  #443 (line in Coconut source)
    "FailureReason",  #444 (line in Coconut source)
    "TestThrewException",  #445 (line in Coconut source)
    "TestFailed",  #446 (line in Coconut source)
    "TestTimedOut",  #447 (line in Coconut source)
    "TestDepFailed",  #448 (line in Coconut source)
    "Outcome",  #449 (line in Coconut source)
    "Success",  #450 (line in Coconut source)
    "Failure",  #451 (line in Coconut source)
    "Result",  #452 (line in Coconut source)
    "resultSuccessful",  #453 (line in Coconut source)
    "exceptionResult",  #454 (line in Coconut source)
    "testFailed",  #455 (line in Coconut source)
    "Progress",  #456 (line in Coconut source)
    "emptyProgress",  #457 (line in Coconut source)
    "IsTest",  #458 (line in Coconut source)
    "ResourceSpec",  #459 (line in Coconut source)
    "ResourceError",  #460 (line in Coconut source)
    "NotRunningTests",  #461 (line in Coconut source)
    "UnexpectedState",  #462 (line in Coconut source)
    "UseOutsideOfTest",  #463 (line in Coconut source)
    "DependencyType",  #464 (line in Coconut source)
    "AllSucceed",  #465 (line in Coconut source)
    "AllFinish",  #466 (line in Coconut source)
    "Parallel",  #467 (line in Coconut source)
    "InParallel",  #468 (line in Coconut source)
    "NonParallel",  #469 (line in Coconut source)
    "ExecutionMode",  #470 (line in Coconut source)
    "Dependent",  #471 (line in Coconut source)
    "Independent",  #472 (line in Coconut source)
    "TestTree",  #473 (line in Coconut source)
    "SingleTest",  #474 (line in Coconut source)
    "TestGroup",  #475 (line in Coconut source)
    "PlusTestOptions",  #476 (line in Coconut source)
    "WithResource",  #477 (line in Coconut source)
    "AskOptions",  #478 (line in Coconut source)
    "After",  #479 (line in Coconut source)
    "TestName",  #480 (line in Coconut source)
    "Time",  #481 (line in Coconut source)
    "testGroup",  #482 (line in Coconut source)
    "dependentTestGroup",  #483 (line in Coconut source)
    "sequentialTestGroup",  #484 (line in Coconut source)
    "inOrderTestGroup",  #485 (line in Coconut source)
    "after_",  #486 (line in Coconut source)
    "after",  #487 (line in Coconut source)
    "TreeFold",  #488 (line in Coconut source)
    "trivialFold",  #489 (line in Coconut source)
    "foldTestTree",  #490 (line in Coconut source)
    "foldTestTree0",  #491 (line in Coconut source)
    "treeOptions"]  #492 (line in Coconut source)
