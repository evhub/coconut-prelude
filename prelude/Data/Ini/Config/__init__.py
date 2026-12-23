#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x23a769f8

# Compiled with Coconut version 3.4.0-post_dev36
# This file was compiled from ../../../../prelude-source/Data/Ini/Config/__init__.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.Ini.Config: reading INI files (the config-ini package).

    @do
    async def network() -> SectionParser[(str; int)]:
        host = await field("host")
        port = await fieldDefOf("port", number(int), 80)
        return pure((host, port))

    parseIniFile("[NETWORK]\\nhost = example.com\\n", section("network", network())) == Right(("example.com", 80))

A line that starts with # or ; is a comment, and = or : is after a name, whose
case doesn't matter. To also write them, see Data.Ini.Config.Bidir.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev36', '39', True)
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



if TYPE_CHECKING:  #16 (line in Coconut source)
    import typing as T  #16 (line in Coconut source)
else:  #16 (line in Coconut source)
    try:  #16 (line in Coconut source)
        T = _coconut.typing  #16 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #16 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #16 (line in Coconut source)

from prelude.base.classes import Monadic  #18 (line in Coconut source)
from prelude.base.types import Either  #19 (line in Coconut source)
from prelude.base.types import Just  #19 (line in Coconut source)
from prelude.base.types import Left  #19 (line in Coconut source)
from prelude.base.types import Maybe  #19 (line in Coconut source)
from prelude.base.types import Right  #19 (line in Coconut source)
from prelude.base.types import maybe  #19 (line in Coconut source)
from prelude.base.types import nothing  #19 (line in Coconut source)
from prelude.Data.Ini.Config.Raw import IniSection  #20 (line in Coconut source)
from prelude.Data.Ini.Config.Raw import IniValue  #20 (line in Coconut source)
from prelude.Data.Ini.Config.Raw import RawIni  #20 (line in Coconut source)
from prelude.Data.Ini.Config.Raw import lookupSection  #20 (line in Coconut source)
from prelude.Data.Ini.Config.Raw import lookupValue  #20 (line in Coconut source)
from prelude.Data.Ini.Config.Raw import parseRawIni  #20 (line in Coconut source)
from prelude.Text.Read import readMaybe  #21 (line in Coconut source)
from prelude.util import unalias  #22 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #25 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #29 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #31 (line in Coconut source)
_coconut_typevar_B_2 = _coconut.typing.TypeVar("_coconut_typevar_B_2", infer_variance=True)  #33 (line in Coconut source)
_coconut_typevar_B_3 = _coconut.typing.TypeVar("_coconut_typevar_B_3", infer_variance=True)  #39 (line in Coconut source)
if TYPE_CHECKING:  #25 (line in Coconut source)
    class _coconut_data_fields_IniParser(_coconut.typing.Tuple['_coconut.typing.Callable[[RawIni], Either[str, _coconut_typevar_A_0]]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #25 (line in Coconut source)
        __match_args__ = ('run',)  #25 (line in Coconut source)
        def __new__(cls, run: '_coconut.typing.Callable[[RawIni], Either[str, _coconut_typevar_A_0]]'):  #25 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #25 (line in Coconut source)
        @_coconut.property  #25 (line in Coconut source)
        def run(self) -> '_coconut.typing.Callable[[RawIni], Either[str, _coconut_typevar_A_0]]':  #25 (line in Coconut source)
            raise _coconut.NotImplementedError()  #25 (line in Coconut source)
else:  #25 (line in Coconut source)
    class _coconut_data_fields_IniParser(_coconut.typing.NamedTuple("IniParser", [("run", '_coconut.typing.Callable[[RawIni], Either[str, _coconut_typevar_A_0]]')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #25 (line in Coconut source)
        __slots__ = ()  #25 (line in Coconut source)
class IniParser(_coconut_data_fields_IniParser[_coconut_typevar_A_0], Monadic[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_A_0]):  #25 (line in Coconut source)
    """newtype IniParser a; instance Alternative, Monad IniParser -- reads a file's sections"""  #26 (line in Coconut source)

    __slots__ = ()  #25 (line in Coconut source)
    _coconut_is_data = True  #25 (line in Coconut source)
    __match_args__ = ('run',)  #25 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #25 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #25 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #25 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #25 (line in Coconut source)
    def __eq__(self, other):  #25 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #25 (line in Coconut source)
    def __hash__(self):  #25 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #25 (line in Coconut source)
    if not TYPE_CHECKING:  #25 (line in Coconut source)
        run: _coconut.typing.Callable[[RawIni], Either[str, _coconut_typevar_A_0]]  #25 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #25 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #25 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #25 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #25 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (run,) = _coconut.data_field_getters(1)  #25 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #25 (line in Coconut source)

    @staticmethod  #28 (line in Coconut source)
    def __pure__(x: _coconut_typevar_B_0) -> IniParser[_coconut_typevar_B_0]:  #29 (line in Coconut source)
        return IniParser(const(Right(x)))  #29 (line in Coconut source)


    def __fmap__(self, func: _coconut.typing.Callable[[_coconut_typevar_A_0], _coconut_typevar_B_1]) -> IniParser[_coconut_typevar_B_1]:  #31 (line in Coconut source)
        return IniParser(lambda raw: self.run(raw).__fmap__(func))  #31 (line in Coconut source)


    def __bind__(self, func: _coconut.typing.Callable[[_coconut_typevar_A_0], IniParser[_coconut_typevar_B_2]]) -> IniParser[_coconut_typevar_B_2]:  #33 (line in Coconut source)
        return IniParser(lambda raw: self.run(raw).__bind__(lambda x: func(x).run(raw)))  #34 (line in Coconut source)


    @staticmethod  #36 (line in Coconut source)
    def __empty__() -> IniParser[T.Any]:  #37 (line in Coconut source)
        return IniParser(const(Left("")))  #37 (line in Coconut source)


    def __alt__(self, other: IniParser[_coconut_typevar_B_3]) -> IniParser[_coconut.typing.Union[_coconut_typevar_A_0, _coconut_typevar_B_3]]:  #39 (line in Coconut source)
        return IniParser(  #39 (line in Coconut source)
            lambda raw: _first(self.run(raw), other.run, raw))  #40 (line in Coconut source)


    @staticmethod  #43 (line in Coconut source)
    def __fail__(message: str) -> IniParser[T.Any]:  #44 (line in Coconut source)
        return IniParser(const(Left(message)))  #44 (line in Coconut source)


    def __repr__(self) -> str:  #46 (line in Coconut source)
        return "<IniParser>"  #46 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('run',))  #46 (line in Coconut source)

_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #49 (line in Coconut source)
_coconut_typevar_B_4 = _coconut.typing.TypeVar("_coconut_typevar_B_4", infer_variance=True)  #53 (line in Coconut source)
_coconut_typevar_B_5 = _coconut.typing.TypeVar("_coconut_typevar_B_5", infer_variance=True)  #55 (line in Coconut source)
_coconut_typevar_B_6 = _coconut.typing.TypeVar("_coconut_typevar_B_6", infer_variance=True)  #57 (line in Coconut source)
_coconut_typevar_B_7 = _coconut.typing.TypeVar("_coconut_typevar_B_7", infer_variance=True)  #63 (line in Coconut source)
if TYPE_CHECKING:  #49 (line in Coconut source)
    class _coconut_data_fields_SectionParser(_coconut.typing.Tuple['_coconut.typing.Callable[[IniSection], Either[str, _coconut_typevar_A_1]]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_1]):  #49 (line in Coconut source)
        __match_args__ = ('run',)  #49 (line in Coconut source)
        def __new__(cls, run: '_coconut.typing.Callable[[IniSection], Either[str, _coconut_typevar_A_1]]'):  #49 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #49 (line in Coconut source)
        @_coconut.property  #49 (line in Coconut source)
        def run(self) -> '_coconut.typing.Callable[[IniSection], Either[str, _coconut_typevar_A_1]]':  #49 (line in Coconut source)
            raise _coconut.NotImplementedError()  #49 (line in Coconut source)
else:  #49 (line in Coconut source)
    class _coconut_data_fields_SectionParser(_coconut.typing.NamedTuple("SectionParser", [("run", '_coconut.typing.Callable[[IniSection], Either[str, _coconut_typevar_A_1]]')]), _coconut.typing.Generic[_coconut_typevar_A_1]):  #49 (line in Coconut source)
        __slots__ = ()  #49 (line in Coconut source)
class SectionParser(_coconut_data_fields_SectionParser[_coconut_typevar_A_1], Monadic[_coconut_typevar_A_1], _coconut.typing.Generic[_coconut_typevar_A_1]):  #49 (line in Coconut source)
    """newtype SectionParser a; instance Alternative, Monad SectionParser -- reads a section's fields"""  #50 (line in Coconut source)

    __slots__ = ()  #49 (line in Coconut source)
    _coconut_is_data = True  #49 (line in Coconut source)
    __match_args__ = ('run',)  #49 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #49 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #49 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #49 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #49 (line in Coconut source)
    def __eq__(self, other):  #49 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #49 (line in Coconut source)
    def __hash__(self):  #49 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #49 (line in Coconut source)
    if not TYPE_CHECKING:  #49 (line in Coconut source)
        run: _coconut.typing.Callable[[IniSection], Either[str, _coconut_typevar_A_1]]  #49 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #49 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #49 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #49 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #49 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (run,) = _coconut.data_field_getters(1)  #49 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #49 (line in Coconut source)

    @staticmethod  #52 (line in Coconut source)
    def __pure__(x: _coconut_typevar_B_4) -> SectionParser[_coconut_typevar_B_4]:  #53 (line in Coconut source)
        return SectionParser(const(Right(x)))  #53 (line in Coconut source)


    def __fmap__(self, func: _coconut.typing.Callable[[_coconut_typevar_A_1], _coconut_typevar_B_5]) -> SectionParser[_coconut_typevar_B_5]:  #55 (line in Coconut source)
        return SectionParser(lambda part: self.run(part).__fmap__(func))  #55 (line in Coconut source)


    def __bind__(self, func: _coconut.typing.Callable[[_coconut_typevar_A_1], SectionParser[_coconut_typevar_B_6]]) -> SectionParser[_coconut_typevar_B_6]:  #57 (line in Coconut source)
        return SectionParser(lambda part: self.run(part).__bind__(lambda x: func(x).run(part)))  #58 (line in Coconut source)


    @staticmethod  #60 (line in Coconut source)
    def __empty__() -> SectionParser[T.Any]:  #61 (line in Coconut source)
        return SectionParser(const(Left("")))  #61 (line in Coconut source)


    def __alt__(self, other: SectionParser[_coconut_typevar_B_7]) -> SectionParser[_coconut.typing.Union[_coconut_typevar_A_1, _coconut_typevar_B_7]]:  #63 (line in Coconut source)
        return SectionParser(lambda part: _first(self.run(part), other.run, part))  #64 (line in Coconut source)


    @staticmethod  #66 (line in Coconut source)
    def __fail__(message: str) -> SectionParser[T.Any]:  #67 (line in Coconut source)
        return SectionParser(const(Left(message)))  #67 (line in Coconut source)


    def __repr__(self) -> str:  #69 (line in Coconut source)
        return "<SectionParser>"  #69 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('run',))  #69 (line in Coconut source)

@_coconut_tco  #72 (line in Coconut source)
def _first(found: Either[str, T.Any], other: _coconut.typing.Callable[[T.Any], Either[str, T.Any]], source: T.Any) -> Either[str, T.Any]:  #72 (line in Coconut source)
    """The other, if the first failed; and both messages, if they both did."""  #73 (line in Coconut source)
    _coconut_case_match_to_0 = found  #74 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #75 (line in Coconut source)
    if TYPE_CHECKING:  #75 (line in Coconut source)
        _coconut_match_set_name_message = _coconut_sentinel  #75 (line in Coconut source)
        message = _coconut_sentinel  #75 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, Left):  #75 (line in Coconut source)
        _coconut_match_temp_0 = _coconut_match_fields(_coconut_case_match_to_0, Left, 'Left', 1)  # type: _coconut_matched_fields  #75 (line in Coconut source)
        if _coconut_match_temp_0 is not None:  #75 (line in Coconut source)
            _coconut_match_set_name_message = _coconut_match_temp_0[0]  #75 (line in Coconut source)
            _coconut_case_match_check_0 = True  #75 (line in Coconut source)
    if _coconut_case_match_check_0:  #75 (line in Coconut source)
        message = _coconut_match_set_name_message  #75 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #75 (line in Coconut source)
        _coconut_case_match_to_1 = other(source)  #75 (line in Coconut source)
        _coconut_case_match_check_1 = False  # type: _coconut.bool  #76 (line in Coconut source)
        if TYPE_CHECKING:  #76 (line in Coconut source)
            _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #76 (line in Coconut source)
            _coconut_match_set_name_second = _coconut_sentinel  #76 (line in Coconut source)
            second = _coconut_sentinel  #76 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, Left):  #76 (line in Coconut source)
            _coconut_match_temp_1 = _coconut_match_fields(_coconut_case_match_to_1, Left, 'Left', 1)  # type: _coconut_matched_fields  #76 (line in Coconut source)
            if _coconut_match_temp_1 is not None:  #76 (line in Coconut source)
                _coconut_match_set_name_second = _coconut_match_temp_1[0]  #76 (line in Coconut source)
                _coconut_case_match_check_1 = True  #76 (line in Coconut source)
        if _coconut_case_match_check_1:  #76 (line in Coconut source)
            second = _coconut_match_set_name_second  #76 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #76 (line in Coconut source)
            return _coconut_tail_call_of(Left)(message + second)  #76 (line in Coconut source)
        if TYPE_CHECKING:  #77 (line in Coconut source)
            success = _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #77 (line in Coconut source)
            try: assert not _coconut.isinstance(_coconut_case_match_to_1, _coconut.unhandled_data_type(Left, 1)[0] or Left)  #77 (line in Coconut source)
            finally: pass  #77 (line in Coconut source)
        success = _coconut_case_match_to_1  #77 (line in Coconut source)
        return success  #77 (line in Coconut source)
    if TYPE_CHECKING:  #78 (line in Coconut source)
        try: assert not _coconut.isinstance(found, _coconut.unhandled_data_type(Left, 1)[0] or Left)  #78 (line in Coconut source)
        finally: pass  #78 (line in Coconut source)
    return found  #78 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_first)  #72 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #81 (line in Coconut source)

@_coconut_tco  #81 (line in Coconut source)
def parseIniFile(text: str, parser: IniParser[_coconut_typevar_A_2]) -> Either[str, _coconut_typevar_A_2]:  #81 (line in Coconut source)
    """parseIniFile :: Text -> IniParser a -> Either String a"""  #82 (line in Coconut source)
    return _coconut_tail_call_of(parseRawIni(text).__bind__)(parser.run)  #83 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseIniFile)  #81 (line in Coconut source)


def _quoted(text: str) -> str:  #86 (line in Coconut source)
    return '"' + text.replace("\\", "\\\\").replace('"', '\\"') + '"'  #86 (line in Coconut source)


# Sections:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_quoted)  #86 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #92 (line in Coconut source)

@_coconut_tco  #92 (line in Coconut source)
def section(name: str, parser: SectionParser[_coconut_typevar_A_3]) -> IniParser[_coconut_typevar_A_3]:  #92 (line in Coconut source)
    """section :: Text -> SectionParser a -> IniParser a -- the first with this name; there has to be one"""  #93 (line in Coconut source)
    return _coconut_tail_call_of(sectionMb(name, parser).__bind__)(_coconut_partial(maybe,  #94 (line in Coconut source)
        IniParser.__fail__(f"No top-level section named {_quoted(name)}"), IniParser.__pure__))  #95 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(section)  #92 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #99 (line in Coconut source)

def sections(name: str, parser: SectionParser[_coconut_typevar_A_4]) -> IniParser[T.List[_coconut_typevar_A_4]]:  #99 (line in Coconut source)
    """sections :: Text -> SectionParser a -> IniParser (Seq a) -- all of those with this name"""  #100 (line in Coconut source)
    return IniParser(lambda raw: _all([parser.run(part) for part in lookupSection(name, raw)]))  #101 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sections)  #99 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #104 (line in Coconut source)
_coconut_typevar_B_8 = _coconut.typing.TypeVar("_coconut_typevar_B_8", infer_variance=True)  #104 (line in Coconut source)

def sectionOf(choose: _coconut.typing.Callable[[str], Maybe[_coconut_typevar_B_8]], parser: _coconut.typing.Callable[[_coconut_typevar_B_8], SectionParser[_coconut_typevar_A_5]]) -> IniParser[_coconut_typevar_A_5]:  #104 (line in Coconut source)
    """
    sectionOf :: (Text -> Maybe b) -> (b -> SectionParser a) -> IniParser a
    -- the first whose name this gives something for
    """  #108 (line in Coconut source)
    return IniParser(lambda raw: next(_matching(choose, parser, raw), Left("No matching top-level section")))  #109 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sectionOf)  #104 (line in Coconut source)


_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #112 (line in Coconut source)
_coconut_typevar_B_9 = _coconut.typing.TypeVar("_coconut_typevar_B_9", infer_variance=True)  #112 (line in Coconut source)

def sectionsOf(choose: _coconut.typing.Callable[[str], Maybe[_coconut_typevar_B_9]], parser: _coconut.typing.Callable[[_coconut_typevar_B_9], SectionParser[_coconut_typevar_A_6]]) -> IniParser[T.List[_coconut_typevar_A_6]]:  #112 (line in Coconut source)
    """sectionsOf :: (Text -> Maybe b) -> (b -> SectionParser a) -> IniParser (Seq a) -- all of them"""  #113 (line in Coconut source)
    return IniParser(lambda raw: _all(list(_matching(choose, parser, raw))))  #114 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sectionsOf)  #112 (line in Coconut source)


def _matching(  #117 (line in Coconut source)
    choose: _coconut.typing.Callable[[str], Maybe[T.Any]], parser: _coconut.typing.Callable[[T.Any], SectionParser[T.Any]], raw: RawIni  #118 (line in Coconut source)
    ) -> T.Iterator[Either[str, T.Any]]:  #119 (line in Coconut source)
    return (parser(found.x).run(part)  #120 (line in Coconut source)
        for name, part in raw.fromRawIni  #121 (line in Coconut source)
        for found in [choose(name.actualText),] if  #122 (line in Coconut source)
        (isinstance)(found, Just))  #123 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_matching)  #117 (line in Coconut source)


def _all(results: T.List[Either[str, T.Any]]) -> Either[str, T.List[T.Any]]:  #127 (line in Coconut source)
    return next((result for result in results if (isinstance)(result, Left)), Right([result.x for result in results]))  #128 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_all)  #127 (line in Coconut source)


_coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #131 (line in Coconut source)

def sectionMb(name: str, parser: SectionParser[_coconut_typevar_A_7]) -> IniParser[Maybe[_coconut_typevar_A_7]]:  #131 (line in Coconut source)
    """sectionMb :: Text -> SectionParser a -> IniParser (Maybe a)"""  #132 (line in Coconut source)
    @_coconut_tco  #133 (line in Coconut source)
    def _coconut_where_run_0(raw: RawIni) -> Either[str, Maybe[_coconut_typevar_A_7]]:  #134 (line in Coconut source)
        parts = list(lookupSection(name, raw))  #135 (line in Coconut source)
        if parts:  #136 (line in Coconut source)
            return _coconut_tail_call_of(parser.run(parts[0]).__fmap__)(Just)  #136 (line in Coconut source)
        return _coconut_tail_call_of(Right)(nothing)  #136 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_where_run_0, None, lambda: {"RawIni": lambda: RawIni, "Either": lambda: Either, "str": lambda: str, "Maybe": lambda: Maybe, "_coconut_typevar_A_7": lambda: _coconut_typevar_A_7})  #134 (line in Coconut source)


    return IniParser(_coconut_where_run_0)  #133 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(sectionMb)  #131 (line in Coconut source)


_coconut_typevar_A_8 = _coconut.typing.TypeVar("_coconut_typevar_A_8", infer_variance=True)  #139 (line in Coconut source)

@_coconut_tco  #139 (line in Coconut source)
def sectionDef(name: str, default: _coconut_typevar_A_8, parser: SectionParser[_coconut_typevar_A_8]) -> IniParser[_coconut_typevar_A_8]:  #139 (line in Coconut source)
    """sectionDef :: Text -> a -> SectionParser a -> IniParser a"""  #140 (line in Coconut source)
    return _coconut_tail_call_of(sectionMb(name, parser).__fmap__)(_coconut_partial(maybe, default, ident))  #141 (line in Coconut source)


# Fields:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sectionDef)  #139 (line in Coconut source)


@_coconut_tco  #147 (line in Coconut source)
def field(name: str) -> SectionParser[str]:  #147 (line in Coconut source)
    """field :: Text -> SectionParser Text -- without the spaces around it"""  #148 (line in Coconut source)
    return _coconut_tail_call_of(fieldOf)(name, Right)  #149 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(field)  #147 (line in Coconut source)


_coconut_typevar_A_9 = _coconut.typing.TypeVar("_coconut_typevar_A_9", infer_variance=True)  #152 (line in Coconut source)

def fieldOf(name: str, parse: _coconut.typing.Callable[[str], Either[str, _coconut_typevar_A_9]]) -> SectionParser[_coconut_typevar_A_9]:  #152 (line in Coconut source)
    """fieldOf :: Text -> (Text -> Either String a) -> SectionParser a"""  #153 (line in Coconut source)
    return SectionParser(lambda part: fieldMbOf(name, parse).run(part).__bind__(_coconut_partial(maybe,  #154 (line in Coconut source)
        Left(f"Missing field {_quoted(name)} in section {_quoted(part.isName)}"), Right)))  #155 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fieldOf)  #152 (line in Coconut source)


@_coconut_tco  #159 (line in Coconut source)
def fieldMb(name: str) -> SectionParser[Maybe[str]]:  #159 (line in Coconut source)
    """fieldMb :: Text -> SectionParser (Maybe Text)"""  #160 (line in Coconut source)
    return _coconut_tail_call_of(fieldMbOf)(name, Right)  #161 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fieldMb)  #159 (line in Coconut source)


_coconut_typevar_A_10 = _coconut.typing.TypeVar("_coconut_typevar_A_10", infer_variance=True)  #164 (line in Coconut source)

def fieldMbOf(name: str, parse: _coconut.typing.Callable[[str], Either[str, _coconut_typevar_A_10]]) -> SectionParser[Maybe[_coconut_typevar_A_10]]:  #164 (line in Coconut source)
    """fieldMbOf :: Text -> (Text -> Either String a) -> SectionParser (Maybe a)"""  #165 (line in Coconut source)
    return SectionParser(lambda part: next((  #166 (line in Coconut source)
        _located(part, value, parse(value.vValue.strip())) for value in lookupValue(name, part))  #167 (line in Coconut source)
        , Right(nothing)))  #168 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fieldMbOf)  #164 (line in Coconut source)


@_coconut_tco  #171 (line in Coconut source)
def _located(part: IniSection, value: IniValue, result: Either[str, T.Any]) -> Either[str, Maybe[T.Any]]:  #171 (line in Coconut source)
    _coconut_case_match_to_2 = result  #172 (line in Coconut source)
    _coconut_case_match_check_2 = False  # type: _coconut.bool  #173 (line in Coconut source)
    if TYPE_CHECKING:  #173 (line in Coconut source)
        _coconut_case_match_to_2_orig = _coconut_case_match_to_2  #173 (line in Coconut source)
        _coconut_match_set_name_message = _coconut_sentinel  #173 (line in Coconut source)
        message = _coconut_sentinel  #173 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_2, Left):  #173 (line in Coconut source)
        _coconut_match_temp_2 = _coconut_match_fields(_coconut_case_match_to_2, Left, 'Left', 1)  # type: _coconut_matched_fields  #173 (line in Coconut source)
        if _coconut_match_temp_2 is not None:  #173 (line in Coconut source)
            _coconut_match_set_name_message = _coconut_match_temp_2[0]  #173 (line in Coconut source)
            _coconut_case_match_check_2 = True  #173 (line in Coconut source)
    if _coconut_case_match_check_2:  #173 (line in Coconut source)
        message = _coconut_match_set_name_message  #173 (line in Coconut source)
    if _coconut_case_match_check_2 is True:  #173 (line in Coconut source)
        return _coconut_tail_call_of(Left)(f"Line {value.vLineNo}, in section {_quoted(part.isName)}: {message}")  #173 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #174 (line in Coconut source)
        if TYPE_CHECKING:  #174 (line in Coconut source)
            _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #174 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #174 (line in Coconut source)
            x = _coconut_sentinel  #174 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_2, Right):  #174 (line in Coconut source)
            _coconut_match_temp_3 = _coconut_match_fields(_coconut_case_match_to_2, Right, 'Right', 1)  # type: _coconut_matched_fields  #174 (line in Coconut source)
            if _coconut_match_temp_3 is not None:  #174 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_3[0]  #174 (line in Coconut source)
                _coconut_case_match_check_2 = True  #174 (line in Coconut source)
        if _coconut_case_match_check_2:  #174 (line in Coconut source)
            x = _coconut_match_set_name_x  #174 (line in Coconut source)
        if _coconut_case_match_check_2 is True:  #174 (line in Coconut source)
            return _coconut_tail_call_of(Right)(Just(x))  #174 (line in Coconut source)


    if _coconut_case_match_check_2 is False:  #172 (line in Coconut source)
        if TYPE_CHECKING:  #172 (line in Coconut source)
            _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #172 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_2, _coconut.unhandled_data_type(Left, 1)[0] or Left) or _coconut.isinstance(_coconut_case_match_to_2, _coconut.unhandled_data_type(Right, 1)[0] or Right):  #172 (line in Coconut source)
                _coconut.match_already_handled()  #172 (line in Coconut source)
            else:  #172 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_2)  #172 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_2)  #172 (line in Coconut source)

    raise _coconut_MatchError('match result:', _coconut_case_match_to_2)  #172 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_located)  #171 (line in Coconut source)


@_coconut_tco  #177 (line in Coconut source)
def fieldDef(name: str, default: str) -> SectionParser[str]:  #177 (line in Coconut source)
    """fieldDef :: Text -> Text -> SectionParser Text"""  #178 (line in Coconut source)
    return _coconut_tail_call_of(fieldDefOf)(name, Right, default)  #179 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fieldDef)  #177 (line in Coconut source)


_coconut_typevar_A_11 = _coconut.typing.TypeVar("_coconut_typevar_A_11", infer_variance=True)  #182 (line in Coconut source)

@_coconut_tco  #182 (line in Coconut source)
def fieldDefOf(name: str, parse: _coconut.typing.Callable[[str], Either[str, _coconut_typevar_A_11]], default: _coconut_typevar_A_11) -> SectionParser[_coconut_typevar_A_11]:  #182 (line in Coconut source)
    """fieldDefOf :: Text -> (Text -> Either String a) -> a -> SectionParser a"""  #183 (line in Coconut source)
    return _coconut_tail_call_of(fieldMbOf(name, parse).__fmap__)(_coconut_partial(maybe, default, ident))  #184 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fieldDefOf)  #182 (line in Coconut source)


@_coconut_tco  #187 (line in Coconut source)
def fieldFlag(name: str) -> SectionParser[bool]:  #187 (line in Coconut source)
    """fieldFlag :: Text -> SectionParser Bool"""  #188 (line in Coconut source)
    return _coconut_tail_call_of(fieldOf)(name, flag)  #189 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fieldFlag)  #187 (line in Coconut source)


@_coconut_tco  #192 (line in Coconut source)
def fieldFlagDef(name: str, default: bool) -> SectionParser[bool]:  #192 (line in Coconut source)
    """fieldFlagDef :: Text -> Bool -> SectionParser Bool"""  #193 (line in Coconut source)
    return _coconut_tail_call_of(fieldDefOf)(name, flag, default)  #194 (line in Coconut source)


# What fields can be:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fieldFlagDef)  #192 (line in Coconut source)


def readable(typ: T.Any) -> _coconut.typing.Callable[[str], Either[str, T.Any]]:  #200 (line in Coconut source)
    """readable :: (Read a, Typeable a) => Text -> Either String a -- readable(typ)(text), as read reads it"""  #201 (line in Coconut source)
    return lambda text: maybe(  #202 (line in Coconut source)
        Left(f"Unable to parse {_quoted(text)} as a value of type {getattr(unalias(typ), '__name__', typ)}"),  #203 (line in Coconut source)
        Right,  #204 (line in Coconut source)
        readMaybe(text, typ))  #205 (line in Coconut source)


#: number :: (Num a, Read a, Typeable a) => Text -> Either String a -- number(int), or number(float)
if not TYPE_CHECKING: _coconut_lazy_annotate_def(readable)  #200 (line in Coconut source)


number = readable  #210 (line in Coconut source)


@_coconut_tco  #213 (line in Coconut source)
def string(text: str) -> Either[str, str]:  #213 (line in Coconut source)
    """string :: IsString a => Text -> Either String a"""  #214 (line in Coconut source)
    return _coconut_tail_call_of(Right)(text)  #215 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(string)  #213 (line in Coconut source)


@_coconut_tco  #218 (line in Coconut source)
def flag(text: str) -> Either[str, bool]:  #218 (line in Coconut source)
    """flag :: Text -> Either String Bool -- true, yes, t, or y; or false, no, f, or n"""  #219 (line in Coconut source)
    _coconut_case_match_to_3 = text.lower()  #220 (line in Coconut source)
    _coconut_case_match_check_3 = False  # type: _coconut.bool  #221 (line in Coconut source)
    if TYPE_CHECKING:  #221 (line in Coconut source)
        _coconut_case_match_to_3_orig = _coconut_case_match_to_3  #221 (line in Coconut source)
    _coconut_case_match_check_3 = True  #221 (line in Coconut source)
    if _coconut_case_match_check_3:  #221 (line in Coconut source)
        _coconut_case_match_check_3 = False  #221 (line in Coconut source)
        if not _coconut_case_match_check_3:  #221 (line in Coconut source)
            if _coconut_case_match_to_3 == "true":  #221 (line in Coconut source)
                _coconut_case_match_check_3 = True  #221 (line in Coconut source)

        if not _coconut_case_match_check_3:  #221 (line in Coconut source)
            if _coconut_case_match_to_3 == "yes":  #221 (line in Coconut source)
                _coconut_case_match_check_3 = True  #221 (line in Coconut source)

        if not _coconut_case_match_check_3:  #221 (line in Coconut source)
            if _coconut_case_match_to_3 == "t":  #221 (line in Coconut source)
                _coconut_case_match_check_3 = True  #221 (line in Coconut source)

        if not _coconut_case_match_check_3:  #221 (line in Coconut source)
            if _coconut_case_match_to_3 == "y":  #221 (line in Coconut source)
                _coconut_case_match_check_3 = True  #221 (line in Coconut source)


    if _coconut_case_match_check_3 is True:  #221 (line in Coconut source)
        return _coconut_tail_call_of(Right)(True)  #221 (line in Coconut source)
    if _coconut_case_match_check_3 is False:  #222 (line in Coconut source)
        if TYPE_CHECKING:  #222 (line in Coconut source)
            _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #222 (line in Coconut source)
        _coconut_case_match_check_3 = True  #222 (line in Coconut source)
        if _coconut_case_match_check_3:  #222 (line in Coconut source)
            _coconut_case_match_check_3 = False  #222 (line in Coconut source)
            if not _coconut_case_match_check_3:  #222 (line in Coconut source)
                if _coconut_case_match_to_3 == "false":  #222 (line in Coconut source)
                    _coconut_case_match_check_3 = True  #222 (line in Coconut source)

            if not _coconut_case_match_check_3:  #222 (line in Coconut source)
                if _coconut_case_match_to_3 == "no":  #222 (line in Coconut source)
                    _coconut_case_match_check_3 = True  #222 (line in Coconut source)

            if not _coconut_case_match_check_3:  #222 (line in Coconut source)
                if _coconut_case_match_to_3 == "f":  #222 (line in Coconut source)
                    _coconut_case_match_check_3 = True  #222 (line in Coconut source)

            if not _coconut_case_match_check_3:  #222 (line in Coconut source)
                if _coconut_case_match_to_3 == "n":  #222 (line in Coconut source)
                    _coconut_case_match_check_3 = True  #222 (line in Coconut source)


        if _coconut_case_match_check_3 is True:  #222 (line in Coconut source)
            return _coconut_tail_call_of(Right)(False)  #222 (line in Coconut source)
    return _coconut_tail_call_of(Left)(f"Unable to parse {_quoted(text)} as a boolean")  #223 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(flag)  #218 (line in Coconut source)


_coconut_typevar_A_12 = _coconut.typing.TypeVar("_coconut_typevar_A_12", infer_variance=True)  #226 (line in Coconut source)

@_coconut_tco  #226 (line in Coconut source)
def listWithSeparator(separator: str, parse: _coconut.typing.Callable[[str], Either[str, _coconut_typevar_A_12]], text: str) -> Either[str, T.List[_coconut_typevar_A_12]]:  #226 (line in Coconut source)
    """listWithSeparator :: IsList l => Text -> (Text -> Either String (Item l)) -> Text -> Either String l"""  #227 (line in Coconut source)
    return _coconut_tail_call_of(_all)([parse(item.strip()) for item in text.split(separator)])  #228 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(listWithSeparator)  #226 (line in Coconut source)


__all__ = [  #231 (line in Coconut source)
    "IniParser",  #232 (line in Coconut source)
    "SectionParser",  #233 (line in Coconut source)
    "parseIniFile",  #234 (line in Coconut source)
    "section",  #235 (line in Coconut source)
    "sections",  #236 (line in Coconut source)
    "sectionOf",  #237 (line in Coconut source)
    "sectionsOf",  #238 (line in Coconut source)
    "sectionMb",  #239 (line in Coconut source)
    "sectionDef",  #240 (line in Coconut source)
    "field",  #241 (line in Coconut source)
    "fieldOf",  #242 (line in Coconut source)
    "fieldMb",  #243 (line in Coconut source)
    "fieldMbOf",  #244 (line in Coconut source)
    "fieldDef",  #245 (line in Coconut source)
    "fieldDefOf",  #246 (line in Coconut source)
    "fieldFlag",  #247 (line in Coconut source)
    "fieldFlagDef",  #248 (line in Coconut source)
    "readable",  #249 (line in Coconut source)
    "number",  #250 (line in Coconut source)
    "string",  #251 (line in Coconut source)
    "flag",  #252 (line in Coconut source)
    "listWithSeparator"]  #253 (line in Coconut source)
