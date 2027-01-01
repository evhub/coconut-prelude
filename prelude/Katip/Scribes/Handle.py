#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x60a26b74

# Compiled with Coconut version 3.4.0-post_dev141
# This file was compiled from ../../../prelude-source/Katip/Scribes/Handle.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Katip.Scribes.Handle (from the katip package): logging to a handle, such as
stdout, or to a file, a line for each message.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev141', '39', True)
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



if TYPE_CHECKING:  #6 (line in Coconut source)
    import typing as T  #6 (line in Coconut source)
else:  #6 (line in Coconut source)
    try:  #6 (line in Coconut source)
        T = _coconut.typing  #6 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #6 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #6 (line in Coconut source)

from prelude.base.classes import bind  #8 (line in Coconut source)
from prelude.base.classes import pure  #8 (line in Coconut source)
from prelude.base.do_notation import do  #9 (line in Coconut source)
from prelude.base.io import IO  #10 (line in Coconut source)
from prelude.base.show import show  #11 (line in Coconut source)
from prelude.base.types import Just  #12 (line in Coconut source)
from prelude.base.types import maybe  #12 (line in Coconut source)
from prelude.base.types import nothing  #12 (line in Coconut source)
from prelude.Control.Concurrent.MVar import newMVar  #13 (line in Coconut source)
from prelude.Control.Concurrent.MVar import withMVar  #13 (line in Coconut source)
from prelude.Control.Exception.Safe import finally_  #14 (line in Coconut source)
from prelude.Data.Aeson import Array  #15 (line in Coconut source)
from prelude.Data.Aeson import Bool  #15 (line in Coconut source)
from prelude.Data.Aeson import encode  #15 (line in Coconut source)
from prelude.Data.Aeson import Null  #15 (line in Coconut source)
from prelude.Data.Aeson import Number  #15 (line in Coconut source)
from prelude.Data.Aeson import Object  #15 (line in Coconut source)
from prelude.Data.Aeson import String  #15 (line in Coconut source)
from prelude.Data.Aeson import Value  #15 (line in Coconut source)
from prelude.Data.Scientific import _as_scientific  #16 (line in Coconut source)
from prelude.Data.Scientific import formatScientific  #16 (line in Coconut source)
from prelude.Data.Scientific import Generic  #16 (line in Coconut source)
from prelude.Data.Scientific import isFloating  #16 (line in Coconut source)
from prelude.Data.Scientific import Scientific  #16 (line in Coconut source)
from prelude.Katip.Core import AlertS  #19 (line in Coconut source)
from prelude.Katip.Core import CriticalS  #19 (line in Coconut source)
from prelude.Katip.Core import defaultScribeSettings  #19 (line in Coconut source)
from prelude.Katip.Core import EmergencyS  #19 (line in Coconut source)
from prelude.Katip.Core import ErrorS  #19 (line in Coconut source)
from prelude.Katip.Core import initLogEnv  #19 (line in Coconut source)
from prelude.Katip.Core import intercalateNs  #19 (line in Coconut source)
from prelude.Katip.Core import Item  #19 (line in Coconut source)
from prelude.Katip.Core import itemJson  #19 (line in Coconut source)
from prelude.Katip.Core import locationToString  #19 (line in Coconut source)
from prelude.Katip.Core import LogEnv  #19 (line in Coconut source)
from prelude.Katip.Core import payloadObject  #19 (line in Coconut source)
from prelude.Katip.Core import PermitFunc  #19 (line in Coconut source)
from prelude.Katip.Core import registerScribe  #19 (line in Coconut source)
from prelude.Katip.Core import renderSeverity  #19 (line in Coconut source)
from prelude.Katip.Core import Scribe  #19 (line in Coconut source)
from prelude.Katip.Core import Severity  #19 (line in Coconut source)
from prelude.Katip.Core import Verbosity  #19 (line in Coconut source)
from prelude.Katip.Core import WarningS  #19 (line in Coconut source)
from prelude.Katip.Format.Time import formatAsLogTime  #40 (line in Coconut source)
from prelude.System.IO import AppendMode  #41 (line in Coconut source)
from prelude.System.IO import hClose  #41 (line in Coconut source)
from prelude.System.IO import hFlush  #41 (line in Coconut source)
from prelude.System.IO import hIsTerminalDevice  #41 (line in Coconut source)
from prelude.System.IO import hPutStrLn  #41 (line in Coconut source)
from prelude.System.IO import hSetBuffering  #41 (line in Coconut source)
from prelude.System.IO import LineBuffering  #41 (line in Coconut source)
from prelude.System.IO import openFile  #41 (line in Coconut source)
from prelude.System.IO import stdout  #41 (line in Coconut source)

#: type ItemFormatter a = Bool -> Verbosity -> Item a -> Builder
#: -- the text of a message, given whether to use colors
if TYPE_CHECKING:  #55 (line in Coconut source)
    ItemFormatter = _coconut.TypeAliasType("ItemFormatter", '_coconut.typing.Callable[[bool, Verbosity, Item[T.Any]], str]')  # type: _coconut.typing.TypeAlias  #55 (line in Coconut source)
else:  #55 (line in Coconut source)
    ItemFormatter = _coconut_type_alias('ItemFormatter', '_coconut.typing.Callable[[bool, Verbosity, Item[T.Any]], str]', _coconut.globals())  #55 (line in Coconut source)



class _coconut_union_ColorStrategy(_coconut.union_base):  #58 (line in Coconut source)
    """
    data ColorStrategy = ColorLog Bool | ColorIfTerminal
    -- whether to use colors, or for a terminal only
    """  #62 (line in Coconut source)
    __slots__ = ()  #58 (line in Coconut source)
    if TYPE_CHECKING:  #58 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[ColorLog], _coconut.typing.Type[ColorIfTerminal]], ...]]'  #58 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_ColorStrategy]]'  #58 (line in Coconut source)
    else:  #58 (line in Coconut source)
        _coconut_union_variants = ('ColorLog', 'ColorIfTerminal')  #58 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_ColorStrategy = _coconut.class_named(_coconut_py_str('ColorStrategy'))(_coconut_union_ColorStrategy)  #58 (line in Coconut source)
class ColorLog(_coconut_union_ColorStrategy, _coconut.NamedTuple("ColorLog", [("colored", 'bool')]), _coconut.union_variant):  #63 (line in Coconut source)
    __slots__ = ()  #63 (line in Coconut source)
    _coconut_is_data = True  #63 (line in Coconut source)
    __match_args__ = ('colored',)  #63 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #63 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #63 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #63 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #63 (line in Coconut source)
    def __eq__(self, other):  #63 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #63 (line in Coconut source)
    def __hash__(self):  #63 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #63 (line in Coconut source)
    if not TYPE_CHECKING:  #63 (line in Coconut source)
        colored: bool  #63 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #63 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #63 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #63 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #63 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #63 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (colored,) = _coconut.data_field_getters(1)  #63 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #63 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('colored',))  #63 (line in Coconut source)
class ColorIfTerminal(_coconut_union_ColorStrategy, _coconut.collections.namedtuple("ColorIfTerminal", ()), _coconut.union_variant):  #64 (line in Coconut source)
    __slots__ = ()  #64 (line in Coconut source)
    _coconut_is_data = True  #64 (line in Coconut source)
    __match_args__ = ()  #64 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #64 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #64 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #64 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #64 (line in Coconut source)
    def __eq__(self, other):  #64 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #64 (line in Coconut source)
    def __hash__(self):  #64 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #64 (line in Coconut source)
    if not TYPE_CHECKING:  #64 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #64 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #64 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #64 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #64 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #64 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #64 (line in Coconut source)



if TYPE_CHECKING:  #58 (line in Coconut source)
    ColorStrategy: _coconut.typing.TypeAlias = ColorLog | ColorIfTerminal  #58 (line in Coconut source)
else:  #58 (line in Coconut source)
    _coconut_union_ColorStrategy.__union_variants__ = (ColorLog, ColorIfTerminal)  #58 (line in Coconut source)
    _coconut_union_ColorStrategy.__union__ = _coconut_union_ColorStrategy  #58 (line in Coconut source)
    ColorStrategy = _coconut_union_ColorStrategy  #58 (line in Coconut source)

def brackets(s: str) -> str:  #67 (line in Coconut source)
    """
    brackets :: Builder -> Builder
    """  #70 (line in Coconut source)
    return f"[{s}]"  #71 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(brackets)  #67 (line in Coconut source)


@_coconut_tco  #74 (line in Coconut source)
def _format_number(n: _coconut.typing.Union[int, float, Scientific]) -> str:  #74 (line in Coconut source)
    _coconut_where_x_0 = _as_scientific(n)  #76 (line in Coconut source)


    return _coconut_tail_call_of(formatScientific)(Generic(), nothing if isFloating(_coconut_where_x_0) else Just(0), _coconut_where_x_0)  #75 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_format_number)  #74 (line in Coconut source)


if TYPE_CHECKING:  #79 (line in Coconut source)
    def renderPair(key: str, v: Value) -> T.List[str]:  #79 (line in Coconut source)
        """
    renderPair :: (Text, Value) -> [Builder]
    -- "key:value", with the path to each value that's inside of others, like key.0.name
    """  #79 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #79 (line in Coconut source)
            if _coconut.isinstance(v, _coconut.unhandled_data_type(Object, 1)[0] or Object) or _coconut.isinstance(v, _coconut.unhandled_data_type(Array, 1)[0] or Array) or _coconut.isinstance(v, _coconut.unhandled_data_type(String, 1)[0] or String) or _coconut.isinstance(v, _coconut.unhandled_data_type(Number, 1)[0] or Number) or _coconut.isinstance(v, _coconut.unhandled_data_type(Bool, 1)[0] or Bool) or _coconut.isinstance(v, _coconut.unhandled_data_type(Null, 0)[0] or Null):  #79 (line in Coconut source)
                pass  #79 (line in Coconut source)
            else:  #79 (line in Coconut source)
                _coconut.match_must_be_total(v)  #79 (line in Coconut source)
        _coconut_case_fields_0 = _coconut_match_fields(None, Object, 'Object', 1)  # type: _coconut_matched_fields  #85 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, Array, 'Array', 1)  # type: _coconut_matched_fields  #88 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, String, 'String', 1)  # type: _coconut_matched_fields  #91 (line in Coconut source)
        _coconut_case_fields_3 = _coconut_match_fields(None, Number, 'Number', 1)  # type: _coconut_matched_fields  #92 (line in Coconut source)
        _coconut_case_fields_4 = _coconut_match_fields(None, Bool, 'Bool', 1)  # type: _coconut_matched_fields  #93 (line in Coconut source)
        _coconut_case_fields_5 = _coconut_match_fields(None, Null, 'Null', 0)  # type: _coconut_matched_fields  #94 (line in Coconut source)
        if _coconut.isinstance(v, Object):  #86 (line in Coconut source)
            items = _coconut.data_fields_tuple(_coconut.fields_of(Object)(  #85 (line in Coconut source)
                v))[0]  #86 (line in Coconut source)
            return [*flatten((renderPair(f"{key}.{k}", v) for k, v in items.items())),]  #86 (line in Coconut source)
        if _coconut.isinstance(v, Array):  #89 (line in Coconut source)
            elems = _coconut.data_fields_tuple(_coconut.fields_of(Array)(  #88 (line in Coconut source)
                v))[0]  #89 (line in Coconut source)
            return [*flatten((renderPair(f"{key}.{i}", v) for i, v in enumerate(elems))),]  #89 (line in Coconut source)
        if _coconut.isinstance(v, String):  #91 (line in Coconut source)
            text = _coconut.data_fields_tuple(_coconut.fields_of(String)(v))[0]  #91 (line in Coconut source)
            return [f"{key}:{text}",]  #91 (line in Coconut source)
        if _coconut.isinstance(v, Number):  #92 (line in Coconut source)
            n = _coconut.data_fields_tuple(_coconut.fields_of(Number)(v))[0]  #92 (line in Coconut source)
            return [f"{key}:{_format_number(n)}",]  #92 (line in Coconut source)
        if _coconut.isinstance(v, Bool):  #93 (line in Coconut source)
            b = _coconut.data_fields_tuple(_coconut.fields_of(Bool)(v))[0]  #93 (line in Coconut source)
            return [f"{key}:{b}",]  #93 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(Null, _coconut.typing.cast(Null, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #94 (line in Coconut source)
        if _coconut.is_instance(v, _coconut_case_instance_0):  #94 (line in Coconut source)
            return [f"{key}:null",]  #94 (line in Coconut source)


        raise _coconut.NotImplementedError  #79 (line in Coconut source)
else:  #79 (line in Coconut source)
    @_coconut_match_params('2 key, v', {"key": 'str', "v": 'Value', "return": 'T.List[str]'})  #79 (line in Coconut source)
    def renderPair(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #79 (line in Coconut source)
        """
    renderPair :: (Text, Value) -> [Builder]
    -- "key:value", with the path to each value that's inside of others, like key.0.name
    """  #79 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #79 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #79 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #79 (line in Coconut source)
        if not _coconut_match_check_0:  #85 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("key" not in _coconut_match_kwargs):  #85 (line in Coconut source)
                _coconut_match_set_name_key = _coconut_match_args[0]  #85 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[1]  #85 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, Object if TYPE_CHECKING or _coconut_type(Object) is _coconut_type else _coconut_checkable(Object)):  #85 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_fields(_coconut_match_temp_0, Object, 'Object', 1)  # type: _coconut_matched_fields  #85 (line in Coconut source)
                    if _coconut_match_temp_1 is not None:  #85 (line in Coconut source)
                        _coconut_match_set_name_items = _coconut_match_temp_1[0]  #85 (line in Coconut source)
                        if not _coconut_match_kwargs:  #85 (line in Coconut source)
                            _coconut_match_check_0 = True  #85 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_1 is None:  #85 (line in Coconut source)
                        _coconut_match_check_0 = None  #85 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_0, Object, 'Object', 1, ())  #85 (line in Coconut source)
            if _coconut_match_check_0:  #85 (line in Coconut source)
                key = _coconut_match_set_name_key  #85 (line in Coconut source)
                items = _coconut_match_set_name_items  #85 (line in Coconut source)

                return [*flatten((renderPair(f"{key}.{k}", v) for k, v in items.items())),]  #86 (line in Coconut source)

        if not _coconut_match_check_0:  #88 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("key" not in _coconut_match_kwargs):  #88 (line in Coconut source)
                _coconut_match_set_name_key = _coconut_match_args[0]  #88 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[1]  #88 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_2, Array if TYPE_CHECKING or _coconut_type(Array) is _coconut_type else _coconut_checkable(Array)):  #88 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_fields(_coconut_match_temp_2, Array, 'Array', 1)  # type: _coconut_matched_fields  #88 (line in Coconut source)
                    if _coconut_match_temp_3 is not None:  #88 (line in Coconut source)
                        _coconut_match_set_name_elems = _coconut_match_temp_3[0]  #88 (line in Coconut source)
                        if not _coconut_match_kwargs:  #88 (line in Coconut source)
                            _coconut_match_check_0 = True  #88 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_3 is None:  #88 (line in Coconut source)
                        _coconut_match_check_0 = None  #88 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_2, Array, 'Array', 1, ())  #88 (line in Coconut source)
            if _coconut_match_check_0:  #88 (line in Coconut source)
                key = _coconut_match_set_name_key  #88 (line in Coconut source)
                elems = _coconut_match_set_name_elems  #88 (line in Coconut source)

                return [*flatten((renderPair(f"{key}.{i}", v) for i, v in enumerate(elems))),]  #89 (line in Coconut source)

        if not _coconut_match_check_0:  #91 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("key" not in _coconut_match_kwargs):  #91 (line in Coconut source)
                _coconut_match_set_name_key = _coconut_match_args[0]  #91 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[1]  #91 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_4, String if TYPE_CHECKING or _coconut_type(String) is _coconut_type else _coconut_checkable(String)):  #91 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_fields(_coconut_match_temp_4, String, 'String', 1)  # type: _coconut_matched_fields  #91 (line in Coconut source)
                    if _coconut_match_temp_5 is not None:  #91 (line in Coconut source)
                        _coconut_match_set_name_text = _coconut_match_temp_5[0]  #91 (line in Coconut source)
                        if not _coconut_match_kwargs:  #91 (line in Coconut source)
                            _coconut_match_check_0 = True  #91 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_5 is None:  #91 (line in Coconut source)
                        _coconut_match_check_0 = None  #91 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_4, String, 'String', 1, ())  #91 (line in Coconut source)
            if _coconut_match_check_0:  #91 (line in Coconut source)
                key = _coconut_match_set_name_key  #91 (line in Coconut source)
                text = _coconut_match_set_name_text  #91 (line in Coconut source)

                return [f"{key}:{text}",]  #91 (line in Coconut source)

        if not _coconut_match_check_0:  #92 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("key" not in _coconut_match_kwargs):  #92 (line in Coconut source)
                _coconut_match_set_name_key = _coconut_match_args[0]  #92 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[1]  #92 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_6, Number if TYPE_CHECKING or _coconut_type(Number) is _coconut_type else _coconut_checkable(Number)):  #92 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_fields(_coconut_match_temp_6, Number, 'Number', 1)  # type: _coconut_matched_fields  #92 (line in Coconut source)
                    if _coconut_match_temp_7 is not None:  #92 (line in Coconut source)
                        _coconut_match_set_name_n = _coconut_match_temp_7[0]  #92 (line in Coconut source)
                        if not _coconut_match_kwargs:  #92 (line in Coconut source)
                            _coconut_match_check_0 = True  #92 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_7 is None:  #92 (line in Coconut source)
                        _coconut_match_check_0 = None  #92 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_6, Number, 'Number', 1, ())  #92 (line in Coconut source)
            if _coconut_match_check_0:  #92 (line in Coconut source)
                key = _coconut_match_set_name_key  #92 (line in Coconut source)
                n = _coconut_match_set_name_n  #92 (line in Coconut source)

                return [f"{key}:{_format_number(n)}",]  #92 (line in Coconut source)

        if not _coconut_match_check_0:  #93 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("key" not in _coconut_match_kwargs):  #93 (line in Coconut source)
                _coconut_match_set_name_key = _coconut_match_args[0]  #93 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[1]  #93 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_8, Bool if TYPE_CHECKING or _coconut_type(Bool) is _coconut_type else _coconut_checkable(Bool)):  #93 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_fields(_coconut_match_temp_8, Bool, 'Bool', 1)  # type: _coconut_matched_fields  #93 (line in Coconut source)
                    if _coconut_match_temp_9 is not None:  #93 (line in Coconut source)
                        _coconut_match_set_name_b = _coconut_match_temp_9[0]  #93 (line in Coconut source)
                        if not _coconut_match_kwargs:  #93 (line in Coconut source)
                            _coconut_match_check_0 = True  #93 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_9 is None:  #93 (line in Coconut source)
                        _coconut_match_check_0 = None  #93 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_8, Bool, 'Bool', 1, ())  #93 (line in Coconut source)
            if _coconut_match_check_0:  #93 (line in Coconut source)
                key = _coconut_match_set_name_key  #93 (line in Coconut source)
                b = _coconut_match_set_name_b  #93 (line in Coconut source)

                return [f"{key}:{b}",]  #93 (line in Coconut source)

        if not _coconut_match_check_0:  #94 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("key" not in _coconut_match_kwargs):  #94 (line in Coconut source)
                _coconut_match_set_name_key = _coconut_match_args[0]  #94 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[1]  #94 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_10, Null if TYPE_CHECKING or _coconut_type(Null) is _coconut_type else _coconut_checkable(Null)):  #94 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut_match_fields(_coconut_match_temp_10, Null, 'Null', 0)  # type: _coconut_matched_fields  #94 (line in Coconut source)
                    if _coconut_match_temp_11 is not None:  #94 (line in Coconut source)
                        if not _coconut_match_kwargs:  #94 (line in Coconut source)
                            _coconut_match_check_0 = True  #94 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_11 is None:  #94 (line in Coconut source)
                        _coconut_match_check_0 = None  #94 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_10, Null, 'Null', 0, ())  #94 (line in Coconut source)
            if _coconut_match_check_0:  #94 (line in Coconut source)
                key = _coconut_match_set_name_key  #94 (line in Coconut source)

                return [f"{key}:null",]  #94 (line in Coconut source)



        if not _coconut_match_check_0:  #79 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def renderPair', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #79 (line in Coconut source)




def getKeys(verb: Verbosity, payload: T.Any) -> T.List[str]:  #97 (line in Coconut source)
    """
    getKeys :: LogItem s => Verbosity -> s -> [Builder]
    """  #100 (line in Coconut source)
    return [*flatten(starmap(renderPair, payloadObject(verb, payload).items())),]  #101 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getKeys)  #97 (line in Coconut source)


if TYPE_CHECKING:  #104 (line in Coconut source)
    def colorBySeverity(colored: bool, severity: Severity, msg: str) -> str:  #104 (line in Coconut source)
        """
    colorBySeverity :: Bool -> Severity -> Text -> Text
    -- red for errors (and what's worse than one), and yellow for warnings
    """  #104 (line in Coconut source)

        _coconut_case_fields_6 = _coconut_match_fields(None, WarningS, 'WarningS', 0)  # type: _coconut_matched_fields  #110 (line in Coconut source)
        _coconut_case_instance_1 = _coconut.instance_of(WarningS, _coconut.typing.cast(WarningS, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #110 (line in Coconut source)
        if _coconut.isinstance(colored, _coconut.bool) and colored is True and _coconut.is_instance(severity, _coconut_case_instance_1):  #110 (line in Coconut source)
            return f"\x1b[33m{msg}\x1b[0m"  #110 (line in Coconut source)
        if _coconut.isinstance(colored, _coconut.bool) and colored is True and _coconut.bool():  #112 (line in Coconut source)
            return (f"\x1b[31m{msg}\x1b[0m")  #112 (line in Coconut source)
        return msg  #114 (line in Coconut source)


else:  #104 (line in Coconut source)
    @_coconut_match_params('2 colored, severity, msg', {"colored": 'bool', "severity": 'Severity', "msg": 'str', "return": 'str'})  #104 (line in Coconut source)
    def colorBySeverity(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #104 (line in Coconut source)
        """
    colorBySeverity :: Bool -> Severity -> Text -> Text
    -- red for errors (and what's worse than one), and yellow for warnings
    """  #104 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #104 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #104 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #104 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #104 (line in Coconut source)
        if not _coconut_match_check_1:  #110 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #110 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("msg" in _coconut_match_kwargs)):  #110 (line in Coconut source)
                if _coconut_match_args[0] is True:  #110 (line in Coconut source)
                    _coconut_match_temp_12 = _coconut_match_args[1]  #110 (line in Coconut source)
                    _coconut_match_temp_13 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("msg")  #110 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_12, WarningS if TYPE_CHECKING or _coconut_type(WarningS) is _coconut_type else _coconut_checkable(WarningS)):  #110 (line in Coconut source)
                        _coconut_match_temp_14 = _coconut_match_fields(_coconut_match_temp_12, WarningS, 'WarningS', 0)  # type: _coconut_matched_fields  #110 (line in Coconut source)
                        _coconut_match_set_name_msg = _coconut_match_temp_13  #110 (line in Coconut source)
                        if _coconut_match_temp_14 is not None:  #110 (line in Coconut source)
                            if not _coconut_match_kwargs:  #110 (line in Coconut source)
                                _coconut_match_check_1 = True  #110 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_14 is None:  #110 (line in Coconut source)
                            _coconut_match_check_1 = None  #110 (line in Coconut source)
                            _coconut_match_left_out_1 = (_coconut_match_temp_12, WarningS, 'WarningS', 0, ())  #110 (line in Coconut source)
            if _coconut_match_check_1:  #110 (line in Coconut source)
                msg = _coconut_match_set_name_msg  #110 (line in Coconut source)

                return f"\x1b[33m{msg}\x1b[0m"  #110 (line in Coconut source)

        if not _coconut_match_check_1:  #111 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #111 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("msg" in _coconut_match_kwargs)):  #111 (line in Coconut source)
                if (_coconut_match_args[0] is True) and ((isinstance)(_coconut_match_args[1], (ErrorS, CriticalS, AlertS, EmergencyS))):  #111 (line in Coconut source)
                    _coconut_match_temp_15 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("msg")  #111 (line in Coconut source)
                    _coconut_match_set_name_msg = _coconut_match_temp_15  #111 (line in Coconut source)
                    if not _coconut_match_kwargs:  #111 (line in Coconut source)
                        _coconut_match_check_1 = True  #111 (line in Coconut source)
            if _coconut_match_check_1:  #111 (line in Coconut source)
                msg = _coconut_match_set_name_msg  #111 (line in Coconut source)

                return (f"\x1b[31m{msg}\x1b[0m")  #112 (line in Coconut source)

        if not _coconut_match_check_1:  #114 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #114 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("msg" in _coconut_match_kwargs)):  #114 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("msg")  #114 (line in Coconut source)
                _coconut_match_set_name_msg = _coconut_match_temp_16  #114 (line in Coconut source)
                if not _coconut_match_kwargs:  #114 (line in Coconut source)
                    _coconut_match_check_1 = True  #114 (line in Coconut source)
            if _coconut_match_check_1:  #114 (line in Coconut source)
                msg = _coconut_match_set_name_msg  #114 (line in Coconut source)

                return msg  #114 (line in Coconut source)



        if not _coconut_match_check_1:  #104 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def colorBySeverity', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_1 is None and _coconut_match_left_out_1)  #104 (line in Coconut source)




def bracketFormat(colored: bool, verb: Verbosity, item: Item[T.Any]) -> str:  #117 (line in Coconut source)
    """
    bracketFormat :: LogItem a => ItemFormatter a
    -- [2016-05-11 21:01:15][MyApp][Info][myhost.example.com][PID 1724][ThreadId 1154][main:Helpers.Logging Helpers/Logging.hs:32:7] Started
    """  #121 (line in Coconut source)
    _coconut_where_severity_0 = item.itemSeverity  #123 (line in Coconut source)
    _coconut_where_parts_0 = [  #124 (line in Coconut source)
        formatAsLogTime(item.itemTime),  #125 (line in Coconut source)
        "".join(intercalateNs(item.itemNamespace)),  #126 (line in Coconut source)
        colorBySeverity(colored, _coconut_where_severity_0, renderSeverity(_coconut_where_severity_0)),  #127 (line in Coconut source)
        item.itemHost,  #128 (line in Coconut source)
        f"PID {show(item.itemProcess)}",  #129 (line in Coconut source)
        f"ThreadId {item.itemThread}",  #130 (line in Coconut source)
        *getKeys(verb, item.itemPayload),  #131 (line in Coconut source)
        *maybe([], lambda loc: [locationToString(loc),], item.itemLoc)]  #132 (line in Coconut source)


    return "".join(map(brackets, _coconut_where_parts_0)) + " " + item.itemMessage  #122 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(bracketFormat)  #117 (line in Coconut source)


formatItem = bracketFormat  #136 (line in Coconut source)


@_coconut_tco  #139 (line in Coconut source)
def jsonFormat(colored: bool, verb: Verbosity, item: Item[T.Any]) -> str:  #139 (line in Coconut source)
    """
    jsonFormat :: LogItem a => ItemFormatter a
    -- everything about a message, as an object
    """  #143 (line in Coconut source)
    return _coconut_tail_call_of((colorBySeverity))(colored, item.itemSeverity,  #144 (line in Coconut source)
        ((encode)(  #146 (line in Coconut source)
        itemJson(verb, item)))  #145 (line in Coconut source)
        .decode())  #147 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(jsonFormat)  #139 (line in Coconut source)


@do  #152 (line in Coconut source)
@_coconut_lazy_annotated  #153 (line in Coconut source)
async def mkHandleScribeWithFormatter(  #153 (line in Coconut source)
    formatter: ItemFormatter,  #154 (line in Coconut source)
    colors: ColorStrategy,  #155 (line in Coconut source)
    handle: T.Any,  #156 (line in Coconut source)
    permit: PermitFunc,  #157 (line in Coconut source)
    verb: Verbosity  #158 (line in Coconut source)
    ) -> IO[Scribe]:  #159 (line in Coconut source)
    """
    mkHandleScribeWithFormatter :: (forall a. LogItem a => ItemFormatter a) -> ColorStrategy -> Handle -> PermitFunc -> Verbosity -> IO Scribe
    -- mkHandleScribe, for messages in some other format, such as jsonFormat
    """  #163 (line in Coconut source)
    await hSetBuffering(handle, LineBuffering())  #164 (line in Coconut source)
    colored = await _colored(colors, handle)  #165 (line in Coconut source)
    lock = await newMVar(())  #166 (line in Coconut source)
    return pure(Scribe(  #167 (line in Coconut source)
        lambda item: withMVar(lock, lambda _: hPutStrLn(handle, formatter(colored, verb, item))),  #168 (line in Coconut source)
        hFlush(handle),  #169 (line in Coconut source)
        permit))  #170 (line in Coconut source)



if TYPE_CHECKING:  #174 (line in Coconut source)
    @_coconut_tco  #174 (line in Coconut source)
    def _colored(colors: ColorStrategy, handle: T.Any) -> IO[bool]:  #174 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_1() -> None:  #174 (line in Coconut source)
            if _coconut.isinstance(colors, ColorLog) or _coconut.isinstance(colors, ColorIfTerminal):  #174 (line in Coconut source)
                pass  #174 (line in Coconut source)
            else:  #174 (line in Coconut source)
                _coconut.match_must_be_total(colors)  #174 (line in Coconut source)
        if _coconut.isinstance(colors, ColorLog):  #176 (line in Coconut source)
            colored = colors.colored  #176 (line in Coconut source)
            return IO.__pure__(colored)  #176 (line in Coconut source)
        if _coconut.isinstance(colors, ColorIfTerminal):  #177 (line in Coconut source)
            return hIsTerminalDevice(handle)  #177 (line in Coconut source)


        raise _coconut.NotImplementedError  #174 (line in Coconut source)
else:  #174 (line in Coconut source)
    @_coconut_tco  #174 (line in Coconut source)
    @_coconut_match_params('1 colors, handle', {"colors": 'ColorStrategy', "handle": 'T.Any', "return": 'IO[bool]'})  #174 (line in Coconut source)
    def _colored(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #174 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #174 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #174 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #174 (line in Coconut source)
        if not _coconut_match_check_2:  #176 (line in Coconut source)
            if _coconut_match_args_len == 2:  #176 (line in Coconut source)
                _coconut_match_temp_17 = _coconut_match_args[0]  #176 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_17, ColorLog):  #176 (line in Coconut source)
                    _coconut_match_temp_18 = _coconut_match_temp_17 if _coconut_type(_coconut_match_temp_17) is ColorLog and _coconut.len(_coconut_match_temp_17) == 1 else _coconut_match_data_fields(_coconut_match_temp_17, ColorLog, 'ColorLog', 1)  #176 (line in Coconut source)
                    if _coconut_match_temp_18 is not None:  #176 (line in Coconut source)
                        _coconut_match_set_name_colored = _coconut_match_temp_18[0]  #176 (line in Coconut source)
                        if not _coconut_match_kwargs:  #176 (line in Coconut source)
                            _coconut_match_check_2 = True  #176 (line in Coconut source)
            if _coconut_match_check_2:  #176 (line in Coconut source)
                colored = _coconut_match_set_name_colored  #176 (line in Coconut source)

                return _coconut_tail_call_of(IO.__pure__)(colored)  #176 (line in Coconut source)

        if not _coconut_match_check_2:  #177 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("handle" in _coconut_match_kwargs)):  #177 (line in Coconut source)
                _coconut_match_temp_19 = _coconut_match_args[0]  #177 (line in Coconut source)
                _coconut_match_temp_20 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("handle")  #177 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_19, ColorIfTerminal):  #177 (line in Coconut source)
                    _coconut_match_temp_21 = _coconut_match_temp_19 if _coconut_type(_coconut_match_temp_19) is ColorIfTerminal and _coconut.len(_coconut_match_temp_19) == 0 else _coconut_match_data_fields(_coconut_match_temp_19, ColorIfTerminal, 'ColorIfTerminal', 0)  #177 (line in Coconut source)
                    _coconut_match_set_name_handle = _coconut_match_temp_20  #177 (line in Coconut source)
                    if _coconut_match_temp_21 is not None:  #177 (line in Coconut source)
                        if not _coconut_match_kwargs:  #177 (line in Coconut source)
                            _coconut_match_check_2 = True  #177 (line in Coconut source)
            if _coconut_match_check_2:  #177 (line in Coconut source)
                handle = _coconut_match_set_name_handle  #177 (line in Coconut source)

                return _coconut_tail_call_of(hIsTerminalDevice)(handle)  #177 (line in Coconut source)



        if _coconut_match_check_2 is False:  #174 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _colored', _coconut_match_args, _coconut_match_kwargs)  #174 (line in Coconut source)




@_coconut_tco  #180 (line in Coconut source)
def mkHandleScribe(  #180 (line in Coconut source)
    colors: ColorStrategy,  #181 (line in Coconut source)
    handle: T.Any,  #182 (line in Coconut source)
    permit: PermitFunc,  #183 (line in Coconut source)
    verb: Verbosity  #184 (line in Coconut source)
    ) -> IO[Scribe]:  #185 (line in Coconut source)
    """
    mkHandleScribe :: ColorStrategy -> Handle -> PermitFunc -> Verbosity -> IO Scribe
    -- a scribe that writes to a handle, which it doesn't close
    """  #189 (line in Coconut source)
    return _coconut_tail_call_of(mkHandleScribeWithFormatter)(bracketFormat, colors, handle, permit, verb)  #190 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mkHandleScribe)  #180 (line in Coconut source)


@do  #193 (line in Coconut source)
@_coconut_lazy_annotated  #194 (line in Coconut source)
async def mkFileScribe(path: str, permit: PermitFunc, verb: Verbosity) -> IO[Scribe]:  #194 (line in Coconut source)
    """
    mkFileScribe :: FilePath -> PermitFunc -> Verbosity -> IO Scribe
    -- a scribe that adds to a file, and closes it at the end
    """  #198 (line in Coconut source)
    handle = await openFile(path, AppendMode())  #199 (line in Coconut source)
    scribe = await mkHandleScribe(ColorLog(False), handle, permit, verb)  #200 (line in Coconut source)
    return pure(scribe._replace(  #201 (line in Coconut source)
        scribeFinalizer=(finally_)(scribe.scribeFinalizer, hClose(handle))))  #202 (line in Coconut source)



@_coconut_tco  #206 (line in Coconut source)
def ioLogEnv(permit: PermitFunc, verb: Verbosity) -> IO[LogEnv]:  #206 (line in Coconut source)
    """
    ioLogEnv :: PermitFunc -> Verbosity -> IO LogEnv
    -- for trying things out, one that only logs to stdout
    """  #210 (line in Coconut source)
    return _coconut_tail_call_of((bind))(initLogEnv("io", "io"),  #211 (line in Coconut source)
        (lambda env: (bind)(mkHandleScribe(ColorIfTerminal(), stdout, permit, verb),  #212 (line in Coconut source)
            (lambda scribe: registerScribe("stdout", scribe, defaultScribeSettings, env)))))  #213 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(ioLogEnv)  #206 (line in Coconut source)


__all__ = [  #218 (line in Coconut source)
    "formatItem",  #219 (line in Coconut source)
    "mkHandleScribeWithFormatter",  #220 (line in Coconut source)
    "mkFileScribe",  #221 (line in Coconut source)
    "ItemFormatter",  #222 (line in Coconut source)
    "ColorStrategy",  #223 (line in Coconut source)
    "ColorLog",  #224 (line in Coconut source)
    "ColorIfTerminal",  #225 (line in Coconut source)
    "brackets",  #226 (line in Coconut source)
    "renderPair",  #227 (line in Coconut source)
    "getKeys",  #228 (line in Coconut source)
    "colorBySeverity",  #229 (line in Coconut source)
    "bracketFormat",  #230 (line in Coconut source)
    "jsonFormat",  #231 (line in Coconut source)
    "mkHandleScribe",  #232 (line in Coconut source)
    "ioLogEnv"]  #233 (line in Coconut source)
