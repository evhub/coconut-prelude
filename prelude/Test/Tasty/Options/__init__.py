#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x9f388bef

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../../../prelude-source/Test/Tasty/Options/__init__.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Test.Tasty.Options: options that tests and ingredients can have, which are
set on the command line, in the environment, or for part of a test tree.

An option is a type that has IsOption as a base class:

    data Retries(getRetries: int) from IsOption:
        __optionName__ = "retries"
        __optionHelp__ = "How many times to retry a test"

        @staticmethod
        def __defaultValue__() = Retries(0)

        @staticmethod
        def __parseValue__(text) = safeRead(int, text) |> fmap$(Retries)

Python can't tell which option a caller wants from its type, so lookupOption
takes it: lookupOption(Retries, options).getRetries.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev75', '39', True)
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



if TYPE_CHECKING:  #21 (line in Coconut source)
    import typing as T  #21 (line in Coconut source)
else:  #21 (line in Coconut source)
    try:  #21 (line in Coconut source)
        T = _coconut.typing  #21 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #21 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #21 (line in Coconut source)

from prelude.base.classes import mappend  #23 (line in Coconut source)
from prelude.base.types import Maybe  #24 (line in Coconut source)
from prelude.base.types import Just  #24 (line in Coconut source)
from prelude.base.types import nothing  #24 (line in Coconut source)
from prelude.base.types import maybe  #24 (line in Coconut source)
from prelude.Text.Read import readMaybe  #25 (line in Coconut source)
from prelude.Options.Applicative import Mod  #26 (line in Coconut source)
from prelude.Options.Applicative import Parser  #26 (line in Coconut source)
from prelude.Options.Applicative import ReadM  #26 (line in Coconut source)
from prelude.Options.Applicative import flag_  #26 (line in Coconut source)
from prelude.Options.Applicative import help  #26 (line in Coconut source)
from prelude.Options.Applicative import idm  #26 (line in Coconut source)
from prelude.Options.Applicative import long  #26 (line in Coconut source)
from prelude.Options.Applicative import option  #26 (line in Coconut source)
from prelude.Options.Applicative import readerError  #26 (line in Coconut source)
from prelude.Options.Applicative import short  #26 (line in Coconut source)
from prelude.Options.Applicative import str_  #26 (line in Coconut source)
from prelude.typevars import TypeForm  #39 (line in Coconut source)


class IsOption():  #42 (line in Coconut source)
    """
    class Typeable v => IsOption v where
        defaultValue :: v
        parseValue :: String -> Maybe v
        optionName :: Tagged v String
        optionHelp :: Tagged v String
        showDefaultValue :: v -> Maybe String
        optionCLParser :: Parser v
    -- a base class for options. The methods are __defaultValue__,
    --  __parseValue__, and so on; __optionName__ and __optionHelp__ are
    --  strings, and the last two methods can be left out
    """  #54 (line in Coconut source)
    __optionName__: str  #55 (line in Coconut source)
    __optionHelp__: str  #56 (line in Coconut source)

    @staticmethod  #58 (line in Coconut source)
    def __defaultValue__() -> T.Any:  #59 (line in Coconut source)
        raise NotImplementedError("an option needs a __defaultValue__")  #60 (line in Coconut source)


    @staticmethod  #62 (line in Coconut source)
    def __parseValue__(text: str) -> Maybe[T.Any]:  #63 (line in Coconut source)
        raise NotImplementedError("an option needs a __parseValue__")  #64 (line in Coconut source)


    @staticmethod  #66 (line in Coconut source)
    def __showDefaultValue__(x: T.Any) -> Maybe[str]:  #67 (line in Coconut source)
        return nothing  #67 (line in Coconut source)


    @classmethod  #69 (line in Coconut source)
    @_coconut_tco  #70 (line in Coconut source)
    def __optionCLParser__(cls) -> Parser[T.Any]:  #70 (line in Coconut source)
        return _coconut_tail_call_of(mkOptionCLParser)(cls)  #70 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #70 (line in Coconut source)

if TYPE_CHECKING:  #73 (line in Coconut source)
    OptionType = _coconut.TypeAliasType("OptionType", 'type[IsOption]')  # type: _coconut.typing.TypeAlias  #73 (line in Coconut source)
else:  #73 (line in Coconut source)
    OptionType = _coconut_type_alias('OptionType', 'type[IsOption]', _coconut.globals())  #73 (line in Coconut source)



def _option_type(x: IsOption) -> OptionType:  #76 (line in Coconut source)
    """The type of an option's value, which is the union if it's in one."""  #77 (line in Coconut source)
    return next((c for c in type(x).__mro__ if "__union_variants__" in vars(c)), type(x))  #78 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_option_type)  #76 (line in Coconut source)


class OptionSet(_coconut.NamedTuple("OptionSet", [("options", 'T.Mapping[OptionType, IsOption]')])):  #81 (line in Coconut source)
    """
    newtype OptionSet
    -- a value for each of some options; a Monoid, in which the second value
    --  of an option wins
    """  #86 (line in Coconut source)

    __slots__ = ()  #81 (line in Coconut source)
    _coconut_is_data = True  #81 (line in Coconut source)
    __match_args__ = ('options',)  #81 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #81 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #81 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #81 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #81 (line in Coconut source)
    def __eq__(self, other):  #81 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #81 (line in Coconut source)
    def __hash__(self):  #81 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #81 (line in Coconut source)
    if not TYPE_CHECKING:  #81 (line in Coconut source)
        options: T.Mapping[OptionType, IsOption]  #81 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #81 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #81 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #81 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #81 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #81 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (options,) = _coconut.data_field_getters(1)  #81 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #81 (line in Coconut source)
    def __new__(cls, options: T.Mapping[OptionType, IsOption]={}):  #81 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (options,))  #81 (line in Coconut source)
    if not TYPE_CHECKING:  #81 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0]}  #81 (line in Coconut source)
        _field_defaults = {"options": __new__.__defaults__[0]}  #81 (line in Coconut source)

    def __mappend__(self, other: OptionSet) -> OptionSet:  #88 (line in Coconut source)
        return OptionSet(  #88 (line in Coconut source)
            {**self.options, **other.options})  #89 (line in Coconut source)


    @staticmethod  #92 (line in Coconut source)
    def __mempty__() -> OptionSet:  #93 (line in Coconut source)
        return OptionSet()  #93 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('options',))  #93 (line in Coconut source)

@_coconut_tco  #96 (line in Coconut source)
def setOption(x: IsOption, options: OptionSet) -> OptionSet:  #96 (line in Coconut source)
    """
    setOption :: IsOption v => v -> OptionSet -> OptionSet
    """  #99 (line in Coconut source)
    return _coconut_tail_call_of((mappend))(options, singleOption(x))  #100 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setOption)  #96 (line in Coconut source)


def singleOption(x: IsOption) -> OptionSet:  #103 (line in Coconut source)
    """
    singleOption :: IsOption v => v -> OptionSet
    """  #106 (line in Coconut source)
    return OptionSet({_option_type(x): x})  #107 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(singleOption)  #103 (line in Coconut source)


if TYPE_CHECKING:  #110 (line in Coconut source)
    _coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #110 (line in Coconut source)
    @_coconut_tco  #110 (line in Coconut source)
    def lookupOption(tp: TypeForm[_coconut_typevar_A_0], options: OptionSet) -> _coconut_typevar_A_0:  #110 (line in Coconut source)
        """
    lookupOption :: forall v . IsOption v => OptionSet -> v
    -- the option's default value if it isn't set
    """  #110 (line in Coconut source)

        if _coconut.isinstance(options, OptionSet):  # type: ignore  #116 (line in Coconut source)
            _coconut_case_options_0 = options.options  # type: ignore  #116 (line in Coconut source)
            if tp in _coconut_case_options_0:  # type: ignore  #116 (line in Coconut source)
                return _coconut_case_options_0[tp]  # type: ignore  #116 (line in Coconut source)
        return tp.__defaultValue__()  # type: ignore  #117 (line in Coconut source)


else:  #110 (line in Coconut source)
    @_coconut_tco  #110 (line in Coconut source)
    @_coconut_match_params('2 tp, options', {"options": 'OptionSet'})  #110 (line in Coconut source)
    def lookupOption(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #110 (line in Coconut source)
        """
    lookupOption :: forall v . IsOption v => OptionSet -> v
    -- the option's default value if it isn't set
    """  #110 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #110 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #110 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #110 (line in Coconut source)
        if not _coconut_match_check_0:  # type: ignore  #116 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("tp" not in _coconut_match_kwargs):  # type: ignore  #116 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_args[0]  # type: ignore  #116 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[1]  # type: ignore  #116 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, OptionSet):  # type: ignore  #116 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_temp_0 if _coconut_type(_coconut_match_temp_0) is OptionSet and _coconut.len(_coconut_match_temp_0) == 1 else _coconut_match_data_fields(_coconut_match_temp_0, OptionSet, 'OptionSet', 1)  # type: ignore  #116 (line in Coconut source)
                    if _coconut_match_temp_1 is not None:  # type: ignore  #116 (line in Coconut source)
                        _coconut_match_set_name_options = _coconut_match_temp_1[0]  # type: ignore  #116 (line in Coconut source)
                        if not _coconut_match_kwargs:  # type: ignore  #116 (line in Coconut source)
                            _coconut_match_check_0 = True  # type: ignore  #116 (line in Coconut source)
            if _coconut_match_check_0:  # type: ignore  #116 (line in Coconut source)
                tp = _coconut_match_set_name_tp  # type: ignore  #116 (line in Coconut source)
                options = _coconut_match_set_name_options  # type: ignore  #116 (line in Coconut source)
                if tp in options:  # type: ignore  #116 (line in Coconut source)

                    return options[tp]  # type: ignore  #116 (line in Coconut source)
                else:  # type: ignore  #116 (line in Coconut source)
                    _coconut_match_check_0 = False  # type: ignore  #116 (line in Coconut source)

        if not _coconut_match_check_0:  # type: ignore  #117 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("tp" not in _coconut_match_kwargs):  # type: ignore  #117 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_args[0]  # type: ignore  #117 (line in Coconut source)
                if not _coconut_match_kwargs:  # type: ignore  #117 (line in Coconut source)
                    _coconut_match_check_0 = True  # type: ignore  #117 (line in Coconut source)
            if _coconut_match_check_0:  # type: ignore  #117 (line in Coconut source)
                tp = _coconut_match_set_name_tp  # type: ignore  #117 (line in Coconut source)

                return _coconut_tail_call_of(tp.__defaultValue__)()  # type: ignore  #117 (line in Coconut source)



        if _coconut_match_check_0 is False:  #110 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def lookupOption[A]', _coconut_match_args, _coconut_match_kwargs)  #110 (line in Coconut source)




_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #120 (line in Coconut source)

@_coconut_tco  #127 (line in Coconut source)
def changeOption(  #120 (line in Coconut source)
    tp: TypeForm[_coconut_typevar_A_1],  #121 (line in Coconut source)
    func: _coconut.typing.Callable[[_coconut_typevar_A_1], IsOption],  #122 (line in Coconut source)
    options: OptionSet  #123 (line in Coconut source)
    ) -> OptionSet:  #124 (line in Coconut source)
    """
    changeOption :: forall v . IsOption v => (v -> v) -> OptionSet -> OptionSet
    """  #127 (line in Coconut source)
    return _coconut_tail_call_of(setOption)(func(lookupOption(tp, options)), options)  #128 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(changeOption)  #120 (line in Coconut source)


class Option(_coconut.NamedTuple("Option", [("optionType", 'T.Any')])):  #131 (line in Coconut source)
    """
    data OptionDescription where Option :: IsOption v => Proxy v -> OptionDescription
    -- an option that something has, such as Option(Timeout)
    """  #135 (line in Coconut source)


    __slots__ = ()  #131 (line in Coconut source)
    _coconut_is_data = True  #131 (line in Coconut source)
    __match_args__ = ('optionType',)  #131 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #131 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #131 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #131 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #131 (line in Coconut source)
    def __eq__(self, other):  #131 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #131 (line in Coconut source)
    def __hash__(self):  #131 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #131 (line in Coconut source)
    if not TYPE_CHECKING:  #131 (line in Coconut source)
        optionType: T.Any  #131 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #131 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #131 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #131 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #131 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #131 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (optionType,) = _coconut.data_field_getters(1)  #131 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #131 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('optionType',))  #131 (line in Coconut source)

if TYPE_CHECKING:  #138 (line in Coconut source)
    OptionDescription = _coconut.TypeAliasType("OptionDescription", 'Option')  # type: _coconut.typing.TypeAlias  #138 (line in Coconut source)
else:  #138 (line in Coconut source)
    OptionDescription = _coconut_type_alias('OptionDescription', 'Option', _coconut.globals())  #138 (line in Coconut source)



def uniqueOptionDescriptions(descriptions: _coconut.typing.Iterable[Option]) -> T.List[Option]:  #141 (line in Coconut source)
    """
    uniqueOptionDescriptions :: [OptionDescription] -> [OptionDescription]
    """  #144 (line in Coconut source)
    return list(dict.fromkeys(descriptions))  #145 (line in Coconut source)


# Parsers for the command line:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(uniqueOptionDescriptions)  #141 (line in Coconut source)


@_coconut_tco  #151 (line in Coconut source)
def _names(tp: OptionType) -> Mod:  #151 (line in Coconut source)
    return _coconut_tail_call_of((mappend))(long(tp.__optionName__), help(  #151 (line in Coconut source)
        tp.__optionHelp__))  #152 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_names)  #151 (line in Coconut source)


@_coconut_tco  #156 (line in Coconut source)
def flagCLParser(letter: Maybe[str], x: IsOption) -> Parser[T.Any]:  #156 (line in Coconut source)
    """
    flagCLParser :: forall v . IsOption v => Maybe Char -> v -> Parser v
    -- a flag (with a short name, maybe) that sets the option to x
    """  #160 (line in Coconut source)
    return _coconut_tail_call_of(mkFlagCLParser)(maybe(idm, short, letter), x)  #161 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(flagCLParser)  #156 (line in Coconut source)


@_coconut_tco  #164 (line in Coconut source)
def mkFlagCLParser(mod: Mod, x: IsOption) -> Parser[T.Any]:  #164 (line in Coconut source)
    """
    mkFlagCLParser :: forall v . IsOption v => Mod FlagFields v -> v -> Parser v
    """  #167 (line in Coconut source)
    return _coconut_tail_call_of(flag_)(x, (mappend)(_names(_option_type(x)), mod))  #168 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mkFlagCLParser)  #164 (line in Coconut source)


@_coconut_tco  #171 (line in Coconut source)
def mkOptionCLParser(tp: T.Any, mod: Mod=idm) -> Parser[T.Any]:  #171 (line in Coconut source)
    """
    mkOptionCLParser :: forall v . IsOption v => Mod OptionFields v -> Parser v
    -- an option whose argument is read with __parseValue__
    """  #175 (line in Coconut source)
    return _coconut_tail_call_of(option)(_reader(tp), (mappend)(_names(tp), mod))  #176 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mkOptionCLParser)  #171 (line in Coconut source)


@_coconut_tco  #179 (line in Coconut source)
def _reader(tp: OptionType) -> ReadM[T.Any]:  #179 (line in Coconut source)
    return _coconut_tail_call_of(str_.__bind__)(lambda text: maybe(  #180 (line in Coconut source)
        readerError(f"Could not parse: {text} is not a valid {tp.__optionName__}"),  #181 (line in Coconut source)
        ReadM.__pure__,  #182 (line in Coconut source)
        tp.__parseValue__(text)))  #183 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_reader)  #179 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #187 (line in Coconut source)

@_coconut_tco  #190 (line in Coconut source)
def safeRead(tp: TypeForm[_coconut_typevar_A_2], text: str) -> Maybe[_coconut_typevar_A_2]:  #187 (line in Coconut source)
    """
    safeRead :: Read a => String -> Maybe a
    """  #190 (line in Coconut source)
    return _coconut_tail_call_of(readMaybe)(text, tp)  #191 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(safeRead)  #187 (line in Coconut source)


@_coconut_tco  #194 (line in Coconut source)
def safeReadBool(text: str) -> Maybe[bool]:  #194 (line in Coconut source)
    """
    safeReadBool :: String -> Maybe Bool
    -- true or false, in any case
    """  #198 (line in Coconut source)
    if text.lower() in ("true", "false"):  #199 (line in Coconut source)
        return _coconut_tail_call_of(Just)(text.lower() == "true")  #199 (line in Coconut source)
    return nothing  #199 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(safeReadBool)  #194 (line in Coconut source)


__all__ = [  #202 (line in Coconut source)
    "IsOption",  #203 (line in Coconut source)
    "OptionType",  #204 (line in Coconut source)
    "OptionDescription",  #205 (line in Coconut source)
    "OptionSet",  #206 (line in Coconut source)
    "setOption",  #207 (line in Coconut source)
    "singleOption",  #208 (line in Coconut source)
    "lookupOption",  #209 (line in Coconut source)
    "changeOption",  #210 (line in Coconut source)
    "Option",  #211 (line in Coconut source)
    "uniqueOptionDescriptions",  #212 (line in Coconut source)
    "flagCLParser",  #213 (line in Coconut source)
    "mkFlagCLParser",  #214 (line in Coconut source)
    "mkOptionCLParser",  #215 (line in Coconut source)
    "safeRead",  #216 (line in Coconut source)
    "safeReadBool"]  #217 (line in Coconut source)
