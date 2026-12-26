#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x208f9ec

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../prelude-source/Data/Audio.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.Audio (the HCodecs package): sounds as arrays of samples.

The type of a sound's samples is one of Data.Int's and Data.Word's, or
Double (which Float is too), and is given first, as in convert(Int16, samples).
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev75', '39', True)
    _coconut_cached__coconut__ = _coconut_sys.modules.get('__coconut__')
    _coconut_file_dir = _coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.abspath(__file__)))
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
            _coconut_module_name = ".".join((__name__ if "__path__" in globals() else __name__.rpartition(".")[0]).split(".")[:-1])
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



import array as _array  #8 (line in Coconut source)
if TYPE_CHECKING:  #9 (line in Coconut source)
    import typing as T  #9 (line in Coconut source)
else:  #9 (line in Coconut source)
    try:  #9 (line in Coconut source)
        T = _coconut.typing  #9 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #9 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #9 (line in Coconut source)

from prelude.base.num import Double  #11 (line in Coconut source)
from prelude.Data.Int import Int8  #12 (line in Coconut source)
from prelude.Data.Int import Int16  #12 (line in Coconut source)
from prelude.Data.Int import Int32  #12 (line in Coconut source)
from prelude.Data.Int import Int64  #12 (line in Coconut source)
from prelude.Data.Word import Word8  #13 (line in Coconut source)
from prelude.Data.Word import Word16  #13 (line in Coconut source)
from prelude.Data.Word import Word32  #13 (line in Coconut source)
from prelude.Data.Word import Word64  #13 (line in Coconut source)


#: type Sample = Double, from -1 to 1
if TYPE_CHECKING:  #17 (line in Coconut source)
    Sample = _coconut.TypeAliasType("Sample", 'float')  # type: _coconut.typing.TypeAlias  #17 (line in Coconut source)
else:  #17 (line in Coconut source)
    Sample = _coconut_type_alias('Sample', 'float', _coconut.globals())  #17 (line in Coconut source)


#: type SampleData a = UArray Int a, which is Python's kind of array
if TYPE_CHECKING:  #20 (line in Coconut source)
    SampleData = _coconut.TypeAliasType("SampleData", '_array.array[T.Any]')  # type: _coconut.typing.TypeAlias  #20 (line in Coconut source)
else:  #20 (line in Coconut source)
    SampleData = _coconut_type_alias('SampleData', '_array.array[T.Any]', _coconut.globals())  #20 (line in Coconut source)



class Audio(_coconut.NamedTuple("Audio", [("sampleRate", 'int'), ("channelNumber", 'int'), ("sampleData", 'SampleData')])):  #23 (line in Coconut source)
    """
    data Audio a = Audio { sampleRate :: Int, channelNumber :: Int, sampleData :: SampleData a }
    -- the samples of its channels take turns
    """  #27 (line in Coconut source)
    __slots__ = ()  #23 (line in Coconut source)
    _coconut_is_data = True  #23 (line in Coconut source)
    __match_args__ = ('sampleRate', 'channelNumber', 'sampleData')  #23 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #23 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #23 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #23 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #23 (line in Coconut source)
    def __eq__(self, other):  #23 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #23 (line in Coconut source)
    if not TYPE_CHECKING:  #23 (line in Coconut source)
        sampleRate: int  #23 (line in Coconut source)
        channelNumber: int  #23 (line in Coconut source)
        sampleData: SampleData  #23 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #23 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #23 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #23 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #23 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #23 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (sampleRate, channelNumber, sampleData,) = _coconut.data_field_getters(3)  #23 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #23 (line in Coconut source)
    __hash__ = None  # type: ignore  #28 (line in Coconut source)

    def __showsPrec__(self, _: int) -> _coconut.typing.Callable[[str], str]:  #30 (line in Coconut source)
        return (_coconut_left_section(_coconut.operator.add, "Sample Rate: " + str(self.sampleRate)  #31 (line in Coconut source)
            + "\nChannel Number: " + str(self.channelNumber)  #32 (line in Coconut source)
            + f"\nSample Data Array Bounds: (0,{len(self.sampleData) - 1})"))  #33 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('sampleRate', 'channelNumber', 'sampleData'))  #31 (line in Coconut source)

class _coconut_union_SampleMode(_coconut.union_base):  #37 (line in Coconut source)
    """
    data SampleMode = NoLoop | ContLoop | PressLoop
    """  #40 (line in Coconut source)
    __slots__ = ()  #37 (line in Coconut source)
    if TYPE_CHECKING:  #37 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[NoLoop], _coconut.typing.Type[ContLoop], _coconut.typing.Type[PressLoop]], ...]]'  #37 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_SampleMode]]'  #37 (line in Coconut source)
    else:  #37 (line in Coconut source)
        _coconut_union_variants = ('NoLoop', 'ContLoop', 'PressLoop')  #37 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_SampleMode = _coconut.class_named(_coconut_py_str('SampleMode'))(_coconut_union_SampleMode)  #37 (line in Coconut source)
class NoLoop(_coconut_union_SampleMode, _coconut.collections.namedtuple("NoLoop", ()), _coconut.union_variant):  #41 (line in Coconut source)
    __slots__ = ()  #41 (line in Coconut source)
    _coconut_is_data = True  #41 (line in Coconut source)
    __match_args__ = ()  #41 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #41 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #41 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #41 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #41 (line in Coconut source)
    def __eq__(self, other):  #41 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #41 (line in Coconut source)
    def __hash__(self):  #41 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #41 (line in Coconut source)
    if not TYPE_CHECKING:  #41 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #41 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #41 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #41 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #41 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #41 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #41 (line in Coconut source)

class ContLoop(_coconut_union_SampleMode, _coconut.collections.namedtuple("ContLoop", ()), _coconut.union_variant):  #42 (line in Coconut source)
    __slots__ = ()  #42 (line in Coconut source)
    _coconut_is_data = True  #42 (line in Coconut source)
    __match_args__ = ()  #42 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #42 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #42 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #42 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #42 (line in Coconut source)
    def __eq__(self, other):  #42 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #42 (line in Coconut source)
    def __hash__(self):  #42 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #42 (line in Coconut source)
    if not TYPE_CHECKING:  #42 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #42 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #42 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #42 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #42 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #42 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #42 (line in Coconut source)

class PressLoop(_coconut_union_SampleMode, _coconut.collections.namedtuple("PressLoop", ()), _coconut.union_variant):  #43 (line in Coconut source)
    __slots__ = ()  #43 (line in Coconut source)
    _coconut_is_data = True  #43 (line in Coconut source)
    __match_args__ = ()  #43 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #43 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #43 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #43 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #43 (line in Coconut source)
    def __eq__(self, other):  #43 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #43 (line in Coconut source)
    def __hash__(self):  #43 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #43 (line in Coconut source)
    if not TYPE_CHECKING:  #43 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #43 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #43 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #43 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #43 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #43 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #43 (line in Coconut source)



# what each type is in an array, how many bits it has, and whether it can be negative
if TYPE_CHECKING:  #37 (line in Coconut source)
    SampleMode = NoLoop | ContLoop | PressLoop  #37 (line in Coconut source)
else:  #37 (line in Coconut source)
    _coconut_union_SampleMode.__union_variants__ = (NoLoop, ContLoop, PressLoop)  #37 (line in Coconut source)
    _coconut_union_SampleMode.__union__ = _coconut_union_SampleMode  #37 (line in Coconut source)
    SampleMode = _coconut_union_SampleMode  #37 (line in Coconut source)

_ints: T.Dict[T.Any, (_coconut.typing.Tuple[str, int, bool])] = {  #47 (line in Coconut source)
    Int8: ("b", 8, True),  #48 (line in Coconut source)
    Int16: ("h", 16, True),  #49 (line in Coconut source)
    Int32: ("i", 32, True),  #50 (line in Coconut source)
    Int64: ("q", 64, True),  #51 (line in Coconut source)
    Word8: ("B", 8, False),  #52 (line in Coconut source)
    Word16: ("H", 16, False),  #53 (line in Coconut source)
    Word32: ("I", 32, False),  #54 (line in Coconut source)
    Word64: ("Q", 64, False)}  #55 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #47 (line in Coconut source)
_code_ints: T.Dict[str, (_coconut.typing.Tuple[int, bool])] = {  #57 (line in Coconut source)
    code: (bits, signed) for code, bits, signed in _ints.values()}  #58 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #57 (line in Coconut source)


if TYPE_CHECKING:  #62 (line in Coconut source)
    def _code(kind: T.Any) -> str:  #62 (line in Coconut source)
        """What a type is in an array."""  #62 (line in Coconut source)

        _coconut_case_kind_0 = kind  #65 (line in Coconut source)
        if _coconut_case_kind_0 in _ints:  #65 (line in Coconut source)
            return _ints[_coconut_case_kind_0][0]  #65 (line in Coconut source)
        return "d"  #66 (line in Coconut source)


else:  #62 (line in Coconut source)
    @_coconut_match_params('0 kind', {"kind": 'T.Any', "return": 'str'})  #62 (line in Coconut source)
    def _code(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #62 (line in Coconut source)
        """What a type is in an array."""  #62 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #62 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #62 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #62 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #62 (line in Coconut source)
        if not _coconut_match_check_0:  #65 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #65 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("kind" in _coconut_match_kwargs)):  #65 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("kind")  #65 (line in Coconut source)
                _coconut_match_set_name_kind = _coconut_match_temp_0  #65 (line in Coconut source)
                if not _coconut_match_kwargs:  #65 (line in Coconut source)
                    _coconut_match_check_0 = True  #65 (line in Coconut source)
            if _coconut_match_check_0:  #65 (line in Coconut source)
                kind = _coconut_match_set_name_kind  #65 (line in Coconut source)
                if kind in _ints:  #65 (line in Coconut source)

                    return _ints[kind][0]  #65 (line in Coconut source)
                else:  #65 (line in Coconut source)
                    _coconut_match_check_0 = False  #65 (line in Coconut source)

        if not _coconut_match_check_0:  #66 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #66 (line in Coconut source)
            if _coconut_match_args_len == 1:  #66 (line in Coconut source)
                if not _coconut_match_kwargs:  #66 (line in Coconut source)
                    _coconut_match_check_0 = True  #66 (line in Coconut source)
            if _coconut_match_check_0:  #66 (line in Coconut source)

                return "d"  #66 (line in Coconut source)



        if _coconut_match_check_0 is False:  #62 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _code', _coconut_match_args, _coconut_match_kwargs)  #62 (line in Coconut source)




@_coconut_tco  #69 (line in Coconut source)
def _samples_to(code: str, xs: _coconut.typing.Iterable[float]) -> SampleData:  #69 (line in Coconut source)
    """Samples as numbers of a type, the nearest that there is if they're too loud."""  #70 (line in Coconut source)
    if code not in _code_ints:  #71 (line in Coconut source)
        return _coconut_tail_call_of(_array.array)(code, xs)  #72 (line in Coconut source)
    bits, signed = _code_ints[code]  #73 (line in Coconut source)
    half = 1 << (bits - 1)  #74 (line in Coconut source)
    low, high = (-half, half - 1) if signed else (0, 2 * half - 1)  #75 (line in Coconut source)
    offset = 0.0 if signed else 1.0  #76 (line in Coconut source)
    return _coconut_tail_call_of(_array.array)(  #77 (line in Coconut source)
        code, [min(max(round((x + offset) * half), low), high) for x in xs])  #78 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_samples_to)  #69 (line in Coconut source)


def _samples_from(samples: SampleData) -> _coconut.typing.Sequence[float]:  #82 (line in Coconut source)
    if samples.typecode not in _code_ints:  #83 (line in Coconut source)
        return samples  #84 (line in Coconut source)
    bits, signed = _code_ints[samples.typecode]  #85 (line in Coconut source)
    half = float(1 << (bits - 1))  #86 (line in Coconut source)
    offset = 0.0 if signed else 1.0  #87 (line in Coconut source)
    return [x / half - offset for x in samples]  #88 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_samples_from)  #82 (line in Coconut source)


@_coconut_tco  #91 (line in Coconut source)
def fromSample(kind: T.Any, x: Sample) -> T.Any:  #91 (line in Coconut source)
    """
    fromSample :: Audible a => Sample -> a
    -- (samples past 1 and -1 stay at the ends, where Haskell's wrap around)
    """  #95 (line in Coconut source)
    return _coconut_tail_call_of(kind)(_samples_to(_code(kind), [x,])[0])  #96 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromSample)  #91 (line in Coconut source)


def toSample(x: T.Any) -> Sample:  #99 (line in Coconut source)
    """
    toSample :: Audible a => a -> Sample
    """  #102 (line in Coconut source)
    return _samples_from(_array.array(_code(type(x)), [x,]))[0]  #103 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toSample)  #99 (line in Coconut source)


@_coconut_tco  #106 (line in Coconut source)
def sampleArray(kind: T.Any, xs: _coconut.typing.Iterable[T.Any]) -> SampleData:  #106 (line in Coconut source)
    """
    An array of samples from numbers of that type.
    """  #109 (line in Coconut source)
    return _coconut_tail_call_of(_array.array)(_code(kind), xs)  #110 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sampleArray)  #106 (line in Coconut source)


def sampleNumber(samples: SampleData) -> int:  #113 (line in Coconut source)
    """
    sampleNumber :: SampleData a -> Int
    """  #116 (line in Coconut source)
    return len(samples)  #117 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sampleNumber)  #113 (line in Coconut source)


def sampleType(samples: SampleData) -> T.Any:  #120 (line in Coconut source)
    """
    sampleType :: SampleData a -> a
    -- (the type itself)
    """  #124 (line in Coconut source)
    return next(iter((kind for kind in _ints if _code(kind) == samples.typecode)), Double)  #125 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sampleType)  #120 (line in Coconut source)


@_coconut_tco  #128 (line in Coconut source)
def convert(kind: T.Any, samples: SampleData) -> SampleData:  #128 (line in Coconut source)
    """
    convert :: (Audible a, Audible b) => SampleData a -> SampleData b
    """  #131 (line in Coconut source)
    return _coconut_tail_call_of(_samples_to)(_code(kind), _samples_from(samples))  #132 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(convert)  #128 (line in Coconut source)


__all__ = [  #135 (line in Coconut source)
    "Sample",  #136 (line in Coconut source)
    "SampleData",  #137 (line in Coconut source)
    "Audio",  #138 (line in Coconut source)
    "SampleMode",  #139 (line in Coconut source)
    "NoLoop",  #140 (line in Coconut source)
    "ContLoop",  #141 (line in Coconut source)
    "PressLoop",  #142 (line in Coconut source)
    "fromSample",  #143 (line in Coconut source)
    "toSample",  #144 (line in Coconut source)
    "sampleArray",  #145 (line in Coconut source)
    "sampleNumber",  #146 (line in Coconut source)
    "sampleType",  #147 (line in Coconut source)
    "convert"]  #148 (line in Coconut source)
