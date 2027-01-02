#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xba27c69b

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../../prelude-source/Language/Python/Common/ParseError.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Language.Python.Common.ParseError: what can be wrong with a program.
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



from prelude.base.deriving import Ord  #5 (line in Coconut source)
from prelude.base.deriving import deriving  #5 (line in Coconut source)
from prelude.Language.Python.Common.Pretty import Doc  #6 (line in Coconut source)
from prelude.Language.Python.Common.Pretty import Pretty  #6 (line in Coconut source)
from prelude.Language.Python.Common.Pretty import char  #6 (line in Coconut source)
from prelude.Language.Python.Common.Pretty import pretty  #6 (line in Coconut source)
from prelude.Language.Python.Common.Pretty import text  #6 (line in Coconut source)
from prelude.Language.Python.Common.Pretty import _coconut_op_U3c_U2b_U3e  #6 (line in Coconut source)
from prelude.Language.Python.Common.SrcLocation import SrcLocation  #14 (line in Coconut source)
from prelude.Language.Python.Common.Token import Token  #15 (line in Coconut source)


@deriving(Ord)  #18 (line in Coconut source)
@_coconut.class_named(_coconut_py_str('ParseError'))  #19 (line in Coconut source)
class _coconut_union_ParseError(_coconut.union_base, Pretty):  #19 (line in Coconut source)
    """
    data ParseError = UnexpectedToken Token | UnexpectedChar Char SrcLocation | StrError String
    -- a token that can't be where it is, a character that no token starts
    --  with, or something else
    """  #24 (line in Coconut source)
    __slots__ = ()  #19 (line in Coconut source)
    if TYPE_CHECKING:  #19 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[UnexpectedToken], _coconut.typing.Type[UnexpectedChar], _coconut.typing.Type[StrError]], ...]]'  #19 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_ParseError]]'  #19 (line in Coconut source)
    else:  #19 (line in Coconut source)
        _coconut_union_variants = ('UnexpectedToken', 'UnexpectedChar', 'StrError')  #19 (line in Coconut source)

    if TYPE_CHECKING:  #30 (line in Coconut source)
        @_coconut_tco  #30 (line in Coconut source)
        def __pretty__(self: ParseError) -> Doc:  # pyright: ignore[reportGeneralTypeIssues]  #30 (line in Coconut source)

            def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #30 (line in Coconut source)
                if _coconut.isinstance(self, UnexpectedToken) or _coconut.isinstance(self, UnexpectedChar) or _coconut.isinstance(self, StrError):  #30 (line in Coconut source)
                    pass  #30 (line in Coconut source)
                else:  #30 (line in Coconut source)
                    _coconut.match_must_be_total(self)  #30 (line in Coconut source)
            if _coconut.isinstance(self, UnexpectedToken):  #32 (line in Coconut source)
                t = self.token  #33 (line in Coconut source)
                return ((_coconut_op_U3c_U2b_U3e)((_coconut_op_U3c_U2b_U3e)(pretty(t.token_span), text("unexpected token:")), pretty(t)))  #33 (line in Coconut source)
            if _coconut.isinstance(self, UnexpectedChar):  #35 (line in Coconut source)
                c = self.character  #36 (line in Coconut source)
                loc = self.location  #36 (line in Coconut source)
                return ((_coconut_op_U3c_U2b_U3e)((_coconut_op_U3c_U2b_U3e)(pretty(loc), text("unexpected character:")), char(c)))  #36 (line in Coconut source)
            if _coconut.isinstance(self, StrError):  #38 (line in Coconut source)
                message = self.message  #38 (line in Coconut source)
                return text(message)  #38 (line in Coconut source)


            raise _coconut.NotImplementedError  #30 (line in Coconut source)
    else:  #30 (line in Coconut source)
        @_coconut_tco  #30 (line in Coconut source)
        @_coconut_match_params('1 self', {"return": 'Doc'}, classdict=_coconut.locals())  #30 (line in Coconut source)
        def __pretty__(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #30 (line in Coconut source)

            _coconut_match_check_0 = False  # type: _coconut.bool  #30 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #30 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #30 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #30 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #30 (line in Coconut source)
            if not _coconut_match_check_0:  #32 (line in Coconut source)
                if _coconut_match_args_len == 1:  #32 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_match_args[0]  #32 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_0, UnexpectedToken):  #32 (line in Coconut source)
                        _coconut_match_temp_1 = _coconut_match_data_fields(_coconut_match_temp_0, UnexpectedToken, 'UnexpectedToken', 1)  #32 (line in Coconut source)
                        if _coconut_match_temp_1 is not None:  #32 (line in Coconut source)
                            _coconut_match_set_name_t = _coconut_match_temp_1[0]  #32 (line in Coconut source)
                            if not _coconut_match_kwargs:  #32 (line in Coconut source)
                                _coconut_match_check_0 = True  #32 (line in Coconut source)
                if _coconut_match_check_0:  #32 (line in Coconut source)
                    t = _coconut_match_set_name_t  #32 (line in Coconut source)

                    return _coconut_tail_call_of((_coconut_op_U3c_U2b_U3e))((_coconut_op_U3c_U2b_U3e)(pretty(t.token_span), text("unexpected token:")), pretty(t))  #33 (line in Coconut source)

            if not _coconut_match_check_0:  #35 (line in Coconut source)
                if _coconut_match_args_len == 1:  #35 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_args[0]  #35 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_2, UnexpectedChar):  #35 (line in Coconut source)
                        _coconut_match_temp_3 = _coconut_match_data_fields(_coconut_match_temp_2, UnexpectedChar, 'UnexpectedChar', 2)  #35 (line in Coconut source)
                        if _coconut_match_temp_3 is not None:  #35 (line in Coconut source)
                            _coconut_match_set_name_c = _coconut_match_temp_3[0]  #35 (line in Coconut source)
                            _coconut_match_set_name_loc = _coconut_match_temp_3[1]  #35 (line in Coconut source)
                            if not _coconut_match_kwargs:  #35 (line in Coconut source)
                                _coconut_match_check_0 = True  #35 (line in Coconut source)
                if _coconut_match_check_0:  #35 (line in Coconut source)
                    c = _coconut_match_set_name_c  #35 (line in Coconut source)
                    loc = _coconut_match_set_name_loc  #35 (line in Coconut source)

                    return _coconut_tail_call_of((_coconut_op_U3c_U2b_U3e))((_coconut_op_U3c_U2b_U3e)(pretty(loc), text("unexpected character:")), char(c))  #36 (line in Coconut source)

            if not _coconut_match_check_0:  #38 (line in Coconut source)
                if _coconut_match_args_len == 1:  #38 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_args[0]  #38 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_4, StrError):  #38 (line in Coconut source)
                        _coconut_match_temp_5 = _coconut_match_data_fields(_coconut_match_temp_4, StrError, 'StrError', 1)  #38 (line in Coconut source)
                        if _coconut_match_temp_5 is not None:  #38 (line in Coconut source)
                            _coconut_match_set_name_message = _coconut_match_temp_5[0]  #38 (line in Coconut source)
                            if not _coconut_match_kwargs:  #38 (line in Coconut source)
                                _coconut_match_check_0 = True  #38 (line in Coconut source)
                if _coconut_match_check_0:  #38 (line in Coconut source)
                    message = _coconut_match_set_name_message  #38 (line in Coconut source)

                    return _coconut_tail_call_of(text)(message)  #38 (line in Coconut source)



            if _coconut_match_check_0 is False:  #30 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def __pretty__', _coconut_match_args, _coconut_match_kwargs)  #30 (line in Coconut source)




    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #19 (line in Coconut source)
class UnexpectedToken(_coconut_union_ParseError, _coconut.NamedTuple("UnexpectedToken", [("token", 'Token')]), _coconut.union_variant, Pretty):  #25 (line in Coconut source)
    __slots__ = ()  #25 (line in Coconut source)
    _coconut_is_data = True  #25 (line in Coconut source)
    __match_args__ = ('token',)  #25 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #25 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #25 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #25 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #25 (line in Coconut source)
    def __eq__(self, other):  #25 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #25 (line in Coconut source)
    def __hash__(self):  #25 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #25 (line in Coconut source)
    if not TYPE_CHECKING:  #25 (line in Coconut source)
        token: Token  #25 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #25 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #25 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #25 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #25 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #25 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (token,) = _coconut.data_field_getters(1)  #25 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #25 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #25 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #25 (line in Coconut source)
        __iter_getitem__ = None  #25 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('token',))  #25 (line in Coconut source)
class UnexpectedChar(_coconut_union_ParseError, _coconut.NamedTuple("UnexpectedChar", [("character", 'str'), ("location", 'SrcLocation')]), _coconut.union_variant, Pretty):  #26 (line in Coconut source)
    __slots__ = ()  #26 (line in Coconut source)
    _coconut_is_data = True  #26 (line in Coconut source)
    __match_args__ = ('character', 'location')  #26 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #26 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #26 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #26 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #26 (line in Coconut source)
    def __eq__(self, other):  #26 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #26 (line in Coconut source)
    def __hash__(self):  #26 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #26 (line in Coconut source)
    if not TYPE_CHECKING:  #26 (line in Coconut source)
        character: str  #26 (line in Coconut source)
        location: SrcLocation  #26 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #26 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #26 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #26 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #26 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #26 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (character, location,) = _coconut.data_field_getters(2)  #26 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #26 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #26 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #26 (line in Coconut source)
        __iter_getitem__ = None  #26 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('character', 'location'))  #26 (line in Coconut source)
class StrError(_coconut_union_ParseError, _coconut.NamedTuple("StrError", [("message", 'str')]), _coconut.union_variant, Pretty):  #27 (line in Coconut source)
    __slots__ = ()  #27 (line in Coconut source)
    _coconut_is_data = True  #27 (line in Coconut source)
    __match_args__ = ('message',)  #27 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #27 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #27 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #27 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #27 (line in Coconut source)
    def __eq__(self, other):  #27 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #27 (line in Coconut source)
    def __hash__(self):  #27 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #27 (line in Coconut source)
    if not TYPE_CHECKING:  #27 (line in Coconut source)
        message: str  #27 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #27 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #27 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #27 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #27 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #27 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (message,) = _coconut.data_field_getters(1)  #27 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #27 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #27 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #27 (line in Coconut source)
        __iter_getitem__ = None  #27 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('message',))  #27 (line in Coconut source)

if TYPE_CHECKING:  #19 (line in Coconut source)
    ParseError: _coconut.typing.TypeAlias = UnexpectedToken | UnexpectedChar | StrError  #19 (line in Coconut source)
else:  #19 (line in Coconut source)
    _coconut_union_ParseError.__union_variants__ = (UnexpectedToken, UnexpectedChar, StrError)  #19 (line in Coconut source)
    _coconut_union_ParseError.__union__ = _coconut_union_ParseError  #19 (line in Coconut source)
    ParseError = _coconut_union_ParseError  #19 (line in Coconut source)

__all__ = ["ParseError", "StrError", "UnexpectedChar", "UnexpectedToken"]  #41 (line in Coconut source)
