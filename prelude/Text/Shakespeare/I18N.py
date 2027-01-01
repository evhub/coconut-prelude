#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x15c8cd4a

# Compiled with Coconut version 3.4.0-post_dev141
# This file was compiled from ../../../prelude-source/Text/Shakespeare/I18N.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Text.Shakespeare.I18N (the shakespeare package): an application's messages, in
any number of languages, from files of them.

messages/en.msg has a message on each line, whose variables have their types in
the main language's file:

    # a comment
    Welcome name@Text: Welcome, #{name}!
    EntryCount count@Int: There #{plural count "is" "are"} #{show count}

and messages/es.msg whichever of those have been translated:

    Welcome name: ¡Bienvenido, #{name}!

mkMessage finds them all, and makes a constructor for each message:

    Msg = mkMessage("App", "messages", "en", globals())
    renderMessage(app, ["es", "en"], Msg.MsgWelcome("Ana"))

In Haskell it's a splice that defines AppMessage and its constructors in the
module; here they're attributes of what it returns. ihamlet's templates have
messages in them, as _{MsgWelcome name}, which Msg's own names, vars(Msg), make
available.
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



if TYPE_CHECKING:  #27 (line in Coconut source)
    import typing as T  #27 (line in Coconut source)
else:  #27 (line in Coconut source)
    try:  #27 (line in Coconut source)
        T = _coconut.typing  #27 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #27 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #27 (line in Coconut source)
from pathlib import Path  #28 (line in Coconut source)

from prelude.base.deriving import constructors_of  #30 (line in Coconut source)
from prelude.base.instances import defines  #31 (line in Coconut source)
from prelude.base.instances import method  #31 (line in Coconut source)
from prelude.base.instances import noInstance  #31 (line in Coconut source)
from prelude.base.types import Just  #32 (line in Coconut source)
from prelude.base.types import Left  #32 (line in Coconut source)
from prelude.base.types import Maybe  #32 (line in Coconut source)
from prelude.base.types import Nothing  #32 (line in Coconut source)
from prelude.base.types import nothing  #32 (line in Coconut source)
from prelude.base.types import Right  #32 (line in Coconut source)
from prelude.base.types import either  #32 (line in Coconut source)
from prelude.base.types import error  #32 (line in Coconut source)
from prelude.Text.Parsec import eof  #42 (line in Coconut source)
from prelude.Text.Parsec import many  #42 (line in Coconut source)
from prelude.Text.Parsec import many1  #42 (line in Coconut source)
from prelude.Text.Parsec import noneOf  #42 (line in Coconut source)
from prelude.Text.Parsec import parse  #42 (line in Coconut source)
from prelude.base.operators import _coconut_op_U3c_U2a  #43 (line in Coconut source)
from prelude.base.operators import _coconut_op_U3c_U7c_U3e  #43 (line in Coconut source)
from prelude.Text.Shakespeare.Base import Deref  #44 (line in Coconut source)
from prelude.Text.Shakespeare.Base import Scope  #44 (line in Coconut source)
from prelude.Text.Shakespeare.Base import derefValue  #44 (line in Coconut source)
from prelude.Text.Shakespeare.Base import extended  #44 (line in Coconut source)
from prelude.Text.Shakespeare.Base import make_scope  #44 (line in Coconut source)
from prelude.Text.Shakespeare.Base import parseHash  #44 (line in Coconut source)
from prelude.Text.Shakespeare.Base import read_template  #44 (line in Coconut source)
from prelude.util import field_names  #53 (line in Coconut source)


#: type Lang = Text
if TYPE_CHECKING:  #57 (line in Coconut source)
    Lang = _coconut.TypeAliasType("Lang", 'str')  # type: _coconut.typing.TypeAlias  #57 (line in Coconut source)
else:  #57 (line in Coconut source)
    Lang = _coconut_type_alias('Lang', 'str', _coconut.globals())  #57 (line in Coconut source)



if TYPE_CHECKING:  #60 (line in Coconut source)
    @_coconut_tco  #60 (line in Coconut source)
    def toMessage(x: T.Any) -> str:  #60 (line in Coconut source)
        """
    toMessage :: ToMessage a => a -> Text
    """  #60 (line in Coconut source)

        _coconut_case_x_0 = x  #65 (line in Coconut source)
        if (defines)(_coconut_case_x_0, "__toMessage__"):  #65 (line in Coconut source)
            return method(_coconut_case_x_0, "__toMessage__")()  #65 (line in Coconut source)
        if _coconut.isinstance(x, str):  #66 (line in Coconut source)
            s = _coconut_sentinel  #66 (line in Coconut source)
            return s  #66 (line in Coconut source)
        _coconut_case_x_1 = _coconut_sentinel  #67 (line in Coconut source)
        return noInstance("ToMessage", _coconut_case_x_1)  #67 (line in Coconut source)


else:  #60 (line in Coconut source)
    @_coconut_tco  #60 (line in Coconut source)
    @_coconut_match_params('0 x', {"x": 'T.Any', "return": 'str'})  #60 (line in Coconut source)
    def toMessage(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #60 (line in Coconut source)
        """
    toMessage :: ToMessage a => a -> Text
    """  #60 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #60 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #60 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #60 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #60 (line in Coconut source)
        if not _coconut_match_check_0:  #65 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #65 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #65 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #65 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_0  #65 (line in Coconut source)
                if not _coconut_match_kwargs:  #65 (line in Coconut source)
                    _coconut_match_check_0 = True  #65 (line in Coconut source)
            if _coconut_match_check_0:  #65 (line in Coconut source)
                x = _coconut_match_set_name_x  #65 (line in Coconut source)
                if (defines)(x, "__toMessage__"):  #65 (line in Coconut source)

                    return _coconut_tail_call_of(method(x, "__toMessage__"))()  #65 (line in Coconut source)
                else:  #65 (line in Coconut source)
                    _coconut_match_check_0 = False  #65 (line in Coconut source)

        if not _coconut_match_check_0:  #66 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #66 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("s" in _coconut_match_kwargs)):  #66 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("s")  #66 (line in Coconut source)
                if (_coconut.isinstance)(_coconut_match_temp_1, str):  #66 (line in Coconut source)
                    _coconut_match_set_name_s = _coconut_match_temp_1  #66 (line in Coconut source)
                    if not _coconut_match_kwargs:  #66 (line in Coconut source)
                        _coconut_match_check_0 = True  #66 (line in Coconut source)
            if _coconut_match_check_0:  #66 (line in Coconut source)
                s = _coconut_match_set_name_s  #66 (line in Coconut source)

                return s  #66 (line in Coconut source)

        if not _coconut_match_check_0:  #67 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #67 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #67 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #67 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_2  #67 (line in Coconut source)
                if not _coconut_match_kwargs:  #67 (line in Coconut source)
                    _coconut_match_check_0 = True  #67 (line in Coconut source)
            if _coconut_match_check_0:  #67 (line in Coconut source)
                x = _coconut_match_set_name_x  #67 (line in Coconut source)

                return _coconut_tail_call_of(noInstance)("ToMessage", x)  #67 (line in Coconut source)



        if _coconut_match_check_0 is False:  #60 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def toMessage', _coconut_match_args, _coconut_match_kwargs)  #60 (line in Coconut source)




if TYPE_CHECKING:  #70 (line in Coconut source)
    @_coconut_tco  #70 (line in Coconut source)
    def renderMessage(master: T.Any, langs: _coconut.typing.Sequence[Lang], message: T.Any) -> str:  #70 (line in Coconut source)
        """
    renderMessage :: RenderMessage master message => master -> [Lang] -> message -> Text
    -- a message in the first of the languages that it's been translated to, or
    --  else in the main one
    """  #70 (line in Coconut source)

        _coconut_case_master_0 = master  #77 (line in Coconut source)
        _coconut_case_m_0 = message  #77 (line in Coconut source)
        if (defines)(_coconut_case_m_0, "__renderMessage__"):  #77 (line in Coconut source)
            return method(_coconut_case_m_0, "__renderMessage__")(_coconut_case_master_0, langs)  #78 (line in Coconut source)
        if _coconut.isinstance(message, str):  #79 (line in Coconut source)
            s = _coconut_sentinel  #79 (line in Coconut source)
            return s  #79 (line in Coconut source)
        _coconut_case_m_1 = _coconut_sentinel  #80 (line in Coconut source)
        return noInstance("RenderMessage", _coconut_case_m_1)  #80 (line in Coconut source)


else:  #70 (line in Coconut source)
    @_coconut_tco  #70 (line in Coconut source)
    @_coconut_match_params('3 master, langs, message', {"master": 'T.Any', "langs": '_coconut.typing.Sequence[Lang]', "message": 'T.Any', "return": 'str'})  #70 (line in Coconut source)
    def renderMessage(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #70 (line in Coconut source)
        """
    renderMessage :: RenderMessage master message => master -> [Lang] -> message -> Text
    -- a message in the first of the languages that it's been translated to, or
    --  else in the main one
    """  #70 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #70 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #70 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #70 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #70 (line in Coconut source)
        if not _coconut_match_check_1:  #77 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #77 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("master" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("langs" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("m" in _coconut_match_kwargs)):  #77 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("master")  #77 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("langs")  #77 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("m")  #77 (line in Coconut source)
                _coconut_match_set_name_master = _coconut_match_temp_3  #77 (line in Coconut source)
                _coconut_match_set_name_langs = _coconut_match_temp_4  #77 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_match_temp_5  #77 (line in Coconut source)
                if not _coconut_match_kwargs:  #77 (line in Coconut source)
                    _coconut_match_check_1 = True  #77 (line in Coconut source)
            if _coconut_match_check_1:  #77 (line in Coconut source)
                master = _coconut_match_set_name_master  #77 (line in Coconut source)
                langs = _coconut_match_set_name_langs  #77 (line in Coconut source)
                m = _coconut_match_set_name_m  #77 (line in Coconut source)
                if (defines)(m, "__renderMessage__"):  #77 (line in Coconut source)

                    return _coconut_tail_call_of(method(m, "__renderMessage__"))(master, langs)  #78 (line in Coconut source)
                else:  #77 (line in Coconut source)
                    _coconut_match_check_1 = False  #77 (line in Coconut source)

        if not _coconut_match_check_1:  #79 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #79 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("s" in _coconut_match_kwargs)):  #79 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("s")  #79 (line in Coconut source)
                if (_coconut.isinstance)(_coconut_match_temp_6, str):  #79 (line in Coconut source)
                    _coconut_match_set_name_s = _coconut_match_temp_6  #79 (line in Coconut source)
                    if not _coconut_match_kwargs:  #79 (line in Coconut source)
                        _coconut_match_check_1 = True  #79 (line in Coconut source)
            if _coconut_match_check_1:  #79 (line in Coconut source)
                s = _coconut_match_set_name_s  #79 (line in Coconut source)

                return s  #79 (line in Coconut source)

        if not _coconut_match_check_1:  #80 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #80 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("m" in _coconut_match_kwargs)):  #80 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("m")  #80 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_match_temp_7  #80 (line in Coconut source)
                if not _coconut_match_kwargs:  #80 (line in Coconut source)
                    _coconut_match_check_1 = True  #80 (line in Coconut source)
            if _coconut_match_check_1:  #80 (line in Coconut source)
                m = _coconut_match_set_name_m  #80 (line in Coconut source)

                return _coconut_tail_call_of(noInstance)("RenderMessage", m)  #80 (line in Coconut source)



        if _coconut_match_check_1 is False:  #70 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def renderMessage', _coconut_match_args, _coconut_match_kwargs)  #70 (line in Coconut source)




class SomeMessage(_coconut.NamedTuple("SomeMessage", [("message", 'T.Any')])):  #83 (line in Coconut source)
    """
    data SomeMessage master = forall msg. RenderMessage master msg => SomeMessage msg
    """  #86 (line in Coconut source)

    __slots__ = ()  #83 (line in Coconut source)
    _coconut_is_data = True  #83 (line in Coconut source)
    __match_args__ = ('message',)  #83 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #83 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #83 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #83 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #83 (line in Coconut source)
    def __eq__(self, other):  #83 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #83 (line in Coconut source)
    def __hash__(self):  #83 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #83 (line in Coconut source)
    if not TYPE_CHECKING:  #83 (line in Coconut source)
        message: T.Any  #83 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #83 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #83 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #83 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #83 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #83 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (message,) = _coconut.data_field_getters(1)  #83 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #83 (line in Coconut source)

    @_coconut_tco  #88 (line in Coconut source)
    def __renderMessage__(self, master: T.Any, langs: _coconut.typing.Sequence[Lang]) -> str:  #88 (line in Coconut source)
        return _coconut_tail_call_of(renderMessage)(master, langs, self.message)  #89 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('message',))  #89 (line in Coconut source)

class MakeMessageOpts(_coconut.NamedTuple("MakeMessageOpts", [("mmGenType", 'bool'), ("mmConPrefix", 'str'), ("mmTypeSuffix", 'str'), ("mmUseRecordCons", 'bool')])):  #92 (line in Coconut source)
    """
    data MakeMessageOpts = MkMakeMessageOpts
        { mmGenType :: Bool
        , mmConPrefix :: String
        , mmTypeSuffix :: String
        , mmUseRecordCons :: Bool
        }
    -- whether to make constructors, what comes before the messages' names in
    --  theirs and after the type's in its own, and whether their fields have
    --  long names (appMessageName) or the variables' own
    """  #108 (line in Coconut source)


    #: defMakeMessageOpts :: MakeMessageOpts
    __slots__ = ()  #92 (line in Coconut source)
    _coconut_is_data = True  #92 (line in Coconut source)
    __match_args__ = ('mmGenType', 'mmConPrefix', 'mmTypeSuffix', 'mmUseRecordCons')  #92 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #92 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #92 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #92 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #92 (line in Coconut source)
    def __eq__(self, other):  #92 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #92 (line in Coconut source)
    def __hash__(self):  #92 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #92 (line in Coconut source)
    if not TYPE_CHECKING:  #92 (line in Coconut source)
        mmGenType: bool  #92 (line in Coconut source)
        mmConPrefix: str  #92 (line in Coconut source)
        mmTypeSuffix: str  #92 (line in Coconut source)
        mmUseRecordCons: bool  #92 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #92 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #92 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #92 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #92 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #92 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (mmGenType, mmConPrefix, mmTypeSuffix, mmUseRecordCons,) = _coconut.data_field_getters(4)  #92 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #92 (line in Coconut source)
    def __new__(cls,  #92 (line in Coconut source)
        mmGenType: bool=True,  #93 (line in Coconut source)
        mmConPrefix: str="Msg",  #94 (line in Coconut source)
        mmTypeSuffix: str="Message",  #95 (line in Coconut source)
        mmUseRecordCons: bool=True):  #96 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (mmGenType, mmConPrefix, mmTypeSuffix, mmUseRecordCons))  #92 (line in Coconut source)
    if not TYPE_CHECKING:  #92 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1], 2: __new__.__defaults__[2], 3: __new__.__defaults__[3]}  #92 (line in Coconut source)
        _field_defaults = {"mmGenType": __new__.__defaults__[0], "mmConPrefix": __new__.__defaults__[1], "mmTypeSuffix": __new__.__defaults__[2], "mmUseRecordCons": __new__.__defaults__[3]}  #92 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('mmGenType', 'mmConPrefix', 'mmTypeSuffix', 'mmUseRecordCons'))  #92 (line in Coconut source)

defMakeMessageOpts = MakeMessageOpts()  #112 (line in Coconut source)


@_coconut_tco  #115 (line in Coconut source)
def setGenType(x: bool, opts: MakeMessageOpts) -> MakeMessageOpts:  #115 (line in Coconut source)
    """
    setGenType :: Bool -> MakeMessageOpts -> MakeMessageOpts
    """  #118 (line in Coconut source)
    return _coconut_tail_call_of(opts._replace)(mmGenType=x)  #119 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setGenType)  #115 (line in Coconut source)


@_coconut_tco  #122 (line in Coconut source)
def setConPrefix(x: str, opts: MakeMessageOpts) -> MakeMessageOpts:  #122 (line in Coconut source)
    """
    setConPrefix :: String -> MakeMessageOpts -> MakeMessageOpts
    """  #125 (line in Coconut source)
    return _coconut_tail_call_of(opts._replace)(mmConPrefix=x)  #126 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setConPrefix)  #122 (line in Coconut source)


@_coconut_tco  #129 (line in Coconut source)
def setTypeSuffix(x: str, opts: MakeMessageOpts) -> MakeMessageOpts:  #129 (line in Coconut source)
    """
    setTypeSuffix :: String -> MakeMessageOpts -> MakeMessageOpts
    """  #132 (line in Coconut source)
    return _coconut_tail_call_of(opts._replace)(mmTypeSuffix=x)  #133 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setTypeSuffix)  #129 (line in Coconut source)


@_coconut_tco  #136 (line in Coconut source)
def setUseRecordCons(x: bool, opts: MakeMessageOpts) -> MakeMessageOpts:  #136 (line in Coconut source)
    """
    setUseRecordCons :: Bool -> MakeMessageOpts -> MakeMessageOpts
    """  #139 (line in Coconut source)
    return _coconut_tail_call_of(opts._replace)(mmUseRecordCons=x)  #140 (line in Coconut source)


# Files of messages:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setUseRecordCons)  #136 (line in Coconut source)


class _Def(_coconut.NamedTuple("_Def", [("constr", 'str'), ("variables", '_coconut.typing.Sequence[(_coconut.typing.Tuple[str, Maybe[str]])]'), ("content", '_coconut.typing.Sequence[(_coconut.typing.Union[str, _Shown])]')])):  #146 (line in Coconut source)
    """data Def = Def { constr :: String, vars :: [(String, Maybe String)], content :: [Content] }"""  #151 (line in Coconut source)


    __slots__ = ()  #146 (line in Coconut source)
    _coconut_is_data = True  #146 (line in Coconut source)
    __match_args__ = ('constr', 'variables', 'content')  #146 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #146 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #146 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #146 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #146 (line in Coconut source)
    def __eq__(self, other):  #146 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #146 (line in Coconut source)
    def __hash__(self):  #146 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #146 (line in Coconut source)
    if not TYPE_CHECKING:  #146 (line in Coconut source)
        constr: str  #146 (line in Coconut source)
        variables: _coconut.typing.Sequence[(_coconut.typing.Tuple[str, Maybe[str]])]  #146 (line in Coconut source)
        content: _coconut.typing.Sequence[(_coconut.typing.Union[str, _Shown])]  #146 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #146 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #146 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #146 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #146 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #146 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (constr, variables, content,) = _coconut.data_field_getters(3)  #146 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #146 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('constr', 'variables', 'content'))  #146 (line in Coconut source)

class _Shown(_coconut.NamedTuple("_Shown", [("deref", 'Deref')])):  #154 (line in Coconut source)
    """An expression in a message."""  #155 (line in Coconut source)


    __slots__ = ()  #154 (line in Coconut source)
    _coconut_is_data = True  #154 (line in Coconut source)
    __match_args__ = ('deref',)  #154 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #154 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #154 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #154 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #154 (line in Coconut source)
    def __eq__(self, other):  #154 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #154 (line in Coconut source)
    def __hash__(self):  #154 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #154 (line in Coconut source)
    if not TYPE_CHECKING:  #154 (line in Coconut source)
        deref: Deref  #154 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #154 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #154 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #154 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #154 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #154 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (deref,) = _coconut.data_field_getters(1)  #154 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #154 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('deref',))  #154 (line in Coconut source)

def _languages(folder: Path) -> T.Dict[Lang, _coconut.typing.Sequence[_Def]]:  #158 (line in Coconut source)
    """Each language's messages: those in en.msg, and in any file in en/."""  #159 (line in Coconut source)
    return dict(  #160 (line in Coconut source)
        ((lang, [d for _, defs in found for d in defs])  #161 (line in Coconut source)
        for lang, found in collectby(  #162 (line in Coconut source)
            _coconut.operator.itemgetter((0)), [  #163 (line in Coconut source)
                found  #165 (line in Coconut source)
                for path in sorted(folder.iterdir())  #166 (line in Coconut source)
                for found in _language(path)]  #167 (line in Coconut source)
        ).items()))  #169 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_languages)  #158 (line in Coconut source)


def _language(path: Path) -> _coconut.typing.Sequence[(_coconut.typing.Tuple[Lang, _coconut.typing.Sequence[_Def]])]:  #173 (line in Coconut source)
    return ([(path.stem, _messages(path)),]  #174 (line in Coconut source)
        if path.is_file() and path.suffix == ".msg"  #175 (line in Coconut source)
        else [(path.name, _messages(file)) for file in sorted(path.rglob("*.msg"))]  #176 (line in Coconut source)
        if path.is_dir()  #177 (line in Coconut source)
        else [])  #178 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_language)  #173 (line in Coconut source)


def _messages(path: Path) -> _coconut.typing.Sequence[_Def]:  #182 (line in Coconut source)
    return [_message(line)  #183 (line in Coconut source)
        for line in map(((lambda _coconut_obj: _coconut_obj.strip()) if TYPE_CHECKING else _coconut.operator.methodcaller("strip")), read_template(str(path)).split("\n"))  #184 (line in Coconut source)
        if line and not line.startswith("#")]  #185 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_messages)  #182 (line in Coconut source)


@_coconut_tco  #189 (line in Coconut source)
def _message(line: str) -> _Def:  #189 (line in Coconut source)
    names, colon, text = line.partition(":")  #190 (line in Coconut source)
    if not colon:  #191 (line in Coconut source)
        return _coconut_tail_call_of(error)("Missing colon: " + line)  #192 (line in Coconut source)
    _coconut_case_match_to_0 = names.split()  #193 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #194 (line in Coconut source)
    if TYPE_CHECKING:  #194 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_0,)))  #194 (line in Coconut source)
        _coconut_match_set_name_constr = _coconut.unmatched  #194 (line in Coconut source)
        _coconut_match_set_name_variables = _coconut.unmatched  #194 (line in Coconut source)
        constr = _coconut.unmatched  #194 (line in Coconut source)
        variables = _coconut.unmatched  #194 (line in Coconut source)
    if (not TYPE_CHECKING and _coconut_type(_coconut_case_match_to_0) in _coconut_iterable_types or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Iterable) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_0, "ndim", 1) != 0)):  #194 (line in Coconut source)
        _coconut_match_temp_8 = _coconut.list(_coconut_case_match_to_0) if TYPE_CHECKING or _coconut_type(_coconut_case_match_to_0) is not _coconut.list else _coconut_case_match_to_0  #194 (line in Coconut source)
        if _coconut.len(_coconut_match_temp_8) >= 1:  #194 (line in Coconut source)
            _coconut_match_set_name_constr = _coconut_match_temp_8[0]  #194 (line in Coconut source)
            _coconut_match_temp_9 = _coconut_match_temp_8[1:]  #194 (line in Coconut source)
            _coconut_match_set_name_variables = _coconut_match_temp_9  #194 (line in Coconut source)
            _coconut_case_match_check_0 = True  #194 (line in Coconut source)
    if _coconut_case_match_check_0:  #194 (line in Coconut source)
        constr = _coconut_match_set_name_constr  #194 (line in Coconut source)
        variables = _coconut_match_set_name_variables  #194 (line in Coconut source)
    if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and (not _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types))):  #194 (line in Coconut source)
        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case [constr, *variables]\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #194 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #194 (line in Coconut source)
        return _Def(constr, [_variable(v) for v in variables], _text(text.lstrip()))  #195 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #196 (line in Coconut source)
        return _coconut_tail_call_of(error)("Missing constructor: " + line)  #197 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_message)  #189 (line in Coconut source)


def _variable(s: str) -> (_coconut.typing.Tuple[str, Maybe[str]]):  #200 (line in Coconut source)
    _coconut_where_name_0, _coconut_where_at_sign_0, _coconut_where_tp_0 = s.partition("@")  #202 (line in Coconut source)


    return (_coconut_where_name_0, Just(_coconut_where_tp_0) if _coconut_where_at_sign_0 else nothing)  #201 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_variable)  #200 (line in Coconut source)


@_coconut_tco  #205 (line in Coconut source)
def _text(s: str) -> _coconut.typing.Sequence[(_coconut.typing.Union[str, _Shown])]:  #205 (line in Coconut source)
    _coconut_where_piece_0 = (_coconut_op_U3c_U7c_U3e)(many1(noneOf("#")).__fmap__("".join), parseHash.__fmap__(  #210 (line in Coconut source)
        _coconut_lambda_partial(either, ident, lambda x: _Shown(x))))  #211 (line in Coconut source)


    _coconut_case_match_to_1 = parse((_coconut_op_U3c_U2a)(many(_coconut_where_piece_0), eof), s, s)  #206 (line in Coconut source)
    _coconut_case_match_check_1 = False  # type: _coconut.bool  #207 (line in Coconut source)
    if TYPE_CHECKING:  #207 (line in Coconut source)
        _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #207 (line in Coconut source)
        _coconut_match_set_name_pieces = _coconut.unmatched  #207 (line in Coconut source)
        pieces = _coconut.unmatched  #207 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_1, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right)):  #207 (line in Coconut source)
        _coconut_match_temp_10 = _coconut_match_fields(_coconut_case_match_to_1, Right, 'Right', 1)  # type: _coconut_matched_fields  #207 (line in Coconut source)
        if _coconut_match_temp_10 is not None:  #207 (line in Coconut source)
            _coconut_match_set_name_pieces = _coconut_match_temp_10[0]  #207 (line in Coconut source)
            _coconut_case_match_check_1 = True  #207 (line in Coconut source)
    if _coconut_case_match_check_1:  #207 (line in Coconut source)
        pieces = _coconut_match_set_name_pieces  #207 (line in Coconut source)
    if _coconut_case_match_check_1 is True:  #207 (line in Coconut source)
        return pieces  #207 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #208 (line in Coconut source)
        if TYPE_CHECKING:  #208 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #208 (line in Coconut source)
            _coconut_match_set_name_err = _coconut.unmatched  #208 (line in Coconut source)
            err = _coconut.unmatched  #208 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, Left if TYPE_CHECKING or _coconut_type(Left) is _coconut_type else _coconut_checkable(Left)):  #208 (line in Coconut source)
            _coconut_match_temp_11 = _coconut_match_fields(_coconut_case_match_to_1, Left, 'Left', 1)  # type: _coconut_matched_fields  #208 (line in Coconut source)
            if _coconut_match_temp_11 is not None:  #208 (line in Coconut source)
                _coconut_match_set_name_err = _coconut_match_temp_11[0]  #208 (line in Coconut source)
                _coconut_case_match_check_1 = True  #208 (line in Coconut source)
        if _coconut_case_match_check_1:  #208 (line in Coconut source)
            err = _coconut_match_set_name_err  #208 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #208 (line in Coconut source)
            return _coconut_tail_call_of(error)(str(err))  #208 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #206 (line in Coconut source)
        if TYPE_CHECKING:  #206 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #206 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_1, _coconut.unhandled_data_type(Right, 1)[0] or Right) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.unhandled_data_type(Left, 1)[0] or Left):  #206 (line in Coconut source)
                _coconut.match_already_handled()  #206 (line in Coconut source)
            else:  #206 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_1)  #206 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_1)  #206 (line in Coconut source)

    raise _coconut_MatchError('match parse(many(piece) <* eof, s, s):', _coconut_case_match_to_1)  #206 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_text)  #205 (line in Coconut source)


@_coconut_tco  #215 (line in Coconut source)
def _check(main: T.Mapping[str, _Def], found: _Def) -> _Def:  #215 (line in Coconut source)
    """checkDef: that a translation has the main language's variables."""  #216 (line in Coconut source)
    if found.constr not in main:  #217 (line in Coconut source)
        return _coconut_tail_call_of(error)("Extra message constructor: " + found.constr)  #218 (line in Coconut source)
    expected = main[found.constr].variables  #219 (line in Coconut source)
    if len(expected) != len(found.variables):  #220 (line in Coconut source)
        return _coconut_tail_call_of(error)("Mismatched variable count: " + found.constr)  #221 (line in Coconut source)
    if [name for name, _ in expected] != [name for name, _ in found.variables]:  #222 (line in Coconut source)
        return _coconut_tail_call_of(error)("Mismatched variable names: " + found.constr)  #223 (line in Coconut source)
    if any(  #224 (line in Coconut source)
        ((isinstance)(tp, Just) and tp != main_tp  #225 (line in Coconut source)
        for (_, main_tp), (_, tp) in zip(expected, found.variables))):  #226 (line in Coconut source)
        return _coconut_tail_call_of(error)("Mismatched variable types: " + found.constr)  #228 (line in Coconut source)
    return found  #229 (line in Coconut source)


# Making their types:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_check)  #215 (line in Coconut source)


@_coconut_tco  #235 (line in Coconut source)
def mkMessageOpts(  #235 (line in Coconut source)
    opts: MakeMessageOpts,  #236 (line in Coconut source)
    master: str,  #237 (line in Coconut source)
    dt: T.Any,  #238 (line in Coconut source)
    folder: str,  #239 (line in Coconut source)
    lang: Lang, /,  #240 (line in Coconut source)
    *scopes: Scope,  #242 (line in Coconut source)
    **names: T.Any  #243 (line in Coconut source)
    ) -> T.Any:  #244 (line in Coconut source)
    """
    mkMessageOpts :: MakeMessageOpts -> String -> String -> FilePath -> Lang -> Q [Dec]
    """  #247 (line in Coconut source)
    languages = _languages(Path(folder))  #248 (line in Coconut source)
    if lang not in languages:  #249 (line in Coconut source)
        return _coconut_tail_call_of(error)("Did not find main language file: " + lang)  #250 (line in Coconut source)
    main = {d.constr: d for d in languages[lang]}  #251 (line in Coconut source)
    for_missing = [  #252 (line in Coconut source)
        (d.constr, name)  #253 (line in Coconut source)
        for d in main.values()  #254 (line in Coconut source)
        for name, tp in d.variables  #255 (line in Coconut source)
        if (isinstance)(tp, Nothing)]  #256 (line in Coconut source)
    if for_missing:  #258 (line in Coconut source)
        return _coconut_tail_call_of(error)(f"Main language missing type for {for_missing[0]}")  #259 (line in Coconut source)
    table = {  #260 (line in Coconut source)
        name: {d.constr: _check(main, d) for d in defs}  #261 (line in Coconut source)
        for name, defs in languages.items()}  #262 (line in Coconut source)
    return _coconut_tail_call_of(_declared)(opts, dt, table, lang, make_scope(scopes, names))  #264 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mkMessageOpts)  #235 (line in Coconut source)


if TYPE_CHECKING:  #267 (line in Coconut source)
    _Table = _coconut.TypeAliasType("_Table", 'T.Mapping[Lang, T.Mapping[str, _Def]]')  # type: _coconut.typing.TypeAlias  #267 (line in Coconut source)
else:  #267 (line in Coconut source)
    _Table = _coconut_type_alias('_Table', 'T.Mapping[Lang, T.Mapping[str, _Def]]', _coconut.globals())  #267 (line in Coconut source)



if TYPE_CHECKING:  #270 (line in Coconut source)
    @_coconut_tco  #270 (line in Coconut source)
    def _declared(opts: MakeMessageOpts, dt: T.Any, table: _Table, lang: Lang, scope: Scope) -> T.Any:  #270 (line in Coconut source)
        """
    The type of the messages: a new one, by its name, or one that there is,
    which gets to render itself.
    """  #270 (line in Coconut source)

        if _coconut.isinstance(dt, str):  #282 (line in Coconut source)
            _coconut_case_name_0 = dt  #282 (line in Coconut source)
            base = type(  #283 (line in Coconut source)
                _coconut_case_name_0.split(" ")[0] + opts.mmTypeSuffix, (), {  #284 (line in Coconut source)
                    "__slots__": (),  #287 (line in Coconut source)
                    "__renderMessage__": _renderer(opts, table, lang, scope)})  #288 (line in Coconut source)
            consume(  #291 (line in Coconut source)
                (setattr(base, *_constructor(opts, _coconut_case_name_0.split(" ")[0], base, d))  #292 (line in Coconut source)
                for d in table[lang].values()))  #293 (line in Coconut source)
            return base  #295 (line in Coconut source)
        tp = dt  #296 (line in Coconut source)
        made = {c.__name__ for c in constructors_of(tp)}  #297 (line in Coconut source)
        missing = [  #298 (line in Coconut source)
            opts.mmConPrefix + name  #299 (line in Coconut source)
            for name in table[lang]  #300 (line in Coconut source)
            if opts.mmConPrefix + name not in made]  #301 (line in Coconut source)
        if missing:  #303 (line in Coconut source)
            return error("Data constructor not in scope: " + missing[0])  #304 (line in Coconut source)
        setattr(tp, "__renderMessage__", _renderer(opts, table, lang, scope))  #305 (line in Coconut source)
        return tp  #306 (line in Coconut source)


else:  #270 (line in Coconut source)
    @_coconut_tco  #270 (line in Coconut source)
    @_coconut_match_params('2 opts, dt, table, lang, scope', {"opts": 'MakeMessageOpts', "dt": 'T.Any', "table": '_Table', "lang": 'Lang', "scope": 'Scope', "return": 'T.Any'})  #270 (line in Coconut source)
    def _declared(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #270 (line in Coconut source)
        """
    The type of the messages: a new one, by its name, or one that there is,
    which gets to render itself.
    """  #270 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #270 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #270 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #270 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #270 (line in Coconut source)
        if not _coconut_match_check_2:  #282 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #282 (line in Coconut source)
            if _coconut_match_args_len == 5 and not _coconut_match_kwargs or (_coconut_match_args_len <= 5) and ((_coconut_match_args_len > 0) != ("opts" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("name" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("table" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("lang" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 4) != ("scope" in _coconut_match_kwargs)):  #282 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("opts")  #282 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("name")  #282 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("table")  #282 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("lang")  #282 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_match_args[4] if _coconut_match_args_len > 4 else _coconut_match_kwargs.pop("scope")  #282 (line in Coconut source)
                _coconut_match_set_name_opts = _coconut_match_temp_12  #282 (line in Coconut source)
                _coconut_match_set_name_table = _coconut_match_temp_14  #282 (line in Coconut source)
                _coconut_match_set_name_lang = _coconut_match_temp_15  #282 (line in Coconut source)
                _coconut_match_set_name_scope = _coconut_match_temp_16  #282 (line in Coconut source)
                if (_coconut.isinstance)(_coconut_match_temp_13, str):  #282 (line in Coconut source)
                    _coconut_match_set_name_name = _coconut_match_temp_13  #282 (line in Coconut source)
                    if not _coconut_match_kwargs:  #282 (line in Coconut source)
                        _coconut_match_check_2 = True  #282 (line in Coconut source)
            if _coconut_match_check_2:  #282 (line in Coconut source)
                opts = _coconut_match_set_name_opts  #282 (line in Coconut source)
                name = _coconut_match_set_name_name  #282 (line in Coconut source)
                table = _coconut_match_set_name_table  #282 (line in Coconut source)
                lang = _coconut_match_set_name_lang  #282 (line in Coconut source)
                scope = _coconut_match_set_name_scope  #282 (line in Coconut source)

                base = type(  #283 (line in Coconut source)
                    name.split(" ")[0] + opts.mmTypeSuffix, (), {  #284 (line in Coconut source)
                        "__slots__": (),  #287 (line in Coconut source)
                        "__renderMessage__": _renderer(opts, table, lang, scope)})  #288 (line in Coconut source)
                consume(  #291 (line in Coconut source)
                    (setattr(base, *_constructor(opts, name.split(" ")[0], base, d))  #292 (line in Coconut source)
                    for d in table[lang].values()))  #293 (line in Coconut source)
                return base  #295 (line in Coconut source)

        if not _coconut_match_check_2:  #296 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #296 (line in Coconut source)
            if _coconut_match_args_len == 5 and not _coconut_match_kwargs or (_coconut_match_args_len <= 5) and ((_coconut_match_args_len > 0) != ("opts" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("tp" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("table" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("lang" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 4) != ("scope" in _coconut_match_kwargs)):  #296 (line in Coconut source)
                _coconut_match_temp_17 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("opts")  #296 (line in Coconut source)
                _coconut_match_temp_18 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("tp")  #296 (line in Coconut source)
                _coconut_match_temp_19 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("table")  #296 (line in Coconut source)
                _coconut_match_temp_20 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("lang")  #296 (line in Coconut source)
                _coconut_match_temp_21 = _coconut_match_args[4] if _coconut_match_args_len > 4 else _coconut_match_kwargs.pop("scope")  #296 (line in Coconut source)
                _coconut_match_set_name_opts = _coconut_match_temp_17  #296 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_temp_18  #296 (line in Coconut source)
                _coconut_match_set_name_table = _coconut_match_temp_19  #296 (line in Coconut source)
                _coconut_match_set_name_lang = _coconut_match_temp_20  #296 (line in Coconut source)
                _coconut_match_set_name_scope = _coconut_match_temp_21  #296 (line in Coconut source)
                if not _coconut_match_kwargs:  #296 (line in Coconut source)
                    _coconut_match_check_2 = True  #296 (line in Coconut source)
            if _coconut_match_check_2:  #296 (line in Coconut source)
                opts = _coconut_match_set_name_opts  #296 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #296 (line in Coconut source)
                table = _coconut_match_set_name_table  #296 (line in Coconut source)
                lang = _coconut_match_set_name_lang  #296 (line in Coconut source)
                scope = _coconut_match_set_name_scope  #296 (line in Coconut source)

                made = {c.__name__ for c in constructors_of(tp)}  #297 (line in Coconut source)
                missing = [  #298 (line in Coconut source)
                    opts.mmConPrefix + name  #299 (line in Coconut source)
                    for name in table[lang]  #300 (line in Coconut source)
                    if opts.mmConPrefix + name not in made]  #301 (line in Coconut source)
                if missing:  #303 (line in Coconut source)
                    return _coconut_tail_call_of(error)("Data constructor not in scope: " + missing[0])  #304 (line in Coconut source)
                setattr(tp, "__renderMessage__", _renderer(opts, table, lang, scope))  #305 (line in Coconut source)
                return tp  #306 (line in Coconut source)



        if _coconut_match_check_2 is False:  #270 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _declared', _coconut_match_args, _coconut_match_kwargs)  #270 (line in Coconut source)




def _constructor(opts: MakeMessageOpts, dt: str, base: type, d: _Def) -> (_coconut.typing.Tuple[str, type]):  #309 (line in Coconut source)
    _coconut_where_name_1 = opts.mmConPrefix + d.constr  #317 (line in Coconut source)
    _coconut_where_fields_0 = [  #318 (line in Coconut source)
        (_field_name(dt, v) if opts.mmUseRecordCons else v, T.Any)  #319 (line in Coconut source)
        for v, _ in d.variables]  #320 (line in Coconut source)


    return (_coconut_where_name_1, type(  #311 (line in Coconut source)
            _coconut_where_name_1,  #312 (line in Coconut source)
            (base, T.cast(T.Any, T.NamedTuple)(_coconut_where_name_1, _coconut_where_fields_0)),  #313 (line in Coconut source)
            {"__slots__": (), "__module__": __name__, "__qualname__": _coconut_where_name_1}))  #314 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_constructor)  #309 (line in Coconut source)


def _field_name(dt: str, variable: str) -> str:  #324 (line in Coconut source)
    return dt[:1].lower() + dt[1:] + "Message" + variable[:1].upper() + variable[1:]  #325 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_field_name)  #324 (line in Coconut source)


def _renderer(  #328 (line in Coconut source)
    opts: MakeMessageOpts,  #329 (line in Coconut source)
    table: _Table,  #330 (line in Coconut source)
    lang: Lang,  #331 (line in Coconut source)
    scope: Scope) -> _coconut.typing.Callable[[T.Any, T.Any, _coconut.typing.Sequence[Lang]], str]:  #332 (line in Coconut source)
    def render(self: T.Any, master: T.Any, langs: _coconut.typing.Sequence[Lang]) -> str:  #334 (line in Coconut source)
        name = type(self).__name__.removeprefix(opts.mmConPrefix)  #335 (line in Coconut source)
        d = next(  #336 (line in Coconut source)
            (table[found][name]  #337 (line in Coconut source)
            for found in (*langs, lang)  #338 (line in Coconut source)
            if name in table.get(found, {})))  #339 (line in Coconut source)
        inside = extended(  #341 (line in Coconut source)
            scope, {  #342 (line in Coconut source)
                v: getattr(self, field)  #344 (line in Coconut source)
                for (v, _), field in zip(d.variables, field_names(type(self)))})  #345 (line in Coconut source)
        return "".join(  #348 (line in Coconut source)
            [piece if (_coconut.isinstance)(piece, str) else toMessage(  #349 (line in Coconut source)
                derefValue(inside, piece.deref))  #350 (line in Coconut source)
            for piece in d.content])  #352 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(render, None, lambda: {"T": lambda: T, "_coconut": lambda: _coconut, "Lang": lambda: Lang, "str": lambda: str})  #334 (line in Coconut source)


    return render  #355 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_renderer)  #328 (line in Coconut source)


@_coconut_tco  #358 (line in Coconut source)
def mkMessage(  #358 (line in Coconut source)
    dt: str,  #359 (line in Coconut source)
    folder: str,  #360 (line in Coconut source)
    lang: Lang, /,  #361 (line in Coconut source)
    *scopes: Scope,  #363 (line in Coconut source)
    **names: T.Any  #364 (line in Coconut source)
    ) -> T.Any:  #365 (line in Coconut source)
    """
    mkMessage :: String -> FilePath -> Lang -> Q [Dec]
    -- the messages in a folder, whose main language is lang, for the type with
    --  the name dt; the rest are the names that the messages can use
    """  #370 (line in Coconut source)
    return _coconut_tail_call_of(mkMessageOpts)(defMakeMessageOpts, dt, dt, folder, lang, *scopes, **names)  #371 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mkMessage)  #358 (line in Coconut source)


@_coconut_tco  #374 (line in Coconut source)
def mkMessageFor(  #374 (line in Coconut source)
    master: str,  #375 (line in Coconut source)
    tp: T.Any,  #376 (line in Coconut source)
    folder: str,  #377 (line in Coconut source)
    lang: Lang, /,  #378 (line in Coconut source)
    *scopes: Scope,  #380 (line in Coconut source)
    **names: T.Any  #381 (line in Coconut source)
    ) -> type:  #382 (line in Coconut source)
    """
    mkMessageFor :: String -> String -> FilePath -> Lang -> Q [Dec]
    -- a translation of a type that there is already, whose constructors have
    --  the messages' names
    """  #387 (line in Coconut source)
    return _coconut_tail_call_of(mkMessageOpts)(  #388 (line in Coconut source)
        MakeMessageOpts(False, "", ""), master, tp, folder, lang, *scopes, **names)  #389 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mkMessageFor)  #374 (line in Coconut source)


@_coconut_tco  #393 (line in Coconut source)
def mkMessageVariant(  #393 (line in Coconut source)
    master: str,  #394 (line in Coconut source)
    tp: T.Any,  #395 (line in Coconut source)
    folder: str,  #396 (line in Coconut source)
    lang: Lang, /,  #397 (line in Coconut source)
    *scopes: Scope,  #399 (line in Coconut source)
    **names: T.Any  #400 (line in Coconut source)
    ) -> type:  #401 (line in Coconut source)
    """
    mkMessageVariant :: String -> String -> FilePath -> Lang -> Q [Dec]
    -- like mkMessageFor, for constructors that start with Msg
    """  #405 (line in Coconut source)
    return _coconut_tail_call_of(mkMessageOpts)(  #406 (line in Coconut source)
        MakeMessageOpts(False, "Msg", "Message"),  #407 (line in Coconut source)
        master,  #408 (line in Coconut source)
        tp,  #409 (line in Coconut source)
        folder,  #410 (line in Coconut source)
        lang,  #411 (line in Coconut source)
        *scopes,  #412 (line in Coconut source)
        **names)  #413 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mkMessageVariant)  #393 (line in Coconut source)


__all__ = [  #417 (line in Coconut source)
    "mkMessage",  #418 (line in Coconut source)
    "mkMessageFor",  #419 (line in Coconut source)
    "mkMessageVariant",  #420 (line in Coconut source)
    "renderMessage",  #421 (line in Coconut source)
    "toMessage",  #422 (line in Coconut source)
    "SomeMessage",  #423 (line in Coconut source)
    "Lang",  #424 (line in Coconut source)
    "mkMessageOpts",  #425 (line in Coconut source)
    "MakeMessageOpts",  #426 (line in Coconut source)
    "defMakeMessageOpts",  #427 (line in Coconut source)
    "setGenType",  #428 (line in Coconut source)
    "setConPrefix",  #429 (line in Coconut source)
    "setTypeSuffix",  #430 (line in Coconut source)
    "setUseRecordCons"]  #431 (line in Coconut source)
