#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xb42a73e3

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../../prelude-source/System/Console/Haskeline/Key.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
System.Console.Haskeline.Key: the keys that commands are bound to, and their
names in the preferences file.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev144', '39', True)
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

from prelude.base.deriving import deriving  #8 (line in Coconut source)
from prelude.base.deriving import Ord  #8 (line in Coconut source)
from prelude.base.types import Maybe  #9 (line in Coconut source)
from prelude.base.types import Just  #9 (line in Coconut source)
from prelude.base.types import Nothing  #9 (line in Coconut source)
from prelude.Text.Read import readMaybe  #10 (line in Coconut source)


@deriving(Ord)  #13 (line in Coconut source)
class Modifier(_coconut.NamedTuple("Modifier", [("hasControl", 'bool'), ("hasMeta", 'bool'), ("hasShift", 'bool')])):  #14 (line in Coconut source)
    """
    data Modifier = Modifier {hasControl, hasMeta, hasShift :: Bool} deriving (Eq, Ord, Show)
    """  #17 (line in Coconut source)

    __slots__ = ()  #14 (line in Coconut source)
    _coconut_is_data = True  #14 (line in Coconut source)
    __match_args__ = ('hasControl', 'hasMeta', 'hasShift')  #14 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #14 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #14 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #14 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #14 (line in Coconut source)
    def __eq__(self, other):  #14 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #14 (line in Coconut source)
    def __hash__(self):  #14 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #14 (line in Coconut source)
    if not TYPE_CHECKING:  #14 (line in Coconut source)
        hasControl: bool  #14 (line in Coconut source)
        hasMeta: bool  #14 (line in Coconut source)
        hasShift: bool  #14 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #14 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #14 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #14 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #14 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #14 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (hasControl, hasMeta, hasShift,) = _coconut.data_field_getters(3)  #14 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #14 (line in Coconut source)

    def __show__(self) -> str:  #19 (line in Coconut source)
        return "-".join([name for name, held in zip(("ctrl", "meta", "shift"), self) if held])  #20 (line in Coconut source)


    #: noModifier :: Modifier

    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('hasControl', 'hasMeta', 'hasShift'))  #20 (line in Coconut source)

noModifier = Modifier(False, False, False)  #24 (line in Coconut source)


@deriving(Ord)  #27 (line in Coconut source)
@_coconut.class_named(_coconut_py_str('BaseKey'))  #28 (line in Coconut source)
class _coconut_union_BaseKey(_coconut.union_base):  #28 (line in Coconut source)
    """
    data BaseKey = KeyChar Char | FunKey Int | LeftKey | RightKey | DownKey | UpKey
                 | KillLine | Home | End | PageDown | PageUp | Backspace | Delete
                 | SearchReverse | SearchForward deriving (Eq, Ord, Show)
    """  #33 (line in Coconut source)
    __slots__ = ()  #28 (line in Coconut source)
    if TYPE_CHECKING:  #28 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[KeyChar], _coconut.typing.Type[FunKey], _coconut.typing.Type[LeftKey], _coconut.typing.Type[RightKey], _coconut.typing.Type[DownKey], _coconut.typing.Type[UpKey], _coconut.typing.Type[KillLine], _coconut.typing.Type[Home], _coconut.typing.Type[End], _coconut.typing.Type[PageDown], _coconut.typing.Type[PageUp], _coconut.typing.Type[Backspace], _coconut.typing.Type[Delete], _coconut.typing.Type[SearchReverse], _coconut.typing.Type[SearchForward]], ...]]'  #28 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_BaseKey]]'  #28 (line in Coconut source)
    else:  #28 (line in Coconut source)
        _coconut_union_variants = ('KeyChar', 'FunKey', 'LeftKey', 'RightKey', 'DownKey', 'UpKey', 'KillLine', 'Home', 'End', 'PageDown', 'PageUp', 'Backspace', 'Delete', 'SearchReverse', 'SearchForward')  #28 (line in Coconut source)

    if TYPE_CHECKING:  #51 (line in Coconut source)
        @_coconut_tco  #51 (line in Coconut source)
        def __show__(self: BaseKey) -> str:  # pyright: ignore[reportGeneralTypeIssues]  #51 (line in Coconut source)

            if _coconut.isinstance(self, KeyChar) and self.char == "\n":  #53 (line in Coconut source)
                return "Return"  #53 (line in Coconut source)
            if _coconut.isinstance(self, KeyChar) and self.char == "\t":  #54 (line in Coconut source)
                return "Tab"  #54 (line in Coconut source)
            if _coconut.isinstance(self, KeyChar) and self.char == "\x1b":  #55 (line in Coconut source)
                return "Esc"  #55 (line in Coconut source)
            if _coconut.isinstance(self, KeyChar):  #56 (line in Coconut source)
                _coconut_case_c_0 = self.char  #56 (line in Coconut source)
                if _coconut_case_c_0.isprintable():  #56 (line in Coconut source)
                    return _coconut_case_c_0  #56 (line in Coconut source)
            if _coconut.isinstance(self, KeyChar):  #57 (line in Coconut source)
                _coconut_case_c_1 = self.char  #57 (line in Coconut source)
                if _coconut_case_c_1 < " ":  #57 (line in Coconut source)
                    return f"ctrl-{chr(ord(_coconut_case_c_1) | _CONTROL_BITS)}"  #57 (line in Coconut source)
            if _coconut.isinstance(self, KeyChar):  #58 (line in Coconut source)
                _coconut_case_c_2 = self.char  #58 (line in Coconut source)
                return repr(_coconut_case_c_2)  #58 (line in Coconut source)
            if _coconut.isinstance(self, FunKey):  #59 (line in Coconut source)
                n = self.number  #59 (line in Coconut source)
                return f"f{n}"  #59 (line in Coconut source)
            key = self  #60 (line in Coconut source)
            return (  #60 (line in Coconut source)
                type(key).__name__.removesuffix("Key")  #61 (line in Coconut source)
                if key != KillLine()  #62 (line in Coconut source)
                else "KillLine")  #63 (line in Coconut source)


    else:  #51 (line in Coconut source)
        @_coconut_tco  #51 (line in Coconut source)
        @_coconut_match_params('1 self', {"return": 'str'}, classdict=_coconut.locals())  #51 (line in Coconut source)
        def __show__(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #51 (line in Coconut source)

            _coconut_match_check_0 = False  # type: _coconut.bool  #51 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #51 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #51 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #51 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #51 (line in Coconut source)
            if not _coconut_match_check_0:  #53 (line in Coconut source)
                if not TYPE_CHECKING:  #53 (line in Coconut source)
                    _coconut_case_fact_0 = (_coconut.isinstance(_coconut_match_args[0], KeyChar)) if _coconut_match_args_len == 1 else False  #53 (line in Coconut source)
                if TYPE_CHECKING or _coconut_case_fact_0:  #53 (line in Coconut source)
                    if _coconut_match_args_len == 1:  #53 (line in Coconut source)
                        _coconut_match_temp_0 = _coconut_match_args[0]  #53 (line in Coconut source)
                        if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_0, KeyChar)):  #53 (line in Coconut source)
                            _coconut_match_temp_1 = _coconut_match_data_fields(_coconut_match_temp_0, KeyChar, 'KeyChar', 1)  #53 (line in Coconut source)
                            if (_coconut_match_temp_1 is not None) and (_coconut_match_temp_1[0] == "\n"):  #53 (line in Coconut source)
                                if not _coconut_match_kwargs:  #53 (line in Coconut source)
                                    _coconut_match_check_0 = True  #53 (line in Coconut source)
                    if _coconut_match_check_0:  #53 (line in Coconut source)

                        return "Return"  #53 (line in Coconut source)

            if not _coconut_match_check_0:  #54 (line in Coconut source)
                if TYPE_CHECKING or _coconut_case_fact_0:  #54 (line in Coconut source)
                    if _coconut_match_args_len == 1:  #54 (line in Coconut source)
                        _coconut_match_temp_2 = _coconut_match_args[0]  #54 (line in Coconut source)
                        if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_2, KeyChar)):  #54 (line in Coconut source)
                            _coconut_match_temp_3 = _coconut_match_data_fields(_coconut_match_temp_2, KeyChar, 'KeyChar', 1)  #54 (line in Coconut source)
                            if (_coconut_match_temp_3 is not None) and (_coconut_match_temp_3[0] == "\t"):  #54 (line in Coconut source)
                                if not _coconut_match_kwargs:  #54 (line in Coconut source)
                                    _coconut_match_check_0 = True  #54 (line in Coconut source)
                    if _coconut_match_check_0:  #54 (line in Coconut source)

                        return "Tab"  #54 (line in Coconut source)

            if not _coconut_match_check_0:  #55 (line in Coconut source)
                if TYPE_CHECKING or _coconut_case_fact_0:  #55 (line in Coconut source)
                    if _coconut_match_args_len == 1:  #55 (line in Coconut source)
                        _coconut_match_temp_4 = _coconut_match_args[0]  #55 (line in Coconut source)
                        if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_4, KeyChar)):  #55 (line in Coconut source)
                            _coconut_match_temp_5 = _coconut_match_data_fields(_coconut_match_temp_4, KeyChar, 'KeyChar', 1)  #55 (line in Coconut source)
                            if (_coconut_match_temp_5 is not None) and (_coconut_match_temp_5[0] == "\x1b"):  #55 (line in Coconut source)
                                if not _coconut_match_kwargs:  #55 (line in Coconut source)
                                    _coconut_match_check_0 = True  #55 (line in Coconut source)
                    if _coconut_match_check_0:  #55 (line in Coconut source)

                        return "Esc"  #55 (line in Coconut source)

            if not _coconut_match_check_0:  #56 (line in Coconut source)
                if TYPE_CHECKING or _coconut_case_fact_0:  #56 (line in Coconut source)
                    if _coconut_match_args_len == 1:  #56 (line in Coconut source)
                        _coconut_match_temp_6 = _coconut_match_args[0]  #56 (line in Coconut source)
                        if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_6, KeyChar)):  #56 (line in Coconut source)
                            _coconut_match_temp_7 = _coconut_match_data_fields(_coconut_match_temp_6, KeyChar, 'KeyChar', 1)  #56 (line in Coconut source)
                            if _coconut_match_temp_7 is not None:  #56 (line in Coconut source)
                                _coconut_match_set_name_c = _coconut_match_temp_7[0]  #56 (line in Coconut source)
                                if not _coconut_match_kwargs:  #56 (line in Coconut source)
                                    _coconut_match_check_0 = True  #56 (line in Coconut source)
                    if _coconut_match_check_0:  #56 (line in Coconut source)
                        c = _coconut_match_set_name_c  #56 (line in Coconut source)
                        if c.isprintable():  #56 (line in Coconut source)

                            return c  #56 (line in Coconut source)
                        else:  #56 (line in Coconut source)
                            _coconut_match_check_0 = False  #56 (line in Coconut source)
                            if not TYPE_CHECKING:  #56 (line in Coconut source)
                                _coconut_case_fact_0 = (_coconut.isinstance(_coconut_match_args[0], KeyChar)) if _coconut_match_args_len == 1 else False  #56 (line in Coconut source)

            if not _coconut_match_check_0:  #57 (line in Coconut source)
                if TYPE_CHECKING or _coconut_case_fact_0:  #57 (line in Coconut source)
                    if _coconut_match_args_len == 1:  #57 (line in Coconut source)
                        _coconut_match_temp_8 = _coconut_match_args[0]  #57 (line in Coconut source)
                        if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_8, KeyChar)):  #57 (line in Coconut source)
                            _coconut_match_temp_9 = _coconut_match_data_fields(_coconut_match_temp_8, KeyChar, 'KeyChar', 1)  #57 (line in Coconut source)
                            if _coconut_match_temp_9 is not None:  #57 (line in Coconut source)
                                _coconut_match_set_name_c = _coconut_match_temp_9[0]  #57 (line in Coconut source)
                                if not _coconut_match_kwargs:  #57 (line in Coconut source)
                                    _coconut_match_check_0 = True  #57 (line in Coconut source)
                    if _coconut_match_check_0:  #57 (line in Coconut source)
                        c = _coconut_match_set_name_c  #57 (line in Coconut source)
                        if c < " ":  #57 (line in Coconut source)

                            return f"ctrl-{chr(ord(c) | _CONTROL_BITS)}"  #57 (line in Coconut source)
                        else:  #57 (line in Coconut source)
                            _coconut_match_check_0 = False  #57 (line in Coconut source)
                            if not TYPE_CHECKING:  #57 (line in Coconut source)
                                _coconut_case_fact_0 = (_coconut.isinstance(_coconut_match_args[0], KeyChar)) if _coconut_match_args_len == 1 else False  #57 (line in Coconut source)

            if not _coconut_match_check_0:  #58 (line in Coconut source)
                if TYPE_CHECKING or _coconut_case_fact_0:  #58 (line in Coconut source)
                    if _coconut_match_args_len == 1:  #58 (line in Coconut source)
                        _coconut_match_temp_10 = _coconut_match_args[0]  #58 (line in Coconut source)
                        if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_10, KeyChar)):  #58 (line in Coconut source)
                            _coconut_match_temp_11 = _coconut_match_data_fields(_coconut_match_temp_10, KeyChar, 'KeyChar', 1)  #58 (line in Coconut source)
                            if _coconut_match_temp_11 is not None:  #58 (line in Coconut source)
                                _coconut_match_set_name_c = _coconut_match_temp_11[0]  #58 (line in Coconut source)
                                if not _coconut_match_kwargs:  #58 (line in Coconut source)
                                    _coconut_match_check_0 = True  #58 (line in Coconut source)
                    if _coconut_match_check_0:  #58 (line in Coconut source)
                        c = _coconut_match_set_name_c  #58 (line in Coconut source)

                        return repr(c)  #58 (line in Coconut source)

            if not _coconut_match_check_0:  #59 (line in Coconut source)
                if _coconut_match_args_len == 1:  #59 (line in Coconut source)
                    _coconut_match_temp_12 = _coconut_match_args[0]  #59 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_12, FunKey):  #59 (line in Coconut source)
                        _coconut_match_temp_13 = _coconut_match_data_fields(_coconut_match_temp_12, FunKey, 'FunKey', 1)  #59 (line in Coconut source)
                        if _coconut_match_temp_13 is not None:  #59 (line in Coconut source)
                            _coconut_match_set_name_n = _coconut_match_temp_13[0]  #59 (line in Coconut source)
                            if not _coconut_match_kwargs:  #59 (line in Coconut source)
                                _coconut_match_check_0 = True  #59 (line in Coconut source)
                if _coconut_match_check_0:  #59 (line in Coconut source)
                    n = _coconut_match_set_name_n  #59 (line in Coconut source)

                    return f"f{n}"  #59 (line in Coconut source)

            if not _coconut_match_check_0:  #60 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("key" in _coconut_match_kwargs)):  #60 (line in Coconut source)
                    _coconut_match_temp_14 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("key")  #60 (line in Coconut source)
                    _coconut_match_set_name_key = _coconut_match_temp_14  #60 (line in Coconut source)
                    if not _coconut_match_kwargs:  #60 (line in Coconut source)
                        _coconut_match_check_0 = True  #60 (line in Coconut source)
                if _coconut_match_check_0:  #60 (line in Coconut source)
                    key = _coconut_match_set_name_key  #60 (line in Coconut source)

                    if key != KillLine():  #62 (line in Coconut source)
                        return _coconut_tail_call_of(type(key).__name__.removesuffix)("Key")  #61 (line in Coconut source)
                    return "KillLine"  #63 (line in Coconut source)



            if _coconut_match_check_0 is False:  #51 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def __show__', _coconut_match_args, _coconut_match_kwargs)  #51 (line in Coconut source)




    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #28 (line in Coconut source)
class KeyChar(_coconut_union_BaseKey, _coconut.NamedTuple("KeyChar", [("char", 'str')]), _coconut.union_variant):  #34 (line in Coconut source)
    __slots__ = ()  #34 (line in Coconut source)
    _coconut_is_data = True  #34 (line in Coconut source)
    __match_args__ = ('char',)  #34 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #34 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #34 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #34 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #34 (line in Coconut source)
    def __eq__(self, other):  #34 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #34 (line in Coconut source)
    def __hash__(self):  #34 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #34 (line in Coconut source)
    if not TYPE_CHECKING:  #34 (line in Coconut source)
        char: str  #34 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #34 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #34 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #34 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #34 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #34 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (char,) = _coconut.data_field_getters(1)  #34 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #34 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('char',))  #34 (line in Coconut source)
class FunKey(_coconut_union_BaseKey, _coconut.NamedTuple("FunKey", [("number", 'int')]), _coconut.union_variant):  #35 (line in Coconut source)
    __slots__ = ()  #35 (line in Coconut source)
    _coconut_is_data = True  #35 (line in Coconut source)
    __match_args__ = ('number',)  #35 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #35 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #35 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #35 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #35 (line in Coconut source)
    def __eq__(self, other):  #35 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #35 (line in Coconut source)
    def __hash__(self):  #35 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #35 (line in Coconut source)
    if not TYPE_CHECKING:  #35 (line in Coconut source)
        number: int  #35 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #35 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #35 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #35 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #35 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #35 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (number,) = _coconut.data_field_getters(1)  #35 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #35 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('number',))  #35 (line in Coconut source)
class LeftKey(_coconut_union_BaseKey, _coconut.collections.namedtuple("LeftKey", ()), _coconut.union_variant):  #36 (line in Coconut source)
    __slots__ = ()  #36 (line in Coconut source)
    _coconut_is_data = True  #36 (line in Coconut source)
    __match_args__ = ()  #36 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #36 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #36 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #36 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #36 (line in Coconut source)
    def __eq__(self, other):  #36 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #36 (line in Coconut source)
    def __hash__(self):  #36 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #36 (line in Coconut source)
    if not TYPE_CHECKING:  #36 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #36 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #36 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #36 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #36 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #36 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #36 (line in Coconut source)

class RightKey(_coconut_union_BaseKey, _coconut.collections.namedtuple("RightKey", ()), _coconut.union_variant):  #37 (line in Coconut source)
    __slots__ = ()  #37 (line in Coconut source)
    _coconut_is_data = True  #37 (line in Coconut source)
    __match_args__ = ()  #37 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #37 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #37 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #37 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #37 (line in Coconut source)
    def __eq__(self, other):  #37 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #37 (line in Coconut source)
    def __hash__(self):  #37 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #37 (line in Coconut source)
    if not TYPE_CHECKING:  #37 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #37 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #37 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #37 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #37 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #37 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #37 (line in Coconut source)

class DownKey(_coconut_union_BaseKey, _coconut.collections.namedtuple("DownKey", ()), _coconut.union_variant):  #38 (line in Coconut source)
    __slots__ = ()  #38 (line in Coconut source)
    _coconut_is_data = True  #38 (line in Coconut source)
    __match_args__ = ()  #38 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #38 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #38 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #38 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #38 (line in Coconut source)
    def __eq__(self, other):  #38 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #38 (line in Coconut source)
    def __hash__(self):  #38 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #38 (line in Coconut source)
    if not TYPE_CHECKING:  #38 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #38 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #38 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #38 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #38 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #38 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #38 (line in Coconut source)

class UpKey(_coconut_union_BaseKey, _coconut.collections.namedtuple("UpKey", ()), _coconut.union_variant):  #39 (line in Coconut source)
    __slots__ = ()  #39 (line in Coconut source)
    _coconut_is_data = True  #39 (line in Coconut source)
    __match_args__ = ()  #39 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #39 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #39 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #39 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #39 (line in Coconut source)
    def __eq__(self, other):  #39 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #39 (line in Coconut source)
    def __hash__(self):  #39 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #39 (line in Coconut source)
    if not TYPE_CHECKING:  #39 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #39 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #39 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #39 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #39 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #39 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #39 (line in Coconut source)

class KillLine(_coconut_union_BaseKey, _coconut.collections.namedtuple("KillLine", ()), _coconut.union_variant):  #40 (line in Coconut source)
    __slots__ = ()  #40 (line in Coconut source)
    _coconut_is_data = True  #40 (line in Coconut source)
    __match_args__ = ()  #40 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #40 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #40 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #40 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #40 (line in Coconut source)
    def __eq__(self, other):  #40 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #40 (line in Coconut source)
    def __hash__(self):  #40 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #40 (line in Coconut source)
    if not TYPE_CHECKING:  #40 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #40 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #40 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #40 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #40 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #40 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #40 (line in Coconut source)

class Home(_coconut_union_BaseKey, _coconut.collections.namedtuple("Home", ()), _coconut.union_variant):  #41 (line in Coconut source)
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

class End(_coconut_union_BaseKey, _coconut.collections.namedtuple("End", ()), _coconut.union_variant):  #42 (line in Coconut source)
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

class PageDown(_coconut_union_BaseKey, _coconut.collections.namedtuple("PageDown", ()), _coconut.union_variant):  #43 (line in Coconut source)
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

class PageUp(_coconut_union_BaseKey, _coconut.collections.namedtuple("PageUp", ()), _coconut.union_variant):  #44 (line in Coconut source)
    __slots__ = ()  #44 (line in Coconut source)
    _coconut_is_data = True  #44 (line in Coconut source)
    __match_args__ = ()  #44 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #44 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #44 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #44 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #44 (line in Coconut source)
    def __eq__(self, other):  #44 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #44 (line in Coconut source)
    def __hash__(self):  #44 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #44 (line in Coconut source)
    if not TYPE_CHECKING:  #44 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #44 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #44 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #44 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #44 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #44 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #44 (line in Coconut source)

class Backspace(_coconut_union_BaseKey, _coconut.collections.namedtuple("Backspace", ()), _coconut.union_variant):  #45 (line in Coconut source)
    __slots__ = ()  #45 (line in Coconut source)
    _coconut_is_data = True  #45 (line in Coconut source)
    __match_args__ = ()  #45 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #45 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #45 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #45 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #45 (line in Coconut source)
    def __eq__(self, other):  #45 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #45 (line in Coconut source)
    def __hash__(self):  #45 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #45 (line in Coconut source)
    if not TYPE_CHECKING:  #45 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #45 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #45 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #45 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #45 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #45 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #45 (line in Coconut source)

class Delete(_coconut_union_BaseKey, _coconut.collections.namedtuple("Delete", ()), _coconut.union_variant):  #46 (line in Coconut source)
    __slots__ = ()  #46 (line in Coconut source)
    _coconut_is_data = True  #46 (line in Coconut source)
    __match_args__ = ()  #46 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #46 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #46 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #46 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #46 (line in Coconut source)
    def __eq__(self, other):  #46 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #46 (line in Coconut source)
    def __hash__(self):  #46 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #46 (line in Coconut source)
    if not TYPE_CHECKING:  #46 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #46 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #46 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #46 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #46 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #46 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #46 (line in Coconut source)

class SearchReverse(_coconut_union_BaseKey, _coconut.collections.namedtuple("SearchReverse", ()), _coconut.union_variant):  #47 (line in Coconut source)
    __slots__ = ()  #47 (line in Coconut source)
    _coconut_is_data = True  #47 (line in Coconut source)
    __match_args__ = ()  #47 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #47 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #47 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #47 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #47 (line in Coconut source)
    def __eq__(self, other):  #47 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #47 (line in Coconut source)
    def __hash__(self):  #47 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #47 (line in Coconut source)
    if not TYPE_CHECKING:  #47 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #47 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #47 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #47 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #47 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #47 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #47 (line in Coconut source)

class SearchForward(_coconut_union_BaseKey, _coconut.collections.namedtuple("SearchForward", ()), _coconut.union_variant):  #48 (line in Coconut source)
    __slots__ = ()  #48 (line in Coconut source)
    _coconut_is_data = True  #48 (line in Coconut source)
    __match_args__ = ()  #48 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #48 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #48 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #48 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #48 (line in Coconut source)
    def __eq__(self, other):  #48 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #48 (line in Coconut source)
    def __hash__(self):  #48 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #48 (line in Coconut source)
    if not TYPE_CHECKING:  #48 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #48 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #48 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #48 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #48 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #48 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #48 (line in Coconut source)


if TYPE_CHECKING:  #28 (line in Coconut source)
    BaseKey: _coconut.typing.TypeAlias = KeyChar | FunKey | LeftKey | RightKey | DownKey | UpKey | KillLine | Home | End | PageDown | PageUp | Backspace | Delete | SearchReverse | SearchForward  #28 (line in Coconut source)
else:  #28 (line in Coconut source)
    _coconut_union_BaseKey.__union_variants__ = (KeyChar, FunKey, LeftKey, RightKey, DownKey, UpKey, KillLine, Home, End, PageDown, PageUp, Backspace, Delete, SearchReverse, SearchForward)  #28 (line in Coconut source)
    _coconut_union_BaseKey.__union__ = _coconut_union_BaseKey  #28 (line in Coconut source)
    BaseKey = _coconut_union_BaseKey  #28 (line in Coconut source)

@deriving(Ord)  #67 (line in Coconut source)
class Key(_coconut.NamedTuple("Key", [("modifier", 'Modifier'), ("base", 'BaseKey')])):  #68 (line in Coconut source)
    """
    data Key = Key Modifier BaseKey deriving (Eq, Ord, Show)
    """  #71 (line in Coconut source)

    __slots__ = ()  #68 (line in Coconut source)
    _coconut_is_data = True  #68 (line in Coconut source)
    __match_args__ = ('modifier', 'base')  #68 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #68 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #68 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #68 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #68 (line in Coconut source)
    def __eq__(self, other):  #68 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #68 (line in Coconut source)
    def __hash__(self):  #68 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #68 (line in Coconut source)
    if not TYPE_CHECKING:  #68 (line in Coconut source)
        modifier: Modifier  #68 (line in Coconut source)
        base: BaseKey  #68 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #68 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #68 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #68 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #68 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #68 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (modifier, base,) = _coconut.data_field_getters(2)  #68 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #68 (line in Coconut source)

    @_coconut_tco  #73 (line in Coconut source)
    def __show__(self) -> str:  #73 (line in Coconut source)
        if self.modifier == noModifier:  #74 (line in Coconut source)
            return _coconut_tail_call_of(self.base.__show__)()  #74 (line in Coconut source)
        return f"{self.modifier.__show__()}-{self.base.__show__()}"  #75 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('modifier', 'base'))  #73 (line in Coconut source)

_CONTROL_BITS = 0b1100000  #79 (line in Coconut source)


@_coconut_tco  #82 (line in Coconut source)
def simpleKey(base: BaseKey) -> Key:  #82 (line in Coconut source)
    """
    simpleKey :: BaseKey -> Key
    """  #85 (line in Coconut source)
    return _coconut_tail_call_of(Key)(noModifier, base)  #86 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(simpleKey)  #82 (line in Coconut source)


@_coconut_tco  #89 (line in Coconut source)
def metaKey(key: Key) -> Key:  #89 (line in Coconut source)
    """
    metaKey :: Key -> Key
    """  #92 (line in Coconut source)
    return _coconut_tail_call_of(Key)(key.modifier._replace(hasMeta=True), key.base)  #93 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(metaKey)  #89 (line in Coconut source)


@_coconut_tco  #96 (line in Coconut source)
def ctrlKey(key: Key) -> Key:  #96 (line in Coconut source)
    """
    ctrlKey :: Key -> Key
    """  #99 (line in Coconut source)
    return _coconut_tail_call_of(Key)(key.modifier._replace(hasControl=True), key.base)  #100 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(ctrlKey)  #96 (line in Coconut source)


@_coconut_tco  #103 (line in Coconut source)
def simpleChar(c: str) -> Key:  #103 (line in Coconut source)
    """
    simpleChar :: Char -> Key
    """  #106 (line in Coconut source)
    return _coconut_tail_call_of(simpleKey)(KeyChar(c))  #107 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(simpleChar)  #103 (line in Coconut source)


@_coconut_tco  #110 (line in Coconut source)
def metaChar(c: str) -> Key:  #110 (line in Coconut source)
    """
    metaChar :: Char -> Key
    """  #113 (line in Coconut source)
    return _coconut_tail_call_of(metaKey)(simpleChar(c))  #114 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(metaChar)  #110 (line in Coconut source)


@_coconut_tco  #117 (line in Coconut source)
def ctrlChar(c: str) -> Key:  #117 (line in Coconut source)
    """
    ctrlChar :: Char -> Key
    """  #120 (line in Coconut source)
    return _coconut_tail_call_of(simpleChar)(setControlBits(c))  #121 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(ctrlChar)  #117 (line in Coconut source)


if TYPE_CHECKING:  #124 (line in Coconut source)
    def setControlBits(c: str) -> str:  #124 (line in Coconut source)
        """
    setControlBits :: Char -> Char
    -- the character that a terminal sends for c with the control key held
    """  #124 (line in Coconut source)

        if c == "?":  #130 (line in Coconut source)
            return "\x7f"  #130 (line in Coconut source)
        return chr(ord(c) & ~_CONTROL_BITS)  #131 (line in Coconut source)


else:  #124 (line in Coconut source)
    @_coconut_match_params('0 c', {"c": 'str', "return": 'str'})  #124 (line in Coconut source)
    def setControlBits(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #124 (line in Coconut source)
        """
    setControlBits :: Char -> Char
    -- the character that a terminal sends for c with the control key held
    """  #124 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #124 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #124 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #124 (line in Coconut source)
        if not _coconut_match_check_1:  #130 (line in Coconut source)
            if _coconut_match_args_len == 1:  #130 (line in Coconut source)
                if _coconut_match_args[0] == "?":  #130 (line in Coconut source)
                    if not _coconut_match_kwargs:  #130 (line in Coconut source)
                        _coconut_match_check_1 = True  #130 (line in Coconut source)
            if _coconut_match_check_1:  #130 (line in Coconut source)

                return "\x7f"  #130 (line in Coconut source)

        if not _coconut_match_check_1:  #131 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("c" in _coconut_match_kwargs)):  #131 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("c")  #131 (line in Coconut source)
                _coconut_match_set_name_c = _coconut_match_temp_15  #131 (line in Coconut source)
                if not _coconut_match_kwargs:  #131 (line in Coconut source)
                    _coconut_match_check_1 = True  #131 (line in Coconut source)
            if _coconut_match_check_1:  #131 (line in Coconut source)
                c = _coconut_match_set_name_c  #131 (line in Coconut source)

                return chr(ord(c) & ~_CONTROL_BITS)  #131 (line in Coconut source)



        if _coconut_match_check_1 is False:  #124 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def setControlBits', _coconut_match_args, _coconut_match_kwargs)  #124 (line in Coconut source)




_special: T.Dict[str, BaseKey] = {  #134 (line in Coconut source)
    "left": LeftKey(),  #135 (line in Coconut source)
    "right": RightKey(),  #136 (line in Coconut source)
    "down": DownKey(),  #137 (line in Coconut source)
    "up": UpKey(),  #138 (line in Coconut source)
    "killline": KillLine(),  #139 (line in Coconut source)
    "home": Home(),  #140 (line in Coconut source)
    "end": End(),  #141 (line in Coconut source)
    "pagedown": PageDown(),  #142 (line in Coconut source)
    "pageup": PageUp(),  #143 (line in Coconut source)
    "backspace": Backspace(),  #144 (line in Coconut source)
    "delete": Delete(),  #145 (line in Coconut source)
    "return": KeyChar("\n"),  #146 (line in Coconut source)
    "enter": KeyChar("\n"),  #147 (line in Coconut source)
    "tab": KeyChar("\t"),  #148 (line in Coconut source)
    "esc": KeyChar("\x1b"),  #149 (line in Coconut source)
    "escape": KeyChar("\x1b"),  #150 (line in Coconut source)
    "reversesearchhistory": SearchReverse(),  #151 (line in Coconut source)
    "forwardsearchhistory": SearchForward()}  #152 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #134 (line in Coconut source)


if TYPE_CHECKING:  #156 (line in Coconut source)
    @_coconut_tco  #156 (line in Coconut source)
    def _base_key(name: str) -> Maybe[BaseKey]:  #156 (line in Coconut source)

        if name.lower() in _special:  #158 (line in Coconut source)
            return Just(_special[name.lower()])  #158 (line in Coconut source)
        _coconut_case_item_0 = name  #159 (line in Coconut source)
        if _coconut.bool():  #159 (line in Coconut source)
            _coconut_case_n_0 = _coconut_sentinel  #159 (line in Coconut source)
            if _coconut_case_n_0:  #159 (line in Coconut source)
                return fmap(FunKey, readMaybe(_coconut_case_n_0, int))  #159 (line in Coconut source)
        _coconut_case_item_1 = name  #160 (line in Coconut source)
        if _coconut.bool():  #160 (line in Coconut source)
            _coconut_case_n_1 = _coconut_sentinel  #160 (line in Coconut source)
            if _coconut_case_n_1:  #160 (line in Coconut source)
                return fmap(FunKey, readMaybe(_coconut_case_n_1, int))  #160 (line in Coconut source)
        if len(name) == 1 and name.isprintable():  #161 (line in Coconut source)
            c = name  #161 (line in Coconut source)
            return Just(KeyChar(c))  #161 (line in Coconut source)
        return Nothing()  #162 (line in Coconut source)


else:  #156 (line in Coconut source)
    @_coconut_tco  #156 (line in Coconut source)
    @_coconut_match_params('0 name', {"name": 'str', "return": 'Maybe[BaseKey]'})  #156 (line in Coconut source)
    def _base_key(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #156 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #156 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #156 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #156 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #156 (line in Coconut source)
        if not _coconut_match_check_2:  #158 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #158 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("name" in _coconut_match_kwargs)):  #158 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("name")  #158 (line in Coconut source)
                _coconut_match_set_name_name = _coconut_match_temp_16  #158 (line in Coconut source)
                if not _coconut_match_kwargs:  #158 (line in Coconut source)
                    _coconut_match_check_2 = True  #158 (line in Coconut source)
            if _coconut_match_check_2:  #158 (line in Coconut source)
                name = _coconut_match_set_name_name  #158 (line in Coconut source)
                if name.lower() in _special:  #158 (line in Coconut source)

                    return _coconut_tail_call_of(Just)(_special[name.lower()])  #158 (line in Coconut source)
                else:  #158 (line in Coconut source)
                    _coconut_match_check_2 = False  #158 (line in Coconut source)

        if not _coconut_match_check_2:  #159 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #159 (line in Coconut source)
            if _coconut_match_args_len == 1:  #159 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_args[0], _coconut.str)) and (_coconut.len(_coconut_match_args[0]) >= 1) and (_coconut_match_args[0].startswith("f")):  #159 (line in Coconut source)
                    _coconut_match_temp_17 = _coconut_match_args[0][1:]  #159 (line in Coconut source)
                    _coconut_match_set_name_n = _coconut_match_temp_17  #159 (line in Coconut source)
                    if not _coconut_match_kwargs:  #159 (line in Coconut source)
                        _coconut_match_check_2 = True  #159 (line in Coconut source)
            if _coconut_match_check_2:  #159 (line in Coconut source)
                n = _coconut_match_set_name_n  #159 (line in Coconut source)
                if n:  #159 (line in Coconut source)

                    return fmap(FunKey, readMaybe(n, int))  #159 (line in Coconut source)
                else:  #159 (line in Coconut source)
                    _coconut_match_check_2 = False  #159 (line in Coconut source)

        if not _coconut_match_check_2:  #160 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #160 (line in Coconut source)
            if _coconut_match_args_len == 1:  #160 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_args[0], _coconut.str)) and (_coconut.len(_coconut_match_args[0]) >= 1) and (_coconut_match_args[0].startswith("F")):  #160 (line in Coconut source)
                    _coconut_match_temp_18 = _coconut_match_args[0][1:]  #160 (line in Coconut source)
                    _coconut_match_set_name_n = _coconut_match_temp_18  #160 (line in Coconut source)
                    if not _coconut_match_kwargs:  #160 (line in Coconut source)
                        _coconut_match_check_2 = True  #160 (line in Coconut source)
            if _coconut_match_check_2:  #160 (line in Coconut source)
                n = _coconut_match_set_name_n  #160 (line in Coconut source)
                if n:  #160 (line in Coconut source)

                    return fmap(FunKey, readMaybe(n, int))  #160 (line in Coconut source)
                else:  #160 (line in Coconut source)
                    _coconut_match_check_2 = False  #160 (line in Coconut source)

        if not _coconut_match_check_2:  #161 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #161 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("c" in _coconut_match_kwargs)):  #161 (line in Coconut source)
                _coconut_match_temp_19 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("c")  #161 (line in Coconut source)
                _coconut_match_set_name_c = _coconut_match_temp_19  #161 (line in Coconut source)
                if not _coconut_match_kwargs:  #161 (line in Coconut source)
                    _coconut_match_check_2 = True  #161 (line in Coconut source)
            if _coconut_match_check_2:  #161 (line in Coconut source)
                c = _coconut_match_set_name_c  #161 (line in Coconut source)
                if len(c) == 1 and c.isprintable():  #161 (line in Coconut source)

                    return _coconut_tail_call_of(Just)(KeyChar(c))  #161 (line in Coconut source)
                else:  #161 (line in Coconut source)
                    _coconut_match_check_2 = False  #161 (line in Coconut source)

        if not _coconut_match_check_2:  #162 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #162 (line in Coconut source)
            if _coconut_match_args_len == 1:  #162 (line in Coconut source)
                if not _coconut_match_kwargs:  #162 (line in Coconut source)
                    _coconut_match_check_2 = True  #162 (line in Coconut source)
            if _coconut_match_check_2:  #162 (line in Coconut source)

                return _coconut_tail_call_of(Nothing)()  #162 (line in Coconut source)



        if _coconut_match_check_2 is False:  #156 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _base_key', _coconut_match_args, _coconut_match_kwargs)  #156 (line in Coconut source)




if TYPE_CHECKING:  #165 (line in Coconut source)
    @_coconut_tco  #165 (line in Coconut source)
    def _canonical(key: Key) -> Key:  #165 (line in Coconut source)

        if _coconut.isinstance(key, Key) and _coconut.isinstance(key.modifier, Modifier) and _coconut.isinstance(key.modifier.hasControl, _coconut.bool) and key.modifier.hasControl is True and _coconut.isinstance(key.base, KeyChar) and _coconut.bool():  #167 (line in Coconut source)
            _coconut_case_meta_0 = key.modifier.hasMeta  #167 (line in Coconut source)
            shift = key.modifier.hasShift  #167 (line in Coconut source)
            _coconut_case_c_3 = key.base.char  #167 (line in Coconut source)
            return Key(Modifier(False, _coconut_case_meta_0, shift), KeyChar(setControlBits(_coconut_case_c_3)))  #168 (line in Coconut source)
        if _coconut.isinstance(key, Key) and _coconut.isinstance(key.modifier, Modifier) and _coconut.isinstance(key.modifier.hasShift, _coconut.bool) and key.modifier.hasShift is True and _coconut.isinstance(key.base, KeyChar) and _coconut.bool():  #169 (line in Coconut source)
            _coconut_case_meta_1 = key.modifier.hasMeta  #169 (line in Coconut source)
            _coconut_case_c_4 = key.base.char  #169 (line in Coconut source)
            return Key(  #169 (line in Coconut source)
                Modifier(False, _coconut_case_meta_1, False), KeyChar(_coconut_case_c_4.upper()))  #170 (line in Coconut source)
        return key  #172 (line in Coconut source)


else:  #165 (line in Coconut source)
    @_coconut_tco  #165 (line in Coconut source)
    @_coconut_match_params('0 key', {"key": 'Key', "return": 'Key'})  #165 (line in Coconut source)
    def _canonical(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #165 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #165 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #165 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #165 (line in Coconut source)
        if not _coconut_match_check_3:  #167 (line in Coconut source)
            if not TYPE_CHECKING:  #167 (line in Coconut source)
                _coconut_case_fact_1 = (_coconut.isinstance(_coconut_match_args[0], Key if TYPE_CHECKING or _coconut_type(Key) is _coconut_type else _coconut_checkable(Key))) if _coconut_match_args_len == 1 else False  #167 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_1:  #167 (line in Coconut source)
                if _coconut_match_args_len == 1:  #167 (line in Coconut source)
                    _coconut_match_temp_20 = _coconut_match_args[0]  #167 (line in Coconut source)
                    if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_20, Key if TYPE_CHECKING or _coconut_type(Key) is _coconut_type else _coconut_checkable(Key))):  #167 (line in Coconut source)
                        _coconut_match_temp_21 = _coconut_match_data_fields(_coconut_match_temp_20, Key, 'Key', 2)  #167 (line in Coconut source)
                        if _coconut_match_temp_21 is not None:  #167 (line in Coconut source)
                            _coconut_match_temp_22 = _coconut_match_temp_21[0]  #167 (line in Coconut source)
                            _coconut_match_temp_23 = _coconut_match_temp_21[1]  #167 (line in Coconut source)
                            if (_coconut.isinstance(_coconut_match_temp_22, Modifier if TYPE_CHECKING or _coconut_type(Modifier) is _coconut_type else _coconut_checkable(Modifier))) and (_coconut.isinstance(_coconut_match_temp_23, KeyChar)):  #167 (line in Coconut source)
                                _coconut_match_temp_24 = _coconut_match_data_fields(_coconut_match_temp_22, Modifier, 'Modifier', 3)  #167 (line in Coconut source)
                                _coconut_match_temp_25 = _coconut_match_data_fields(_coconut_match_temp_23, KeyChar, 'KeyChar', 1)  #167 (line in Coconut source)
                                if (_coconut_match_temp_24 is not None) and (_coconut_match_temp_24[0] is True) and (_coconut_match_temp_25 is not None):  #167 (line in Coconut source)
                                    _coconut_match_set_name_meta = _coconut_match_temp_24[1]  #167 (line in Coconut source)
                                    _coconut_match_set_name_shift = _coconut_match_temp_24[2]  #167 (line in Coconut source)
                                    _coconut_match_set_name_c = _coconut_match_temp_25[0]  #167 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #167 (line in Coconut source)
                                        _coconut_match_check_3 = True  #167 (line in Coconut source)
                if _coconut_match_check_3:  #167 (line in Coconut source)
                    meta = _coconut_match_set_name_meta  #167 (line in Coconut source)
                    shift = _coconut_match_set_name_shift  #167 (line in Coconut source)
                    c = _coconut_match_set_name_c  #167 (line in Coconut source)

                    return _coconut_tail_call_of(Key)(Modifier(False, meta, shift), KeyChar(setControlBits(c)))  #168 (line in Coconut source)

        if not _coconut_match_check_3:  #169 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_1:  #169 (line in Coconut source)
                if _coconut_match_args_len == 1:  #169 (line in Coconut source)
                    _coconut_match_temp_26 = _coconut_match_args[0]  #169 (line in Coconut source)
                    if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_26, Key if TYPE_CHECKING or _coconut_type(Key) is _coconut_type else _coconut_checkable(Key))):  #169 (line in Coconut source)
                        _coconut_match_temp_27 = _coconut_match_data_fields(_coconut_match_temp_26, Key, 'Key', 2)  #169 (line in Coconut source)
                        if _coconut_match_temp_27 is not None:  #169 (line in Coconut source)
                            _coconut_match_temp_28 = _coconut_match_temp_27[0]  #169 (line in Coconut source)
                            _coconut_match_temp_29 = _coconut_match_temp_27[1]  #169 (line in Coconut source)
                            if (_coconut.isinstance(_coconut_match_temp_28, Modifier if TYPE_CHECKING or _coconut_type(Modifier) is _coconut_type else _coconut_checkable(Modifier))) and (_coconut.isinstance(_coconut_match_temp_29, KeyChar)):  #169 (line in Coconut source)
                                _coconut_match_temp_30 = _coconut_match_data_fields(_coconut_match_temp_28, Modifier, 'Modifier', 3)  #169 (line in Coconut source)
                                _coconut_match_temp_31 = _coconut_match_data_fields(_coconut_match_temp_29, KeyChar, 'KeyChar', 1)  #169 (line in Coconut source)
                                if (_coconut_match_temp_30 is not None) and (_coconut_match_temp_30[2] is True) and (_coconut_match_temp_31 is not None):  #169 (line in Coconut source)
                                    _coconut_match_set_name_meta = _coconut_match_temp_30[1]  #169 (line in Coconut source)
                                    _coconut_match_set_name_c = _coconut_match_temp_31[0]  #169 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #169 (line in Coconut source)
                                        _coconut_match_check_3 = True  #169 (line in Coconut source)
                if _coconut_match_check_3:  #169 (line in Coconut source)
                    meta = _coconut_match_set_name_meta  #169 (line in Coconut source)
                    c = _coconut_match_set_name_c  #169 (line in Coconut source)

                    return _coconut_tail_call_of(Key)(  #169 (line in Coconut source)
                        Modifier(False, meta, False), KeyChar(c.upper()))  #170 (line in Coconut source)

        if not _coconut_match_check_3:  #172 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("key" in _coconut_match_kwargs)):  #172 (line in Coconut source)
                _coconut_match_temp_32 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("key")  #172 (line in Coconut source)
                _coconut_match_set_name_key = _coconut_match_temp_32  #172 (line in Coconut source)
                if not _coconut_match_kwargs:  #172 (line in Coconut source)
                    _coconut_match_check_3 = True  #172 (line in Coconut source)
            if _coconut_match_check_3:  #172 (line in Coconut source)
                key = _coconut_match_set_name_key  #172 (line in Coconut source)

                return key  #172 (line in Coconut source)



        if _coconut_match_check_3 is False:  #165 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _canonical', _coconut_match_args, _coconut_match_kwargs)  #165 (line in Coconut source)




def parseKey(name: str) -> Maybe[Key]:  #175 (line in Coconut source)
    """
    parseKey :: String -> Maybe Key
    -- e.g. "a", "ctrl-a", "meta-left", or "f5"
    """  #179 (line in Coconut source)
    *modifiers, last = name.split("-")  #180 (line in Coconut source)
    held = {modifier.lower() for modifier in modifiers}  #181 (line in Coconut source)
    return fmap(  #182 (line in Coconut source)
        lambda base: _canonical(  #183 (line in Coconut source)
            Key(  #184 (line in Coconut source)
                Modifier(  #185 (line in Coconut source)
                    bool(held & {"ctrl", "control"}), "meta" in held, "shift" in held),  #186 (line in Coconut source)
                base)),  #188 (line in Coconut source)
        _base_key(last))  #191 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseKey)  #175 (line in Coconut source)


__all__ = [  #195 (line in Coconut source)
    "Modifier",  #196 (line in Coconut source)
    "noModifier",  #197 (line in Coconut source)
    "BaseKey",  #198 (line in Coconut source)
    "Key",  #199 (line in Coconut source)
    "simpleKey",  #200 (line in Coconut source)
    "metaKey",  #201 (line in Coconut source)
    "ctrlKey",  #202 (line in Coconut source)
    "simpleChar",  #203 (line in Coconut source)
    "metaChar",  #204 (line in Coconut source)
    "ctrlChar",  #205 (line in Coconut source)
    "setControlBits",  #206 (line in Coconut source)
    "parseKey",  #207 (line in Coconut source)
    "KeyChar",  #208 (line in Coconut source)
    "FunKey",  #209 (line in Coconut source)
    "LeftKey",  #210 (line in Coconut source)
    "RightKey",  #211 (line in Coconut source)
    "DownKey",  #212 (line in Coconut source)
    "UpKey",  #213 (line in Coconut source)
    "KillLine",  #214 (line in Coconut source)
    "Home",  #215 (line in Coconut source)
    "End",  #216 (line in Coconut source)
    "PageDown",  #217 (line in Coconut source)
    "PageUp",  #218 (line in Coconut source)
    "Backspace",  #219 (line in Coconut source)
    "Delete",  #220 (line in Coconut source)
    "SearchReverse",  #221 (line in Coconut source)
    "SearchForward"]  #222 (line in Coconut source)
