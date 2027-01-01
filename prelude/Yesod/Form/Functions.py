#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x6870889c

# Compiled with Coconut version 3.4.0-post_dev142
# This file was compiled from ../../../prelude-source/Yesod/Form/Functions.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Yesod.Form.Functions: making forms of fields, showing them, and reading what
was sent.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev142', '39', True)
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
    from __coconut__ import TYPE_CHECKING, Expected, reduce, takewhile, dropwhile, tee, count, makedata, derive_data_methods, consume, process_map, thread_map, addpattern, recursive_generator, starmap, reiterable, scan, groupsof, memoize, zip_longest, override, flatten, ident, call, safe_call, flip, const, lift_apart, all_equal, collectby, mapreduce, multi_enumerate, cartesian_product, multiset, frozendict, sentinel, cycle, iterate, unfold, windowsof, and_then, and_then_await, async_map, py_bytes, py_chr, py_dict, py_hex, py_input, py_int, py_map, py_object, py_oct, py_open, py_print, py_range, py_str, py_super, py_zip, py_filter, py_reversed, py_enumerate, py_repr, py_breakpoint, py_min, py_max, py_sum, py_pow, py_round, py_isinstance, py_issubclass, MatchError, CoconutWarning, MYPY, enumerate, filter, isinstance, issubclass, map, max, min, reversed, zip, concurrent_map, datamaker, of, parallel_map, prepattern, recursive_iterator  # pyright: ignore[reportAssignmentType, reportWildcardImportFromLibrary]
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



import secrets as _secrets  #6 (line in Coconut source)
if TYPE_CHECKING:  #7 (line in Coconut source)
    import typing as T  #7 (line in Coconut source)
else:  #7 (line in Coconut source)
    try:  #7 (line in Coconut source)
        T = _coconut.typing  #7 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #7 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #7 (line in Coconut source)

from prelude.base.classes import bind  #9 (line in Coconut source)
from prelude.base.classes import fmap  #9 (line in Coconut source)
from prelude.base.classes import lift  #9 (line in Coconut source)
from prelude.base.classes import liftIO  #9 (line in Coconut source)
from prelude.base.classes import mappend  #9 (line in Coconut source)
from prelude.base.classes import pure  #9 (line in Coconut source)
from prelude.base.do_notation import do  #10 (line in Coconut source)
from prelude.base.types import Either  #11 (line in Coconut source)
from prelude.base.types import Just  #11 (line in Coconut source)
from prelude.base.types import Left  #11 (line in Coconut source)
from prelude.base.types import Maybe  #11 (line in Coconut source)
from prelude.base.types import Nothing  #11 (line in Coconut source)
from prelude.base.types import Right  #11 (line in Coconut source)
from prelude.base.types import Unit  #11 (line in Coconut source)
from prelude.base.types import either  #11 (line in Coconut source)
from prelude.base.types import maybe  #11 (line in Coconut source)
from prelude.base.types import nothing  #11 (line in Coconut source)
from prelude.Control.Monad import when  #23 (line in Coconut source)
from prelude.Control.Monad.Trans.RWS import RWST  #24 (line in Coconut source)
from prelude.Control.Monad.Trans.RWS import ask  #24 (line in Coconut source)
from prelude.Control.Monad.Trans.RWS import evalRWST  #24 (line in Coconut source)
from prelude.Control.Monad.Trans.RWS import get  #24 (line in Coconut source)
from prelude.Control.Monad.Trans.RWS import local  #24 (line in Coconut source)
from prelude.Control.Monad.Trans.RWS import mapRWST  #24 (line in Coconut source)
from prelude.Control.Monad.Trans.RWS import put  #24 (line in Coconut source)
from prelude.Control.Monad.Trans.RWS import runRWST  #24 (line in Coconut source)
from prelude.Control.Monad.Trans.RWS import tell  #24 (line in Coconut source)
from prelude.Control.Monad.Trans.Writer import runWriterT  #35 (line in Coconut source)
from prelude.Control.Monad.Trans.Writer import writer  #35 (line in Coconut source)
from prelude.Data.Aeson import decode  #36 (line in Coconut source)
from prelude.Data.Aeson import encode  #36 (line in Coconut source)
from prelude.Data.IORef import IORef  #37 (line in Coconut source)
from prelude.Data.IORef import modifyIORef  #37 (line in Coconut source)
from prelude.Data.IORef import newIORef  #37 (line in Coconut source)
from prelude.Data.IORef import readIORef  #37 (line in Coconut source)
from prelude.Data.Maybe import fromMaybe  #38 (line in Coconut source)
from prelude.Data.Maybe import isJust  #38 (line in Coconut source)
from prelude.Data.Maybe import listToMaybe  #38 (line in Coconut source)
from prelude.Network.Wai import Request  #39 (line in Coconut source)
from prelude.Text.Blaze.Html import Html  #40 (line in Coconut source)
from prelude.Text.Blaze.Html import toHtml  #40 (line in Coconut source)
from prelude.Text.Hamlet import shamlet  #41 (line in Coconut source)
from prelude.Text.Shakespeare.I18N import renderMessage  #42 (line in Coconut source)
from prelude.Yesod.Core.Handler import cachedBy  #43 (line in Coconut source)
from prelude.Yesod.Core.Handler import defaultCsrfParamName  #43 (line in Coconut source)
from prelude.Yesod.Core.Handler import deleteSession  #43 (line in Coconut source)
from prelude.Yesod.Core.Handler import getRequest  #43 (line in Coconut source)
from prelude.Yesod.Core.Handler import getYesod  #43 (line in Coconut source)
from prelude.Yesod.Core.Handler import languages  #43 (line in Coconut source)
from prelude.Yesod.Core.Handler import lookupSessionBS  #43 (line in Coconut source)
from prelude.Yesod.Core.Handler import newIdent  #43 (line in Coconut source)
from prelude.Yesod.Core.Handler import runRequestBody  #43 (line in Coconut source)
from prelude.Yesod.Core.Handler import setSessionBS  #43 (line in Coconut source)
from prelude.Yesod.Core.Types import FileInfo  #55 (line in Coconut source)
from prelude.Yesod.Core.Types import HandlerFor  #55 (line in Coconut source)
from prelude.Yesod.Core.Types import WidgetFor  #55 (line in Coconut source)
from prelude.Yesod.Core.Types import YesodRequest  #55 (line in Coconut source)
from prelude.Yesod.Core.Types import liftHandler  #55 (line in Coconut source)
from prelude.Yesod.Core.Widget import whamlet  #62 (line in Coconut source)
from prelude.Yesod.Form.Types import AForm  #63 (line in Coconut source)
from prelude.Yesod.Form.Types import Enctype  #63 (line in Coconut source)
from prelude.Yesod.Form.Types import Env  #63 (line in Coconut source)
from prelude.Yesod.Form.Types import Field  #63 (line in Coconut source)
from prelude.Yesod.Form.Types import FieldSettings  #63 (line in Coconut source)
from prelude.Yesod.Form.Types import FieldView  #63 (line in Coconut source)
from prelude.Yesod.Form.Types import FileEnv  #63 (line in Coconut source)
from prelude.Yesod.Form.Types import FormEnv  #63 (line in Coconut source)
from prelude.Yesod.Form.Types import FormFailure  #63 (line in Coconut source)
from prelude.Yesod.Form.Types import FormMissing  #63 (line in Coconut source)
from prelude.Yesod.Form.Types import FormResult  #63 (line in Coconut source)
from prelude.Yesod.Form.Types import FormSuccess  #63 (line in Coconut source)
from prelude.Yesod.Form.Types import IntCons  #63 (line in Coconut source)
from prelude.Yesod.Form.Types import Ints  #63 (line in Coconut source)
from prelude.Yesod.Form.Types import IntSingle  #63 (line in Coconut source)
from prelude.Yesod.Form.Types import MForm  #63 (line in Coconut source)
from prelude.Yesod.Form.Types import MsgCsrfWarning  #63 (line in Coconut source)
from prelude.Yesod.Form.Types import MsgValueRequired  #63 (line in Coconut source)
from prelude.Yesod.Form.Types import UrlEncoded  #63 (line in Coconut source)
from prelude.Yesod.Form.Types import WForm  #63 (line in Coconut source)


# The monads of forms:


if TYPE_CHECKING:  #90 (line in Coconut source)
    @_coconut_tco  #90 (line in Coconut source)
    def _incremented(ints: Ints) -> Ints:  #90 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #90 (line in Coconut source)
            if _coconut.isinstance(ints, _coconut.unhandled_data_type(IntSingle, 1)[0] or IntSingle) or _coconut.isinstance(ints, _coconut.unhandled_data_type(IntCons, 2)[0] or IntCons):  #90 (line in Coconut source)
                pass  #90 (line in Coconut source)
            else:  #90 (line in Coconut source)
                _coconut.match_must_be_total(ints)  #90 (line in Coconut source)
        _coconut_case_fields_0 = _coconut_match_fields(None, IntSingle, 'IntSingle', 1)  # type: _coconut_matched_fields  #92 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, IntCons, 'IntCons', 2)  # type: _coconut_matched_fields  #93 (line in Coconut source)
        if _coconut.isinstance(ints, IntSingle):  #92 (line in Coconut source)
            _coconut_case_i_0 = _coconut.data_fields_tuple(_coconut.fields_of(IntSingle)(ints))[0]  #92 (line in Coconut source)
            return IntSingle(_coconut_case_i_0 + 1)  #92 (line in Coconut source)
        if _coconut.isinstance(ints, IntCons):  #93 (line in Coconut source)
            _coconut_case_i_1 = _coconut.data_fields_tuple(_coconut.fields_of(IntCons)(ints))[0]  #93 (line in Coconut source)
            rest = _coconut.data_fields_tuple(_coconut.fields_of(IntCons)(ints))[1]  #93 (line in Coconut source)
            return IntCons(_coconut_case_i_1 + 1, rest)  #93 (line in Coconut source)


        raise _coconut.NotImplementedError  #90 (line in Coconut source)
else:  #90 (line in Coconut source)
    @_coconut_tco  #90 (line in Coconut source)
    @_coconut_match_params('1 ints', {"ints": 'Ints', "return": 'Ints'})  #90 (line in Coconut source)
    def _incremented(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #90 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #90 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #90 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #90 (line in Coconut source)
        if not _coconut_match_check_0:  #92 (line in Coconut source)
            if _coconut_match_args_len == 1:  #92 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #92 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, IntSingle if TYPE_CHECKING or _coconut_type(IntSingle) is _coconut_type else _coconut_checkable(IntSingle)):  #92 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_fields(_coconut_match_temp_0, IntSingle, 'IntSingle', 1)  # type: _coconut_matched_fields  #92 (line in Coconut source)
                    if _coconut_match_temp_1 is not None:  #92 (line in Coconut source)
                        _coconut_match_set_name_i = _coconut_match_temp_1[0]  #92 (line in Coconut source)
                        if not _coconut_match_kwargs:  #92 (line in Coconut source)
                            _coconut_match_check_0 = True  #92 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_1 is None:  #92 (line in Coconut source)
                        _coconut_match_check_0 = None  #92 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_0, IntSingle, 'IntSingle', 1, ())  #92 (line in Coconut source)
            if _coconut_match_check_0:  #92 (line in Coconut source)
                i = _coconut_match_set_name_i  #92 (line in Coconut source)

                return _coconut_tail_call_of(IntSingle)(i + 1)  #92 (line in Coconut source)

        if not _coconut_match_check_0:  #93 (line in Coconut source)
            if _coconut_match_args_len == 1:  #93 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0]  #93 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_2, IntCons if TYPE_CHECKING or _coconut_type(IntCons) is _coconut_type else _coconut_checkable(IntCons)):  #93 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_fields(_coconut_match_temp_2, IntCons, 'IntCons', 2)  # type: _coconut_matched_fields  #93 (line in Coconut source)
                    if _coconut_match_temp_3 is not None:  #93 (line in Coconut source)
                        _coconut_match_set_name_i = _coconut_match_temp_3[0]  #93 (line in Coconut source)
                        _coconut_match_set_name_rest = _coconut_match_temp_3[1]  #93 (line in Coconut source)
                        if not _coconut_match_kwargs:  #93 (line in Coconut source)
                            _coconut_match_check_0 = True  #93 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_3 is None:  #93 (line in Coconut source)
                        _coconut_match_check_0 = None  #93 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_2, IntCons, 'IntCons', 2, ())  #93 (line in Coconut source)
            if _coconut_match_check_0:  #93 (line in Coconut source)
                i = _coconut_match_set_name_i  #93 (line in Coconut source)
                rest = _coconut_match_set_name_rest  #93 (line in Coconut source)

                return _coconut_tail_call_of(IntCons)(i + 1, rest)  #93 (line in Coconut source)



        if not _coconut_match_check_0:  #90 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _incremented', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #90 (line in Coconut source)




@do  #96 (line in Coconut source)
@_coconut_lazy_annotated  #97 (line in Coconut source)
async def _new_form_ident() -> RWST[FormEnv, Enctype, Ints, T.Any, str]:  #97 (line in Coconut source)
    ints = _incremented(await get)  #98 (line in Coconut source)
    await put(ints)  #99 (line in Coconut source)
    return RWST.__pure__(f"f{ints}")  #100 (line in Coconut source)


#: newFormIdent :: Monad m => MForm m Text
#: -- a name for a field, which is the same the next time that the form is run

newFormIdent: MForm[T.Any, str] = _new_form_ident()  #105 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #105 (line in Coconut source)


@_coconut_tco  #108 (line in Coconut source)
def formToAForm(form: MForm[T.Any, T.Any]) -> AForm[T.Any, T.Any]:  #108 (line in Coconut source)
    """
    formToAForm :: (HandlerSite m ~ site, Monad m) => MForm m (FormResult a, [FieldView site]) -> AForm m a
    """  #111 (line in Coconut source)
    def _coconut_lambda_builder_0(_coconut_lambda_locals_0, _coconut_lambda_refs_0):  #112 (line in Coconut source)
        if TYPE_CHECKING:  #112 (line in Coconut source)
            env = ints = site = _coconut.typing.cast(_coconut.typing.Any, None)  #112 (line in Coconut source)
        else:  #112 (line in Coconut source)
            try: env = _coconut_lambda_locals_0['env'] if 'env' in _coconut_lambda_locals_0 else _coconut_lambda_refs_0()[0]()  #112 (line in Coconut source)
            except _coconut.NameError: pass  #112 (line in Coconut source)
            try: ints = _coconut_lambda_locals_0['ints'] if 'ints' in _coconut_lambda_locals_0 else _coconut_lambda_refs_0()[1]()  #112 (line in Coconut source)
            except _coconut.NameError: pass  #112 (line in Coconut source)
            try: site = _coconut_lambda_locals_0['site'] if 'site' in _coconut_lambda_locals_0 else _coconut_lambda_refs_0()[2]()  #112 (line in Coconut source)
            except _coconut.NameError: pass  #112 (line in Coconut source)
        if TYPE_CHECKING:  #112 (line in Coconut source)
            _coconut_lambda_0 = (  #114 (line in Coconut source)
                lambda _coconut_lambda_arg_0: ([((  #113 (line in Coconut source)
                    res, views, ints2, mappend(UrlEncoded(), enctype))) for  #114 (line in Coconut source)
                [_coconut_lambda_arg_0_0, ints2, enctype] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ()) for [res, views] in ((_coconut_lambda_arg_0_0,) if _coconut.isinstance(_coconut_lambda_arg_0_0, _coconut.abc.Iterable) else ())][0]))  #113 (line in Coconut source)
        else:  #112 (line in Coconut source)
            @_coconut_match_params('1 _coconut_match_arg_0')  #112 (line in Coconut source)
            def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #112 (line in Coconut source)
                if TYPE_CHECKING:  #112 (line in Coconut source)
                    _coconut_match_set_name_res = _coconut.unmatched  #112 (line in Coconut source)
                    _coconut_match_set_name_views = _coconut.unmatched  #112 (line in Coconut source)
                    _coconut_match_set_name_ints2 = _coconut.unmatched  #112 (line in Coconut source)
                    _coconut_match_set_name_enctype = _coconut.unmatched  #112 (line in Coconut source)
                    res = _coconut.unmatched  #112 (line in Coconut source)
                    views = _coconut.unmatched  #112 (line in Coconut source)
                    ints2 = _coconut.unmatched  #112 (line in Coconut source)
                    enctype = _coconut.unmatched  #112 (line in Coconut source)
                _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #112 (line in Coconut source)

                _coconut_match_args_len = _coconut.len(_coconut_match_args)  #112 (line in Coconut source)
                if not (_coconut_match_args_len == 1):  #112 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def (((res, views), ints2, enctype))', _coconut_match_args, _coconut_match_kwargs)  #112 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0]  #112 (line in Coconut source)
                if not (((_coconut.isinstance(_coconut_match_temp_4, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_4, _coconut.list) or _coconut.isinstance(_coconut_match_temp_4, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_4, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_4) == 3)):  #112 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def (((res, views), ints2, enctype))', _coconut_match_args, _coconut_match_kwargs)  #112 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_temp_4[0]  #112 (line in Coconut source)
                _coconut_match_set_name_ints2 = _coconut_match_temp_4[1]  #112 (line in Coconut source)
                _coconut_match_set_name_enctype = _coconut_match_temp_4[2]  #112 (line in Coconut source)
                if not (((_coconut.isinstance(_coconut_match_temp_5, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_5, _coconut.list) or _coconut.isinstance(_coconut_match_temp_5, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_5, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_5) == 2)):  #112 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def (((res, views), ints2, enctype))', _coconut_match_args, _coconut_match_kwargs)  #112 (line in Coconut source)
                _coconut_match_set_name_res = _coconut_match_temp_5[0]  #112 (line in Coconut source)
                _coconut_match_set_name_views = _coconut_match_temp_5[1]  #112 (line in Coconut source)
                if _coconut_match_kwargs:  #112 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def (((res, views), ints2, enctype))', _coconut_match_args, _coconut_match_kwargs)  #112 (line in Coconut source)
                res = _coconut_match_set_name_res  #112 (line in Coconut source)
                views = _coconut_match_set_name_views  #112 (line in Coconut source)
                ints2 = _coconut_match_set_name_ints2  #112 (line in Coconut source)
                enctype = _coconut_match_set_name_enctype  #112 (line in Coconut source)
                if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_4, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_4, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_4, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_5, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_5, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_5, _coconut.str_like_types)):  #112 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def (((res, views), ints2, enctype))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #112 (line in Coconut source)
                return (res, views, ints2, mappend(UrlEncoded(), enctype))  #114 (line in Coconut source)

        return _coconut_lambda_0  #112 (line in Coconut source)
    return _coconut_tail_call_of(AForm)(lambda site, env, ints: fmap(  #112 (line in Coconut source)
        (((lambda _coconut_lambda_arg_0: ([((  #113 (line in Coconut source)
            res, views, ints2, mappend(UrlEncoded(), enctype))) for  #114 (line in Coconut source)
        [_coconut_lambda_arg_0_0, ints2, enctype] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ()) for [res, views] in ((_coconut_lambda_arg_0_0,) if _coconut.isinstance(_coconut_lambda_arg_0_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_builder_0(_coconut.locals(), TYPE_CHECKING or (lambda: (lambda: env, lambda: ints, lambda: site, ))))),  #113 (line in Coconut source)
        runRWST(form, (env, *site), ints)))  #116 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(formToAForm)  #108 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #121 (line in Coconut source)

@do  #120 (line in Coconut source)
@_coconut_lazy_annotated  #121 (line in Coconut source)
async def aFormToForm(  #121 (line in Coconut source)
    form: AForm[T.Any, _coconut_typevar_A_0]  #122 (line in Coconut source)
    ) -> RWST[FormEnv, Enctype, Ints, T.Any, (_coconut.typing.Tuple[FormResult[_coconut_typevar_A_0], _coconut.typing.Sequence[FieldView]])]:  #123 (line in Coconut source)
    """
    aFormToForm :: (Monad m, HandlerSite m ~ site) => AForm m a -> MForm m (FormResult a, [FieldView site] -> [FieldView site])
    -- (here, with a list of views)
    """  #127 (line in Coconut source)
    env, *site = await ask  #128 (line in Coconut source)
    result, views, ints, enctype = await lift(  #129 (line in Coconut source)
        form.unAForm(tuple(site), env, await get))  #130 (line in Coconut source)
    await put(ints)  #132 (line in Coconut source)
    await tell(enctype)  #133 (line in Coconut source)
    return RWST.__pure__((result, views))  #134 (line in Coconut source)


#: askParams :: Monad m => MForm m (Maybe Env)

askParams: MForm[T.Any, Maybe[Env]] = ask.__fmap__(  #138 (line in Coconut source)
    lambda found: found[0].__fmap__(_coconut.operator.itemgetter((0))))  #139 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #138 (line in Coconut source)

#: askFiles :: Monad m => MForm m (Maybe FileEnv)
askFiles: MForm[T.Any, Maybe[FileEnv]] = ask.__fmap__(  #143 (line in Coconut source)
    lambda found: found[0].__fmap__(_coconut.operator.itemgetter((1))))  #144 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #143 (line in Coconut source)


@_coconut_tco  #148 (line in Coconut source)
def wFormToMForm(form: WForm[T.Any, T.Any]) -> MForm[T.Any, T.Any]:  #148 (line in Coconut source)
    """
    wFormToMForm :: (MonadHandler m, HandlerSite m ~ site) => WForm m a -> MForm m (a, [FieldView site])
    """  #151 (line in Coconut source)
    def _coconut_lambda_builder_1(_coconut_lambda_locals_1, _coconut_lambda_refs_1):  #152 (line in Coconut source)
        if TYPE_CHECKING:  #152 (line in Coconut source)
            run = _coconut.typing.cast(_coconut.typing.Any, None)  #152 (line in Coconut source)
        else:  #152 (line in Coconut source)
            try: run = _coconut_lambda_locals_1['run'] if 'run' in _coconut_lambda_locals_1 else _coconut_lambda_refs_1()[0]()  #152 (line in Coconut source)
            except _coconut.NameError: pass  #152 (line in Coconut source)
        if TYPE_CHECKING:  #152 (line in Coconut source)
            _coconut_lambda_1 = (  #155 (line in Coconut source)
                    lambda _coconut_lambda_arg_0: ([((  #154 (line in Coconut source)
                        (x, mappend([], views)), ints, enctype)) for  #155 (line in Coconut source)
                    [_coconut_lambda_arg_0_0, views] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ()) for [x, ints, enctype] in ((_coconut_lambda_arg_0_0,) if _coconut.isinstance(_coconut_lambda_arg_0_0, _coconut.abc.Iterable) else ())][0]))  #154 (line in Coconut source)
        else:  #152 (line in Coconut source)
            @_coconut_match_params('1 _coconut_match_arg_0')  #152 (line in Coconut source)
            def _coconut_lambda_1(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #152 (line in Coconut source)
                if TYPE_CHECKING:  #152 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut.unmatched  #152 (line in Coconut source)
                    _coconut_match_set_name_ints = _coconut.unmatched  #152 (line in Coconut source)
                    _coconut_match_set_name_enctype = _coconut.unmatched  #152 (line in Coconut source)
                    _coconut_match_set_name_views = _coconut.unmatched  #152 (line in Coconut source)
                    x = _coconut.unmatched  #152 (line in Coconut source)
                    ints = _coconut.unmatched  #152 (line in Coconut source)
                    enctype = _coconut.unmatched  #152 (line in Coconut source)
                    views = _coconut.unmatched  #152 (line in Coconut source)
                _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #152 (line in Coconut source)

                _coconut_match_args_len = _coconut.len(_coconut_match_args)  #152 (line in Coconut source)
                if not (_coconut_match_args_len == 1):  #152 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def (((x, ints, enctype), views))', _coconut_match_args, _coconut_match_kwargs)  #152 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[0]  #152 (line in Coconut source)
                if not (((_coconut.isinstance(_coconut_match_temp_6, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_6, _coconut.list) or _coconut.isinstance(_coconut_match_temp_6, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_6, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_6) == 2)):  #152 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def (((x, ints, enctype), views))', _coconut_match_args, _coconut_match_kwargs)  #152 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_temp_6[0]  #152 (line in Coconut source)
                _coconut_match_set_name_views = _coconut_match_temp_6[1]  #152 (line in Coconut source)
                if not (((_coconut.isinstance(_coconut_match_temp_7, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_7, _coconut.list) or _coconut.isinstance(_coconut_match_temp_7, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_7, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_7) == 3)):  #152 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def (((x, ints, enctype), views))', _coconut_match_args, _coconut_match_kwargs)  #152 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_7[0]  #152 (line in Coconut source)
                _coconut_match_set_name_ints = _coconut_match_temp_7[1]  #152 (line in Coconut source)
                _coconut_match_set_name_enctype = _coconut_match_temp_7[2]  #152 (line in Coconut source)
                if _coconut_match_kwargs:  #152 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def (((x, ints, enctype), views))', _coconut_match_args, _coconut_match_kwargs)  #152 (line in Coconut source)
                x = _coconut_match_set_name_x  #152 (line in Coconut source)
                ints = _coconut_match_set_name_ints  #152 (line in Coconut source)
                enctype = _coconut_match_set_name_enctype  #152 (line in Coconut source)
                views = _coconut_match_set_name_views  #152 (line in Coconut source)
                if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_6, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_6, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_6, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_7, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_7, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_7, _coconut.str_like_types)):  #152 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def (((x, ints, enctype), views))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #152 (line in Coconut source)
                return ((x, mappend([], views)), ints, enctype)  #155 (line in Coconut source)

        return _coconut_lambda_1  #152 (line in Coconut source)
    return _coconut_tail_call_of(mapRWST)(  #152 (line in Coconut source)
        lambda run: fmap(  #153 (line in Coconut source)
            (((lambda _coconut_lambda_arg_0: ([((  #154 (line in Coconut source)
                (x, mappend([], views)), ints, enctype)) for  #155 (line in Coconut source)
            [_coconut_lambda_arg_0_0, views] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ()) for [x, ints, enctype] in ((_coconut_lambda_arg_0_0,) if _coconut.isinstance(_coconut_lambda_arg_0_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_builder_1(_coconut.locals(), TYPE_CHECKING or (lambda: (lambda: run, ))))),  #154 (line in Coconut source)
            runWriterT(run)),  #157 (line in Coconut source)
        form)  #159 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(wFormToMForm)  #148 (line in Coconut source)


@_coconut_tco  #163 (line in Coconut source)
def wFormToAForm(form: WForm[T.Any, T.Any]) -> AForm[T.Any, T.Any]:  #163 (line in Coconut source)
    """
    wFormToAForm :: MonadHandler m => WForm m (FormResult a) -> AForm m a
    """  #166 (line in Coconut source)
    return _coconut_tail_call_of(formToAForm)(wFormToMForm(form))  #167 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(wFormToAForm)  #163 (line in Coconut source)


@_coconut_tco  #170 (line in Coconut source)
def mFormToWForm(form: MForm[T.Any, T.Any]) -> WForm[T.Any, T.Any]:  #170 (line in Coconut source)
    """
    mFormToWForm :: (MonadHandler m, HandlerSite m ~ site) => MForm m (a, FieldView site) -> WForm m a
    """  #173 (line in Coconut source)
    def _coconut_lambda_builder_2(_coconut_lambda_locals_2, _coconut_lambda_refs_2):  #174 (line in Coconut source)
        if TYPE_CHECKING:  #174 (line in Coconut source)
            run = _coconut.typing.cast(_coconut.typing.Any, None)  #175 (line in Coconut source)
        else:  #174 (line in Coconut source)
            try: run = _coconut_lambda_locals_2['run'] if 'run' in _coconut_lambda_locals_2 else _coconut_lambda_refs_2()[0]()  #174 (line in Coconut source)
            except _coconut.NameError: pass  #174 (line in Coconut source)
        @_coconut_tco  #174 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #174 (line in Coconut source)
        def _coconut_lambda_2(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #174 (line in Coconut source)
            if TYPE_CHECKING:  #174 (line in Coconut source)
                _coconut_match_set_name_x = _coconut.unmatched  #174 (line in Coconut source)
                _coconut_match_set_name_view = _coconut.unmatched  #174 (line in Coconut source)
                _coconut_match_set_name_ints = _coconut.unmatched  #174 (line in Coconut source)
                _coconut_match_set_name_enctype = _coconut.unmatched  #174 (line in Coconut source)
                x = _coconut.unmatched  #176 (line in Coconut source)
                view = _coconut.unmatched  #176 (line in Coconut source)
                ints = _coconut.unmatched  #176 (line in Coconut source)
                enctype = _coconut.unmatched  #176 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #174 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #174 (line in Coconut source)
            if not (_coconut_match_args_len == 1):  #174 (line in Coconut source)
                raise _coconut_FunctionMatchError('def (((x, view), ints, enctype))', _coconut_match_args, _coconut_match_kwargs)  #174 (line in Coconut source)
            _coconut_match_temp_8 = _coconut_match_args[0]  #174 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_8, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_8, _coconut.list) or _coconut.isinstance(_coconut_match_temp_8, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_8, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_8) == 3)):  #174 (line in Coconut source)
                raise _coconut_FunctionMatchError('def (((x, view), ints, enctype))', _coconut_match_args, _coconut_match_kwargs)  #174 (line in Coconut source)
            _coconut_match_temp_9 = _coconut_match_temp_8[0]  #174 (line in Coconut source)
            _coconut_match_set_name_ints = _coconut_match_temp_8[1]  #174 (line in Coconut source)
            _coconut_match_set_name_enctype = _coconut_match_temp_8[2]  #174 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_9, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_9, _coconut.list) or _coconut.isinstance(_coconut_match_temp_9, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_9, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_9) == 2)):  #174 (line in Coconut source)
                raise _coconut_FunctionMatchError('def (((x, view), ints, enctype))', _coconut_match_args, _coconut_match_kwargs)  #174 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_match_temp_9[0]  #174 (line in Coconut source)
            _coconut_match_set_name_view = _coconut_match_temp_9[1]  #174 (line in Coconut source)
            if _coconut_match_kwargs:  #174 (line in Coconut source)
                raise _coconut_FunctionMatchError('def (((x, view), ints, enctype))', _coconut_match_args, _coconut_match_kwargs)  #174 (line in Coconut source)
            x = _coconut_match_set_name_x  #174 (line in Coconut source)
            view = _coconut_match_set_name_view  #174 (line in Coconut source)
            ints = _coconut_match_set_name_ints  #174 (line in Coconut source)
            enctype = _coconut_match_set_name_enctype  #174 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_8, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_8, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_8, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_9, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_9, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_9, _coconut.str_like_types)):  #174 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def (((x, view), ints, enctype))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #174 (line in Coconut source)
            return _coconut_tail_call_of(writer)(((x, ints, enctype), [view,]))  #176 (line in Coconut source)

        return _coconut_lambda_2  #174 (line in Coconut source)
    return _coconut_tail_call_of(mapRWST)(  #174 (line in Coconut source)
        lambda run: (bind)(lift(run), (_coconut_lambda_builder_2(_coconut.locals(), TYPE_CHECKING or (lambda: (lambda: run, ))))),  #175 (line in Coconut source)
        form)  #178 (line in Coconut source)


# Fields:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mFormToWForm)  #170 (line in Coconut source)


if TYPE_CHECKING:  #185 (line in Coconut source)
    @_coconut_tco  #185 (line in Coconut source)
    def _settings(fs: T.Any) -> FieldSettings:  #185 (line in Coconut source)
        """Settings, or those of a field that only has a label."""  #185 (line in Coconut source)

        _coconut_case_fields_2 = _coconut_match_fields(None, FieldSettings, 'FieldSettings', 5)  # type: _coconut_matched_fields  #188 (line in Coconut source)
        if _coconut.isinstance(fs, FieldSettings):  #188 (line in Coconut source)
            _coconut_case_fs_0 = fs  #188 (line in Coconut source)
            return _coconut_case_fs_0  #188 (line in Coconut source)
        label = fs  #189 (line in Coconut source)
        return FieldSettings(label)  #189 (line in Coconut source)


else:  #185 (line in Coconut source)
    @_coconut_tco  #185 (line in Coconut source)
    @_coconut_match_params('0 fs', {"fs": 'T.Any', "return": 'FieldSettings'})  #185 (line in Coconut source)
    def _settings(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #185 (line in Coconut source)
        """Settings, or those of a field that only has a label."""  #185 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #185 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #185 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #185 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #185 (line in Coconut source)
        if not _coconut_match_check_1:  #188 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #188 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("fs" in _coconut_match_kwargs)):  #188 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("fs")  #188 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_10, FieldSettings if TYPE_CHECKING or _coconut_type(FieldSettings) is _coconut_type else _coconut_checkable(FieldSettings)):  #188 (line in Coconut source)
                    _coconut_match_set_name_fs = _coconut_match_temp_10  #188 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut_match_fields(_coconut_match_temp_10, FieldSettings, 'FieldSettings', 5)  # type: _coconut_matched_fields  #188 (line in Coconut source)
                    if _coconut_match_temp_11 is not None:  #188 (line in Coconut source)
                        if not _coconut_match_kwargs:  #188 (line in Coconut source)
                            _coconut_match_check_1 = True  #188 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_11 is None:  #188 (line in Coconut source)
                        _coconut_match_check_1 = None  #188 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_10, FieldSettings, 'FieldSettings', 5, ())  #188 (line in Coconut source)
            if _coconut_match_check_1:  #188 (line in Coconut source)
                fs = _coconut_match_set_name_fs  #188 (line in Coconut source)

                return fs  #188 (line in Coconut source)

        if not _coconut_match_check_1:  #189 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #189 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("label" in _coconut_match_kwargs)):  #189 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("label")  #189 (line in Coconut source)
                _coconut_match_set_name_label = _coconut_match_temp_12  #189 (line in Coconut source)
                if not _coconut_match_kwargs:  #189 (line in Coconut source)
                    _coconut_match_check_1 = True  #189 (line in Coconut source)
            if _coconut_match_check_1:  #189 (line in Coconut source)
                label = _coconut_match_set_name_label  #189 (line in Coconut source)

                return _coconut_tail_call_of(FieldSettings)(label)  #189 (line in Coconut source)



        if not _coconut_match_check_1:  #185 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _settings', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_1 is None and _coconut_match_left_out_1)  #185 (line in Coconut source)




_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #192 (line in Coconut source)

@_coconut_tco  #203 (line in Coconut source)
def mreq(  #192 (line in Coconut source)
    field: Field[T.Any, _coconut_typevar_A_1],  #193 (line in Coconut source)
    fs: T.Any,  #194 (line in Coconut source)
    default: Maybe[_coconut_typevar_A_1]=nothing  #195 (line in Coconut source)
    ) -> MForm[T.Any, (_coconut.typing.Tuple[FormResult[_coconut_typevar_A_1], FieldView])]:  #196 (line in Coconut source)
    """
    mreq ::
        (RenderMessage site FormMessage, HandlerSite m ~ site, MonadHandler m)
        => Field m a -> FieldSettings site -> Maybe a -> MForm m (FormResult a, FieldView site)
    -- a field that has to have a value: mreq(textField, "Name"). The name that
    --  it's sent as is made up if the settings have none.
    """  #203 (line in Coconut source)
    return _coconut_tail_call_of(mreqMsg)(field, fs, MsgValueRequired(), default)  #204 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mreq)  #192 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #207 (line in Coconut source)

@_coconut_tco  #218 (line in Coconut source)
def mreqMsg(  #207 (line in Coconut source)
    field: Field[T.Any, _coconut_typevar_A_2],  #208 (line in Coconut source)
    fs: T.Any,  #209 (line in Coconut source)
    msg: T.Any,  #210 (line in Coconut source)
    default: Maybe[_coconut_typevar_A_2]=nothing  #211 (line in Coconut source)
    ) -> MForm[T.Any, (_coconut.typing.Tuple[FormResult[_coconut_typevar_A_2], FieldView])]:  #212 (line in Coconut source)
    """
    mreqMsg ::
        (RenderMessage site msg, HandlerSite m ~ site, MonadHandler m)
        => Field m a -> FieldSettings site -> msg -> Maybe a -> MForm m (FormResult a, FieldView site)
    -- mreq, with what to say if there's no value
    """  #218 (line in Coconut source)
    return _coconut_tail_call_of(_field)(  #219 (line in Coconut source)
        field,  #220 (line in Coconut source)
        _settings(fs),  #221 (line in Coconut source)
        default,  #222 (line in Coconut source)
        lambda site, langs: FormFailure([renderMessage(site, langs, msg),]),  #223 (line in Coconut source)
        FormSuccess,  #224 (line in Coconut source)
        True)  #225 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mreqMsg)  #207 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #229 (line in Coconut source)

@_coconut_tco  #239 (line in Coconut source)
def mopt(  #229 (line in Coconut source)
    field: Field[T.Any, _coconut_typevar_A_3],  #230 (line in Coconut source)
    fs: T.Any,  #231 (line in Coconut source)
    default: Maybe[Maybe[_coconut_typevar_A_3]]=nothing  #232 (line in Coconut source)
    ) -> MForm[T.Any, (_coconut.typing.Tuple[FormResult[Maybe[_coconut_typevar_A_3]], FieldView])]:  #233 (line in Coconut source)
    """
    mopt ::
        (site ~ HandlerSite m, MonadHandler m)
        => Field m a -> FieldSettings site -> Maybe (Maybe a) -> MForm m (FormResult (Maybe a), FieldView site)
    -- a field that can be left empty
    """  #239 (line in Coconut source)
    return _coconut_tail_call_of(_field)(  #240 (line in Coconut source)
        field,  #241 (line in Coconut source)
        _settings(fs),  #242 (line in Coconut source)
        fromMaybe(nothing, default),  #243 (line in Coconut source)
        lambda _site, _langs: FormSuccess(nothing),  #244 (line in Coconut source)
        lambda x: FormSuccess(Just(x)),  #245 (line in Coconut source)
        False)  #246 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mopt)  #229 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #250 (line in Coconut source)

@_coconut_tco  #259 (line in Coconut source)
def wreq(  #250 (line in Coconut source)
    field: Field[T.Any, _coconut_typevar_A_4],  #251 (line in Coconut source)
    fs: T.Any,  #252 (line in Coconut source)
    default: Maybe[_coconut_typevar_A_4]=nothing  #253 (line in Coconut source)
    ) -> WForm[T.Any, FormResult[_coconut_typevar_A_4]]:  #254 (line in Coconut source)
    """
    wreq ::
        (RenderMessage site FormMessage, HandlerSite m ~ site, MonadHandler m)
        => Field m a -> FieldSettings site -> Maybe a -> WForm m (FormResult a)
    """  #259 (line in Coconut source)
    return _coconut_tail_call_of(mFormToWForm)(mreq(field, fs, default))  #260 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(wreq)  #250 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #263 (line in Coconut source)

@_coconut_tco  #273 (line in Coconut source)
def wreqMsg(  #263 (line in Coconut source)
    field: Field[T.Any, _coconut_typevar_A_5],  #264 (line in Coconut source)
    fs: T.Any,  #265 (line in Coconut source)
    msg: T.Any,  #266 (line in Coconut source)
    default: Maybe[_coconut_typevar_A_5]=nothing  #267 (line in Coconut source)
    ) -> WForm[T.Any, FormResult[_coconut_typevar_A_5]]:  #268 (line in Coconut source)
    """
    wreqMsg ::
        (RenderMessage site msg, HandlerSite m ~ site, MonadHandler m)
        => Field m a -> FieldSettings site -> msg -> Maybe a -> WForm m (FormResult a)
    """  #273 (line in Coconut source)
    return _coconut_tail_call_of(mFormToWForm)(mreqMsg(field, fs, msg, default))  #274 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(wreqMsg)  #263 (line in Coconut source)


_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #277 (line in Coconut source)

@_coconut_tco  #286 (line in Coconut source)
def wopt(  #277 (line in Coconut source)
    field: Field[T.Any, _coconut_typevar_A_6],  #278 (line in Coconut source)
    fs: T.Any,  #279 (line in Coconut source)
    default: Maybe[Maybe[_coconut_typevar_A_6]]=nothing  #280 (line in Coconut source)
    ) -> WForm[T.Any, FormResult[Maybe[_coconut_typevar_A_6]]]:  #281 (line in Coconut source)
    """
    wopt ::
        (MonadHandler m, HandlerSite m ~ site)
        => Field m a -> FieldSettings site -> Maybe (Maybe a) -> WForm m (FormResult (Maybe a))
    """  #286 (line in Coconut source)
    return _coconut_tail_call_of(mFormToWForm)(mopt(field, fs, default))  #287 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(wopt)  #277 (line in Coconut source)


@_coconut_tco  #290 (line in Coconut source)
def _alone(form: MForm[T.Any, T.Any]) -> AForm[T.Any, T.Any]:  #290 (line in Coconut source)
    """A field as a form."""  #291 (line in Coconut source)
    if TYPE_CHECKING:  #292 (line in Coconut source)
        _coconut_lambda_3 = (lambda _coconut_lambda_arg_0: ([((result, [view,])) for [result, view] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #292 (line in Coconut source)
    else:  #292 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #292 (line in Coconut source)
        def _coconut_lambda_3(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #292 (line in Coconut source)
            if TYPE_CHECKING:  #292 (line in Coconut source)
                _coconut_match_set_name_result = _coconut.unmatched  #292 (line in Coconut source)
                _coconut_match_set_name_view = _coconut.unmatched  #292 (line in Coconut source)
                result = _coconut.unmatched  #292 (line in Coconut source)
                view = _coconut.unmatched  #292 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #292 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #292 (line in Coconut source)
            if not (_coconut_match_args_len == 1):  #292 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((result, view))', _coconut_match_args, _coconut_match_kwargs)  #292 (line in Coconut source)
            _coconut_match_temp_13 = _coconut_match_args[0]  #292 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_13, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_13, _coconut.list) or _coconut.isinstance(_coconut_match_temp_13, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_13, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_13) == 2)):  #292 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((result, view))', _coconut_match_args, _coconut_match_kwargs)  #292 (line in Coconut source)
            _coconut_match_set_name_result = _coconut_match_temp_13[0]  #292 (line in Coconut source)
            _coconut_match_set_name_view = _coconut_match_temp_13[1]  #292 (line in Coconut source)
            if _coconut_match_kwargs:  #292 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((result, view))', _coconut_match_args, _coconut_match_kwargs)  #292 (line in Coconut source)
            result = _coconut_match_set_name_result  #292 (line in Coconut source)
            view = _coconut_match_set_name_view  #292 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_13, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_13, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_13, _coconut.str_like_types)):  #292 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((result, view))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #292 (line in Coconut source)
            return (result, [view,])  #292 (line in Coconut source)

    return _coconut_tail_call_of(formToAForm)(form.__fmap__(((lambda _coconut_lambda_arg_0: ([((result, [view,])) for [result, view] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_3)))  #292 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_alone)  #290 (line in Coconut source)


_coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #295 (line in Coconut source)

@_coconut_tco  #305 (line in Coconut source)
def areq(  #295 (line in Coconut source)
    field: Field[T.Any, _coconut_typevar_A_7],  #296 (line in Coconut source)
    fs: T.Any,  #297 (line in Coconut source)
    default: Maybe[_coconut_typevar_A_7]=nothing  #298 (line in Coconut source)
    ) -> AForm[T.Any, _coconut_typevar_A_7]:  #299 (line in Coconut source)
    """
    areq ::
        (RenderMessage site FormMessage, HandlerSite m ~ site, MonadHandler m)
        => Field m a -> FieldSettings site -> Maybe a -> AForm m a
    -- a field that has to have a value: areq(textField, "Name")
    """  #305 (line in Coconut source)
    return _coconut_tail_call_of(_alone)(mreq(field, fs, default))  #306 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(areq)  #295 (line in Coconut source)


_coconut_typevar_A_8 = _coconut.typing.TypeVar("_coconut_typevar_A_8", infer_variance=True)  #309 (line in Coconut source)

@_coconut_tco  #319 (line in Coconut source)
def areqMsg(  #309 (line in Coconut source)
    field: Field[T.Any, _coconut_typevar_A_8],  #310 (line in Coconut source)
    fs: T.Any,  #311 (line in Coconut source)
    msg: T.Any,  #312 (line in Coconut source)
    default: Maybe[_coconut_typevar_A_8]=nothing  #313 (line in Coconut source)
    ) -> AForm[T.Any, _coconut_typevar_A_8]:  #314 (line in Coconut source)
    """
    areqMsg ::
        (RenderMessage site msg, HandlerSite m ~ site, MonadHandler m)
        => Field m a -> FieldSettings site -> msg -> Maybe a -> AForm m a
    """  #319 (line in Coconut source)
    return _coconut_tail_call_of(_alone)(mreqMsg(field, fs, msg, default))  #320 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(areqMsg)  #309 (line in Coconut source)


_coconut_typevar_A_9 = _coconut.typing.TypeVar("_coconut_typevar_A_9", infer_variance=True)  #323 (line in Coconut source)

@_coconut_tco  #331 (line in Coconut source)
def aopt(  #323 (line in Coconut source)
    field: Field[T.Any, _coconut_typevar_A_9],  #324 (line in Coconut source)
    fs: T.Any,  #325 (line in Coconut source)
    default: Maybe[Maybe[_coconut_typevar_A_9]]=nothing  #326 (line in Coconut source)
    ) -> AForm[T.Any, Maybe[_coconut_typevar_A_9]]:  #327 (line in Coconut source)
    """
    aopt :: MonadHandler m => Field m a -> FieldSettings (HandlerSite m) -> Maybe (Maybe a) -> AForm m (Maybe a)
    -- a field that can be left empty
    """  #331 (line in Coconut source)
    return _coconut_tail_call_of(_alone)(mopt(field, fs, default))  #332 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(aopt)  #323 (line in Coconut source)


class _RawFieldInput(_coconut.NamedTuple("_RawFieldInput", [("ref", 'IORef[Env]')])):  #335 (line in Coconut source)
    """newtype RawFieldInput = RawFieldInput (IORef (Map Text [Text]))"""  #336 (line in Coconut source)


    __slots__ = ()  #335 (line in Coconut source)
    _coconut_is_data = True  #335 (line in Coconut source)
    __match_args__ = ('ref',)  #335 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #335 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #335 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #335 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #335 (line in Coconut source)
    def __eq__(self, other):  #335 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #335 (line in Coconut source)
    def __hash__(self):  #335 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #335 (line in Coconut source)
    if not TYPE_CHECKING:  #335 (line in Coconut source)
        ref: IORef[Env]  #335 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #335 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #335 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #335 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #335 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #335 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (ref,) = _coconut.data_field_getters(1)  #335 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #335 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('ref',))  #335 (line in Coconut source)

_raw_field_input = cachedBy(  #339 (line in Coconut source)
    _RawFieldInput,  #340 (line in Coconut source)
    b"yesod-form-raw-field-input",  #341 (line in Coconut source)
    liftIO(newIORef(_coconut_frozendict()).__fmap__(lambda ref: _RawFieldInput(ref))))  #342 (line in Coconut source)


@_coconut_tco  #346 (line in Coconut source)
def lookupRawFieldInput(name: str) -> HandlerFor[T.Any, _coconut.typing.Sequence[str]]:  #346 (line in Coconut source)
    """
    lookupRawFieldInput :: MonadHandler m => Text -> m [Text]
    -- what was sent for a field, by its name, for a fieldView that shows it
    --  even if it's not a value: a file's, or one of many
    """  #351 (line in Coconut source)
    return _coconut_tail_call_of((bind))(T.cast(T.Any, _raw_field_input),  #352 (line in Coconut source)
        (lambda raw: liftIO(readIORef(raw.ref).__fmap__(_coconut.operator.methodcaller("get", name, [])))))  #353 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lookupRawFieldInput)  #346 (line in Coconut source)


@do  #357 (line in Coconut source)
@_coconut_lazy_annotated  #358 (line in Coconut source)
async def _field(  #358 (line in Coconut source)
    field: Field[T.Any, T.Any],  #359 (line in Coconut source)
    fs: FieldSettings,  #360 (line in Coconut source)
    default: Maybe[T.Any],  #361 (line in Coconut source)
    on_missing: _coconut.typing.Callable[[T.Any, _coconut.typing.Sequence[str]], FormResult[T.Any]],  #362 (line in Coconut source)
    on_found: _coconut.typing.Callable[[T.Any], FormResult[T.Any]],  #363 (line in Coconut source)
    is_required: bool  #364 (line in Coconut source)
    ) -> RWST[FormEnv, Enctype, Ints, T.Any, (_coconut.typing.Tuple[FormResult[T.Any], FieldView])]:  #365 (line in Coconut source)
    """mhelper"""  #366 (line in Coconut source)
    await tell(field.fieldEnctype)  #367 (line in Coconut source)
    name = await maybe(newFormIdent, RWST.__pure__, fs.fsName)  #368 (line in Coconut source)
    ident_ = await maybe(liftHandler(newIdent), RWST.__pure__, fs.fsId)  #369 (line in Coconut source)
    sent, site, langs = await ask  #370 (line in Coconut source)
    if TYPE_CHECKING:  #371 (line in Coconut source)
        _coconut_lambda_4 = (lambda _coconut_lambda_arg_0: ([(lift(_parsed(  #373 (line in Coconut source)
                field, name, params.get(name, []), files.get(name, [])  #374 (line in Coconut source)
            )).__fmap__(  #375 (line in Coconut source)
                lambda found: _judged(site, langs, on_missing, on_found, found))) for  #376 (line in Coconut source)
            [params, files] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #373 (line in Coconut source)
    else:  #371 (line in Coconut source)
        @_coconut_tco  #371 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #371 (line in Coconut source)
        def _coconut_lambda_4(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #371 (line in Coconut source)
            if TYPE_CHECKING:  #371 (line in Coconut source)
                _coconut_match_set_name_params = _coconut.unmatched  #371 (line in Coconut source)
                _coconut_match_set_name_files = _coconut.unmatched  #371 (line in Coconut source)
                params = _coconut.unmatched  #371 (line in Coconut source)
                files = _coconut.unmatched  #371 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #373 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #371 (line in Coconut source)
            if not (_coconut_match_args_len == 1):  #371 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((params, files))', _coconut_match_args, _coconut_match_kwargs)  #371 (line in Coconut source)
            _coconut_match_temp_14 = _coconut_match_args[0]  #371 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_14, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_14, _coconut.list) or _coconut.isinstance(_coconut_match_temp_14, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_14, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_14) == 2)):  #371 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((params, files))', _coconut_match_args, _coconut_match_kwargs)  #371 (line in Coconut source)
            _coconut_match_set_name_params = _coconut_match_temp_14[0]  #371 (line in Coconut source)
            _coconut_match_set_name_files = _coconut_match_temp_14[1]  #371 (line in Coconut source)
            if _coconut_match_kwargs:  #371 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((params, files))', _coconut_match_args, _coconut_match_kwargs)  #371 (line in Coconut source)
            params = _coconut_match_set_name_params  #371 (line in Coconut source)
            files = _coconut_match_set_name_files  #371 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_14, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_14, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_14, _coconut.str_like_types)):  #371 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((params, files))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #371 (line in Coconut source)
            return _coconut_tail_call_of(lift(_parsed(  #373 (line in Coconut source)
                    field, name, params.get(name, []), files.get(name, [])  #374 (line in Coconut source)
                )).__fmap__)(  #375 (line in Coconut source)
                    lambda found: _judged(site, langs, on_missing, on_found, found))  #376 (line in Coconut source)

    result, value = await maybe(  #371 (line in Coconut source)
        RWST.__pure__((FormMissing(), maybe(Left(""), Right, default))),  #372 (line in Coconut source)
        (((lambda _coconut_lambda_arg_0: ([(lift(_parsed(  #373 (line in Coconut source)
            field, name, params.get(name, []), files.get(name, [])  #374 (line in Coconut source)
        )).__fmap__(  #375 (line in Coconut source)
            lambda found: _judged(site, langs, on_missing, on_found, found))) for  #376 (line in Coconut source)
        [params, files] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_4)),  #373 (line in Coconut source)
        sent)  #378 (line in Coconut source)
    render = lambda msg: toHtml(renderMessage(site, langs, msg))  #380 (line in Coconut source)
    return RWST.__pure__((  #381 (line in Coconut source)
        result,  #382 (line in Coconut source)
        FieldView(  #383 (line in Coconut source)
            fvLabel=render(fs.fsLabel),  #384 (line in Coconut source)
            fvTooltip=fs.fsTooltip.__fmap__(render),  #385 (line in Coconut source)
            fvId=ident_,  #386 (line in Coconut source)
            fvInput=field.fieldView(ident_, name, fs.fsAttrs, value, is_required),  #387 (line in Coconut source)
            fvErrors=_only_error(result),  #388 (line in Coconut source)
            fvRequired=is_required)))  #389 (line in Coconut source)



@_coconut_tco  #394 (line in Coconut source)
def _parsed(  #394 (line in Coconut source)
    field: Field[T.Any, T.Any],  #395 (line in Coconut source)
    name: str,  #396 (line in Coconut source)
    values: _coconut.typing.Sequence[str],  #397 (line in Coconut source)
    files: _coconut.typing.Sequence[FileInfo]  #398 (line in Coconut source)
    ) -> T.Any:  #399 (line in Coconut source)
    """What a field makes of what was sent, which is noted for lookupRawFieldInput."""  #400 (line in Coconut source)
    return _coconut_tail_call_of((bind))(  #401 (line in Coconut source)
        (bind)(  #404 (line in Coconut source)
        (bind)(  #403 (line in Coconut source)
        T.cast(T.Any, _raw_field_input),  #402 (line in Coconut source)
        (lambda raw: liftIO(modifyIORef(raw.ref, lambda env: _coconut_frozendict({**env, name: values}))))),  #403 (line in Coconut source)
        (lambda _: field.fieldParse(values, files))),  #404 (line in Coconut source)
        (lambda found: pure((values, found))))  #405 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_parsed)  #394 (line in Coconut source)


if TYPE_CHECKING:  #409 (line in Coconut source)
    def _judged(site: T.Any, langs: _coconut.typing.Sequence[str], on_missing: _coconut.typing.Callable[[T.Any, _coconut.typing.Sequence[str]], FormResult[T.Any]], on_found: _coconut.typing.Callable[[T.Any], FormResult[T.Any]], found: (_coconut.typing.Tuple[_coconut.typing.Sequence[str], Either[T.Any, Maybe[T.Any]]])) -> (_coconut.typing.Tuple[FormResult[T.Any], Either[str, T.Any]]):  #409 (line in Coconut source)
        """A field's result, and what to show as its value."""  #409 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_1() -> None:  #409 (line in Coconut source)
            if _coconut.isinstance(found, _coconut.tuple) and _coconut.len(found) == 2:  #409 (line in Coconut source)
                _coconut_exhaustiveness_field_0 = found[1]  #409 (line in Coconut source)
                if _coconut.isinstance(_coconut_exhaustiveness_field_0, _coconut.unhandled_data_type(Left, 1)[0] or Left):  #409 (line in Coconut source)
                    pass  #409 (line in Coconut source)
                elif _coconut.isinstance(_coconut_exhaustiveness_field_0, _coconut.unhandled_data_type(Right, 1)[0] or Right):  #409 (line in Coconut source)
                    _coconut.match_unhandled(_coconut_exhaustiveness_field_0)  #409 (line in Coconut source)
                    _coconut_exhaustiveness_field_1 = _coconut.data_fields_tuple(_coconut.fields_of(Right)(_coconut_exhaustiveness_field_0))[0]  #409 (line in Coconut source)
                    if _coconut.isinstance(_coconut_exhaustiveness_field_1, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing) or _coconut.isinstance(_coconut_exhaustiveness_field_1, _coconut.unhandled_data_type(Just, 1)[0] or Just):  #409 (line in Coconut source)
                        pass  #409 (line in Coconut source)
                    else:  #409 (line in Coconut source)
                        _coconut.match_must_be_total(_coconut_exhaustiveness_field_1)  #409 (line in Coconut source)
                else:  #409 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_exhaustiveness_field_0)  #409 (line in Coconut source)
            else:  #409 (line in Coconut source)
                _coconut.match_must_be_total(_coconut.tuple_leftover(found, found if not _coconut.isinstance(found, _coconut.tuple) else _coconut.typing.cast(_coconut.typing.NoReturn, None)))  #409 (line in Coconut source)
        _coconut_case_fields_3 = _coconut_match_fields(None, Left, 'Left', 1)  # type: _coconut_matched_fields  #418 (line in Coconut source)
        _coconut_case_fields_4 = _coconut_match_fields(None, Right, 'Right', 1)  # type: _coconut_matched_fields  #422 (line in Coconut source)
        _coconut_case_fields_5 = _coconut_match_fields(None, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #422 (line in Coconut source)
        _coconut_case_fields_6 = _coconut_match_fields(None, Right, 'Right', 1)  # type: _coconut_matched_fields  #424 (line in Coconut source)
        _coconut_case_fields_7 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #424 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((found,)))  #418 (line in Coconut source)
        if _coconut.isinstance(found, _coconut.abc.Sequence) and _coconut.len(found) == 2 and _coconut.bool():  #418 (line in Coconut source)
            _coconut_case_item_0 = found[1]  # pyright: ignore[reportGeneralTypeIssues]  #418 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_0, Left)  #418 (line in Coconut source)
            values = found[0]  # pyright: ignore[reportGeneralTypeIssues]  #418 (line in Coconut source)
            msg = _coconut.data_fields_tuple(_coconut.fields_of(Left)(_coconut_case_item_0))[0]  #419 (line in Coconut source)
            return (FormFailure([renderMessage(site, langs, msg),]),  #419 (line in Coconut source)
                Left(fromMaybe("", listToMaybe(values))))  #420 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((found,)))  #422 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(Nothing, _coconut.typing.cast(Nothing, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #422 (line in Coconut source)
        if _coconut.isinstance(found, _coconut.abc.Sequence) and _coconut.len(found) == 2 and _coconut.bool():  #422 (line in Coconut source)
            _coconut_case_item_1 = found[1]  # pyright: ignore[reportGeneralTypeIssues]  #422 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_1, Right)  #422 (line in Coconut source)
            _coconut_case_item_2 = _coconut.data_fields_tuple(_coconut.fields_of(Right)(_coconut_case_item_1))[0]  #422 (line in Coconut source)
            assert _coconut.is_instance(_coconut_case_item_2, _coconut_case_instance_0)  #422 (line in Coconut source)
            return (on_missing(site, langs), Left(""))  #423 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((found,)))  #424 (line in Coconut source)
        if _coconut.isinstance(found, _coconut.abc.Sequence) and _coconut.len(found) == 2 and _coconut.bool():  #424 (line in Coconut source)
            _coconut_case_item_3 = found[1]  # pyright: ignore[reportGeneralTypeIssues]  #424 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_3, Right)  #424 (line in Coconut source)
            _coconut_case_item_4 = _coconut.data_fields_tuple(_coconut.fields_of(Right)(_coconut_case_item_3))[0]  #424 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_4, Just)  #424 (line in Coconut source)
            x = _coconut.data_fields_tuple(_coconut.fields_of(Just)(_coconut_case_item_4))[0]  #424 (line in Coconut source)
            return (on_found(x), Right(x))  #424 (line in Coconut source)


        raise _coconut.NotImplementedError  #409 (line in Coconut source)
else:  #409 (line in Coconut source)
    @_coconut_match_params('5 site, langs, on_missing, on_found, found', {"site": 'T.Any', "langs": '_coconut.typing.Sequence[str]', "on_missing": '_coconut.typing.Callable[[T.Any, _coconut.typing.Sequence[str]], FormResult[T.Any]]', "on_found": '_coconut.typing.Callable[[T.Any], FormResult[T.Any]]', "found": '(_coconut.typing.Tuple[_coconut.typing.Sequence[str], Either[T.Any, Maybe[T.Any]]])', "return": '(_coconut.typing.Tuple[FormResult[T.Any], Either[str, T.Any]])'})  #409 (line in Coconut source)
    def _judged(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #409 (line in Coconut source)
        """A field's result, and what to show as its value."""  #409 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #409 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #409 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #409 (line in Coconut source)
        if not TYPE_CHECKING:  #409 (line in Coconut source)
            _coconut_match_temp_15 = _coconut_sentinel  #409 (line in Coconut source)
        if not _coconut_match_check_2:  #418 (line in Coconut source)
            if not TYPE_CHECKING:  #418 (line in Coconut source)
                _coconut_case_fact_0 = (_coconut.len(_coconut_match_args[4]) if (_coconut.isinstance(_coconut_match_args[4], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[4], _coconut.list) or _coconut.isinstance(_coconut_match_args[4], _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_args[4], "ndim", 1) != 0)) else -1) if _coconut_match_args_len == 5 else -1  #418 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0 == 2:  #418 (line in Coconut source)
                if _coconut_match_args_len == 5 and not _coconut_match_kwargs or (_coconut_match_args_len == 5) and ("site" not in _coconut_match_kwargs) and ("langs" not in _coconut_match_kwargs):  #418 (line in Coconut source)
                    _coconut_match_set_name_site = _coconut_match_args[0]  #418 (line in Coconut source)
                    _coconut_match_set_name_langs = _coconut_match_args[1]  #418 (line in Coconut source)
                    _coconut_match_temp_16 = _coconut_match_args[4]  #418 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_16, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_16, _coconut.list) or _coconut.isinstance(_coconut_match_temp_16, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_16, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_16) == 2):  #418 (line in Coconut source)
                        _coconut_match_set_name_values = _coconut_match_temp_16[0]  #418 (line in Coconut source)
                        _coconut_match_temp_17 = _coconut_match_temp_16[1]  #418 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_17, Left if TYPE_CHECKING or _coconut_type(Left) is _coconut_type else _coconut_checkable(Left)):  #418 (line in Coconut source)
                            _coconut_match_temp_18 = _coconut_match_fields(_coconut_match_temp_17, Left, 'Left', 1)  # type: _coconut_matched_fields  #418 (line in Coconut source)
                            if _coconut_match_temp_18 is not None:  #418 (line in Coconut source)
                                _coconut_match_set_name_msg = _coconut_match_temp_18[0]  #418 (line in Coconut source)
                                if not _coconut_match_kwargs:  #418 (line in Coconut source)
                                    _coconut_match_check_2 = True  #418 (line in Coconut source)
                            elif not TYPE_CHECKING and _coconut_match_temp_18 is None:  #418 (line in Coconut source)
                                _coconut_match_check_2 = None  #418 (line in Coconut source)
                                _coconut_match_left_out_2 = (_coconut_match_temp_17, Left, 'Left', 1, ())  #418 (line in Coconut source)
                if _coconut_match_check_2:  #418 (line in Coconut source)
                    site = _coconut_match_set_name_site  #418 (line in Coconut source)
                    langs = _coconut_match_set_name_langs  #418 (line in Coconut source)
                    values = _coconut_match_set_name_values  #418 (line in Coconut source)
                    msg = _coconut_match_set_name_msg  #418 (line in Coconut source)
                    if _coconut_match_check_2 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_16, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_16, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_16, _coconut.str_like_types)):  #418 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(site, langs, _, _, (values, Left(msg)))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #418 (line in Coconut source)

                    return (FormFailure([renderMessage(site, langs, msg),]),  #419 (line in Coconut source)
                        Left(fromMaybe("", listToMaybe(values))))  #420 (line in Coconut source)

        if not _coconut_match_check_2:  #422 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0 == 2:  #422 (line in Coconut source)
                if _coconut_match_args_len == 5 and not _coconut_match_kwargs or (_coconut_match_args_len == 5) and ("site" not in _coconut_match_kwargs) and ("langs" not in _coconut_match_kwargs) and ("on_missing" not in _coconut_match_kwargs):  #422 (line in Coconut source)
                    _coconut_match_set_name_site = _coconut_match_args[0]  #422 (line in Coconut source)
                    _coconut_match_set_name_langs = _coconut_match_args[1]  #422 (line in Coconut source)
                    _coconut_match_set_name_on_missing = _coconut_match_args[2]  #422 (line in Coconut source)
                    _coconut_match_temp_19 = _coconut_match_args[4]  #422 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_19, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_19, _coconut.list) or _coconut.isinstance(_coconut_match_temp_19, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_19, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_19) == 2):  #422 (line in Coconut source)
                        _coconut_match_temp_20 = _coconut_match_temp_19[1]  #422 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_20, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right)):  #422 (line in Coconut source)
                            _coconut_match_temp_15 = _coconut_match_fields(_coconut_match_temp_20, Right, 'Right', 1)  # type: _coconut_matched_fields  #422 (line in Coconut source)
                            if _coconut_match_temp_15 is not None:  #422 (line in Coconut source)
                                _coconut_match_temp_21 = _coconut_match_temp_15[0]  #422 (line in Coconut source)
                                if _coconut.isinstance(_coconut_match_temp_21, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #422 (line in Coconut source)
                                    _coconut_match_temp_22 = _coconut_match_fields(_coconut_match_temp_21, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #422 (line in Coconut source)
                                    if _coconut_match_temp_22 is not None:  #422 (line in Coconut source)
                                        if not _coconut_match_kwargs:  #422 (line in Coconut source)
                                            _coconut_match_check_2 = True  #422 (line in Coconut source)
                                    elif not TYPE_CHECKING and _coconut_match_temp_22 is None:  #422 (line in Coconut source)
                                        _coconut_match_check_2 = None  #422 (line in Coconut source)
                                        _coconut_match_left_out_2 = (_coconut_match_temp_21, Nothing, 'Nothing', 0, ())  #422 (line in Coconut source)
                            elif not TYPE_CHECKING and _coconut_match_temp_15 is None:  #422 (line in Coconut source)
                                _coconut_match_check_2 = None  #422 (line in Coconut source)
                                _coconut_match_left_out_2 = (_coconut_match_temp_20, Right, 'Right', 1, ())  #422 (line in Coconut source)
                if _coconut_match_check_2:  #422 (line in Coconut source)
                    site = _coconut_match_set_name_site  #422 (line in Coconut source)
                    langs = _coconut_match_set_name_langs  #422 (line in Coconut source)
                    on_missing = _coconut_match_set_name_on_missing  #422 (line in Coconut source)
                    if _coconut_match_check_2 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_19, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_19, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_19, _coconut.str_like_types)):  #422 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(site, langs, on_missing, _, (_, Right(Nothing())))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #422 (line in Coconut source)

                    return (on_missing(site, langs), Left(""))  #423 (line in Coconut source)

        if not _coconut_match_check_2:  #424 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0 == 2:  #424 (line in Coconut source)
                if _coconut_match_args_len == 5 and not _coconut_match_kwargs or (_coconut_match_args_len == 5) and ("on_found" not in _coconut_match_kwargs):  #424 (line in Coconut source)
                    _coconut_match_set_name_on_found = _coconut_match_args[3]  #424 (line in Coconut source)
                    _coconut_match_temp_23 = _coconut_match_args[4]  #424 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_23, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_23, _coconut.list) or _coconut.isinstance(_coconut_match_temp_23, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_23, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_23) == 2):  #424 (line in Coconut source)
                        _coconut_match_temp_24 = _coconut_match_temp_23[1]  #424 (line in Coconut source)
                        if (not TYPE_CHECKING and _coconut_match_temp_15 is _coconut_match_temp_24 or _coconut.isinstance(_coconut_match_temp_24, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right))):  #424 (line in Coconut source)
                            _coconut_match_temp_25 = _coconut_match_fields(_coconut_match_temp_24, Right, 'Right', 1) if TYPE_CHECKING or _coconut_match_temp_15 is not _coconut_match_temp_24 else _coconut_match_temp_24  # type: _coconut_matched_fields  #424 (line in Coconut source)
                            if _coconut_match_temp_25 is not None:  #424 (line in Coconut source)
                                _coconut_match_temp_26 = _coconut_match_temp_25[0]  #424 (line in Coconut source)
                                if _coconut.isinstance(_coconut_match_temp_26, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #424 (line in Coconut source)
                                    _coconut_match_temp_27 = _coconut_match_fields(_coconut_match_temp_26, Just, 'Just', 1)  # type: _coconut_matched_fields  #424 (line in Coconut source)
                                    if _coconut_match_temp_27 is not None:  #424 (line in Coconut source)
                                        _coconut_match_set_name_x = _coconut_match_temp_27[0]  #424 (line in Coconut source)
                                        if not _coconut_match_kwargs:  #424 (line in Coconut source)
                                            _coconut_match_check_2 = True  #424 (line in Coconut source)
                                    elif not TYPE_CHECKING and _coconut_match_temp_27 is None:  #424 (line in Coconut source)
                                        _coconut_match_check_2 = None  #424 (line in Coconut source)
                                        _coconut_match_left_out_2 = (_coconut_match_temp_26, Just, 'Just', 1, ())  #424 (line in Coconut source)
                            elif not TYPE_CHECKING and _coconut_match_temp_25 is None:  #424 (line in Coconut source)
                                _coconut_match_check_2 = None  #424 (line in Coconut source)
                                _coconut_match_left_out_2 = (_coconut_match_temp_24, Right, 'Right', 1, ())  #424 (line in Coconut source)
                if _coconut_match_check_2:  #424 (line in Coconut source)
                    on_found = _coconut_match_set_name_on_found  #424 (line in Coconut source)
                    x = _coconut_match_set_name_x  #424 (line in Coconut source)
                    if _coconut_match_check_2 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_23, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_23, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_23, _coconut.str_like_types)):  #424 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(_, _, _, on_found, (_, Right(Just(x))))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #424 (line in Coconut source)

                    return (on_found(x), Right(x))  #424 (line in Coconut source)



        if not _coconut_match_check_2:  #409 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _judged', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_2 is None and _coconut_match_left_out_2)  #409 (line in Coconut source)




if TYPE_CHECKING:  #427 (line in Coconut source)
    @_coconut_tco  #427 (line in Coconut source)
    def _only_error(result: FormResult[T.Any]) -> Maybe[Html]:  #427 (line in Coconut source)

        _coconut_case_fields_8 = _coconut_match_fields(None, FormFailure, 'FormFailure', 1)  # type: _coconut_matched_fields  #429 (line in Coconut source)
        if _coconut.isinstance(result, FormFailure) and _coconut.bool():  #429 (line in Coconut source)
            _coconut_case_item_5 = _coconut.data_fields_tuple(_coconut.fields_of(FormFailure)(result))[0]  #429 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_5, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_5, (_coconut.str, _coconut.bytes))  #429 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_5) == 1  #429 (line in Coconut source)
            e = _coconut_case_item_5[0]  # pyright: ignore[reportGeneralTypeIssues]  #429 (line in Coconut source)
            return Just(toHtml(e))  #429 (line in Coconut source)
        return nothing  #430 (line in Coconut source)


# Running forms:


else:  #427 (line in Coconut source)
    @_coconut_tco  #427 (line in Coconut source)
    @_coconut_match_params('1 result', {"result": 'FormResult[T.Any]', "return": 'Maybe[Html]'})  #427 (line in Coconut source)
    def _only_error(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #427 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #427 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #427 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #427 (line in Coconut source)
        if not _coconut_match_check_3:  #429 (line in Coconut source)
            if _coconut_match_args_len == 1:  #429 (line in Coconut source)
                _coconut_match_temp_28 = _coconut_match_args[0]  #429 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_28, FormFailure if TYPE_CHECKING or _coconut_type(FormFailure) is _coconut_type else _coconut_checkable(FormFailure)):  #429 (line in Coconut source)
                    _coconut_match_temp_29 = _coconut_match_fields(_coconut_match_temp_28, FormFailure, 'FormFailure', 1)  # type: _coconut_matched_fields  #429 (line in Coconut source)
                    if _coconut_match_temp_29 is not None:  #429 (line in Coconut source)
                        _coconut_match_temp_30 = _coconut_match_temp_29[0]  #429 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_30, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_30, _coconut.list) or _coconut.isinstance(_coconut_match_temp_30, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_30, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_30) == 1):  #429 (line in Coconut source)
                            _coconut_match_set_name_e = _coconut_match_temp_30[0]  #429 (line in Coconut source)
                            if not _coconut_match_kwargs:  #429 (line in Coconut source)
                                _coconut_match_check_3 = True  #429 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_29 is None:  #429 (line in Coconut source)
                        _coconut_match_check_3 = None  #429 (line in Coconut source)
                        _coconut_match_left_out_3 = (_coconut_match_temp_28, FormFailure, 'FormFailure', 1, ())  #429 (line in Coconut source)
            if _coconut_match_check_3:  #429 (line in Coconut source)
                e = _coconut_match_set_name_e  #429 (line in Coconut source)
                if _coconut_match_check_3 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_30, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_30, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_30, _coconut.str_like_types)):  #429 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(FormFailure([e]))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #429 (line in Coconut source)

                return _coconut_tail_call_of(Just)(toHtml(e))  #429 (line in Coconut source)

        if not _coconut_match_check_3:  #430 (line in Coconut source)
            if _coconut_match_args_len == 1:  #430 (line in Coconut source)
                if not _coconut_match_kwargs:  #430 (line in Coconut source)
                    _coconut_match_check_3 = True  #430 (line in Coconut source)
            if _coconut_match_check_3:  #430 (line in Coconut source)

                return nothing  #430 (line in Coconut source)






        if not _coconut_match_check_3:  #427 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _only_error', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_3 is None and _coconut_match_left_out_3)  #427 (line in Coconut source)




@_coconut_tco  #436 (line in Coconut source)
def _run(  #436 (line in Coconut source)
    form: MForm[T.Any, T.Any],  #437 (line in Coconut source)
    env: Maybe[(_coconut.typing.Tuple[Env, FileEnv])]  #438 (line in Coconut source)
    ) -> HandlerFor[T.Any, (_coconut.typing.Tuple[T.Any, Enctype])]:  #439 (line in Coconut source)
    """runFormGeneric"""  #440 (line in Coconut source)
    def _coconut_lambda_builder_3(_coconut_lambda_locals_3, _coconut_lambda_refs_3):  #441 (line in Coconut source)
        if TYPE_CHECKING:  #441 (line in Coconut source)
            langs = site = _coconut.typing.cast(_coconut.typing.Any, None)  #444 (line in Coconut source)
        else:  #441 (line in Coconut source)
            try: langs = _coconut_lambda_locals_3['langs'] if 'langs' in _coconut_lambda_locals_3 else _coconut_lambda_refs_3()[0]()  #441 (line in Coconut source)
            except _coconut.NameError: pass  #441 (line in Coconut source)
            try: site = _coconut_lambda_locals_3['site'] if 'site' in _coconut_lambda_locals_3 else _coconut_lambda_refs_3()[1]()  #441 (line in Coconut source)
            except _coconut.NameError: pass  #441 (line in Coconut source)
        if TYPE_CHECKING:  #441 (line in Coconut source)
            _coconut_lambda_5 = (lambda _coconut_lambda_arg_0: ([((x, mappend(UrlEncoded(), enctype))) for [x, enctype] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #445 (line in Coconut source)
        else:  #441 (line in Coconut source)
            @_coconut_match_params('1 _coconut_match_arg_0')  #441 (line in Coconut source)
            def _coconut_lambda_5(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #441 (line in Coconut source)
                if TYPE_CHECKING:  #441 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut.unmatched  #441 (line in Coconut source)
                    _coconut_match_set_name_enctype = _coconut.unmatched  #441 (line in Coconut source)
                    x = _coconut.unmatched  #445 (line in Coconut source)
                    enctype = _coconut.unmatched  #445 (line in Coconut source)
                _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #445 (line in Coconut source)

                _coconut_match_args_len = _coconut.len(_coconut_match_args)  #441 (line in Coconut source)
                if not (_coconut_match_args_len == 1):  #441 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((x, enctype))', _coconut_match_args, _coconut_match_kwargs)  #441 (line in Coconut source)
                _coconut_match_temp_31 = _coconut_match_args[0]  #441 (line in Coconut source)
                if not (((_coconut.isinstance(_coconut_match_temp_31, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_31, _coconut.list) or _coconut.isinstance(_coconut_match_temp_31, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_31, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_31) == 2)):  #441 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((x, enctype))', _coconut_match_args, _coconut_match_kwargs)  #441 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_31[0]  #441 (line in Coconut source)
                _coconut_match_set_name_enctype = _coconut_match_temp_31[1]  #441 (line in Coconut source)
                if _coconut_match_kwargs:  #441 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((x, enctype))', _coconut_match_args, _coconut_match_kwargs)  #441 (line in Coconut source)
                x = _coconut_match_set_name_x  #441 (line in Coconut source)
                enctype = _coconut_match_set_name_enctype  #441 (line in Coconut source)
                if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_31, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_31, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_31, _coconut.str_like_types)):  #441 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((x, enctype))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #441 (line in Coconut source)
                return (x, mappend(UrlEncoded(), enctype))  #445 (line in Coconut source)

        return _coconut_lambda_5  #441 (line in Coconut source)
    return _coconut_tail_call_of(liftHandler)(  #441 (line in Coconut source)
        (bind)  #442 (line in Coconut source)
        (  #441 (line in Coconut source)
        T.cast(T.Any, getYesod),  #442 (line in Coconut source)
            (lambda site: (bind)(T.cast(T.Any, languages),  #443 (line in Coconut source)
                (lambda langs: evalRWST(form, (env, site, langs), IntSingle(0)).__fmap__(  #444 (line in Coconut source)
                    ((lambda _coconut_lambda_arg_0: ([((x, mappend(UrlEncoded(), enctype))) for [x, enctype] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_builder_3(_coconut.locals(), TYPE_CHECKING or  #445 (line in Coconut source)
                (lambda: (lambda: langs, lambda: site, ))))))))))  #444 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_run)  #436 (line in Coconut source)


_coconut_typevar_A_10 = _coconut.typing.TypeVar("_coconut_typevar_A_10", infer_variance=True)  #452 (line in Coconut source)

@_coconut_tco  #453 (line in Coconut source)
def _grouped(pairs: _coconut.typing.Sequence[(_coconut.typing.Tuple[str, _coconut_typevar_A_10])]) -> T.Mapping[str, _coconut.typing.Sequence[_coconut_typevar_A_10]]:  #452 (line in Coconut source)
    """All of the values that each name has."""  #453 (line in Coconut source)
    return _coconut_tail_call_of(frozendict)(collectby(_coconut.operator.itemgetter((0)), pairs, _coconut.operator.itemgetter((1))))  #454 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_grouped)  #452 (line in Coconut source)


@do  #457 (line in Coconut source)
@_coconut_lazy_annotated  #458 (line in Coconut source)
async def _post_env() -> HandlerFor[T.Any, Maybe[(_coconut.typing.Tuple[Env, FileEnv])]]:  #458 (line in Coconut source)
    req = await getRequest  #459 (line in Coconut source)
    if req.reqWaiRequest.requestMethod == b"GET":  #460 (line in Coconut source)
        return HandlerFor.__pure__(nothing)  #461 (line in Coconut source)
    params, files = await runRequestBody  #462 (line in Coconut source)
    return HandlerFor.__pure__(Just((_grouped(params), _grouped(files))))  #463 (line in Coconut source)



@_coconut_tco  #466 (line in Coconut source)
def _token(req: YesodRequest) -> Html:  #466 (line in Coconut source)
    """A hidden field that other sites' pages can't know."""  #467 (line in Coconut source)
    return _coconut_tail_call_of(maybe)(  #468 (line in Coconut source)
        toHtml(""),  #469 (line in Coconut source)
        lambda token: shamlet(  #470 (line in Coconut source)
            "<input type=hidden name=#{key} value=#{token}>",  #471 (line in Coconut source)
            key=defaultCsrfParamName,  #472 (line in Coconut source)
            token=token),  #473 (line in Coconut source)
        req.reqToken)  #475 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_token)  #466 (line in Coconut source)


@do  #479 (line in Coconut source)
@_coconut_lazy_annotated  #480 (line in Coconut source)
async def _post(  #480 (line in Coconut source)
    form: _coconut.typing.Callable[[Html], MForm[T.Any, T.Any]],  #481 (line in Coconut source)
    env: Maybe[(_coconut.typing.Tuple[Env, FileEnv])]  #482 (line in Coconut source)
    ) -> HandlerFor[T.Any, (_coconut.typing.Tuple[(_coconut.typing.Tuple[FormResult[T.Any], T.Any]), Enctype])]:  #483 (line in Coconut source)
    """postHelper: checks the token."""  #484 (line in Coconut source)
    req = await getRequest  #485 (line in Coconut source)
    (result, view), enctype = await _run(form(_token(req)), env)  #486 (line in Coconut source)
    site = await getYesod  #487 (line in Coconut source)
    langs = await languages  #488 (line in Coconut source)
    return HandlerFor.__pure__(((  #489 (line in Coconut source)
            _if_real(  #491 (line in Coconut source)
                req.reqToken,  #492 (line in Coconut source)
                env,  #493 (line in Coconut source)
                renderMessage(site, langs, MsgCsrfWarning()),  #494 (line in Coconut source)
                result),  #495 (line in Coconut source)
            view),  #497 (line in Coconut source)
        enctype))  #499 (line in Coconut source)



if TYPE_CHECKING:  #503 (line in Coconut source)
    @_coconut_tco  #503 (line in Coconut source)
    def _if_real(token: Maybe[str], env: Maybe[(_coconut.typing.Tuple[Env, FileEnv])], warning: str, result: FormResult[T.Any]) -> FormResult[T.Any]:  #503 (line in Coconut source)
        """A form's result, unless it was sent by another site's page."""  #503 (line in Coconut source)

        _coconut_case_fields_9 = _coconut_match_fields(None, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #511 (line in Coconut source)
        _coconut_case_fields_10 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #512 (line in Coconut source)
        _coconut_case_fields_11 = _coconut_match_fields(None, FormSuccess, 'FormSuccess', 1)  # type: _coconut_matched_fields  #512 (line in Coconut source)
        _coconut_case_instance_1 = _coconut.instance_of(Nothing, _coconut.typing.cast(Nothing, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #511 (line in Coconut source)
        if _coconut.is_instance(env, _coconut_case_instance_1):  #511 (line in Coconut source)
            return FormMissing()  #511 (line in Coconut source)
        _coconut_case_item_6 = result  #512 (line in Coconut source)
        if _coconut.isinstance(env, Just) and _coconut.bool():  #514 (line in Coconut source)
            _coconut_case_item_7 = _coconut.data_fields_tuple(_coconut.fields_of(Just)(env))[0]  #514 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_7, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_7, (_coconut.str, _coconut.bytes))  #516 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_7) == 2  #516 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_6, FormSuccess)  #516 (line in Coconut source)
            params = _coconut_case_item_7[0]  # pyright: ignore[reportGeneralTypeIssues]  #512 (line in Coconut source)
            if not _same_token(params.get(defaultCsrfParamName), token):  #517 (line in Coconut source)
                return FormFailure([warning,])  #518 (line in Coconut source)
        return result  #519 (line in Coconut source)


else:  #503 (line in Coconut source)
    @_coconut_tco  #503 (line in Coconut source)
    @_coconut_match_params('2 token, env, warning, result', {"token": 'Maybe[str]', "env": 'Maybe[(_coconut.typing.Tuple[Env, FileEnv])]', "warning": 'str', "result": 'FormResult[T.Any]', "return": 'FormResult[T.Any]'})  #503 (line in Coconut source)
    def _if_real(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #503 (line in Coconut source)
        """A form's result, unless it was sent by another site's page."""  #503 (line in Coconut source)

        _coconut_match_check_4 = False  # type: _coconut.bool  #503 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #503 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #503 (line in Coconut source)
        if not _coconut_match_check_4:  #511 (line in Coconut source)
            if _coconut_match_args_len == 4:  #511 (line in Coconut source)
                _coconut_match_temp_32 = _coconut_match_args[1]  #511 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_32, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #511 (line in Coconut source)
                    _coconut_match_temp_33 = _coconut_match_fields(_coconut_match_temp_32, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #511 (line in Coconut source)
                    if _coconut_match_temp_33 is not None:  #511 (line in Coconut source)
                        if not _coconut_match_kwargs:  #511 (line in Coconut source)
                            _coconut_match_check_4 = True  #511 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_33 is None:  #511 (line in Coconut source)
                        _coconut_match_check_4 = None  #511 (line in Coconut source)
                        _coconut_match_left_out_4 = (_coconut_match_temp_32, Nothing, 'Nothing', 0, ())  #511 (line in Coconut source)
            if _coconut_match_check_4:  #511 (line in Coconut source)

                return _coconut_tail_call_of(FormMissing)()  #511 (line in Coconut source)

        if not _coconut_match_check_4:  #512 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("token" not in _coconut_match_kwargs) and ("warning" not in _coconut_match_kwargs):  #512 (line in Coconut source)
                _coconut_match_set_name_token = _coconut_match_args[0]  #512 (line in Coconut source)
                _coconut_match_temp_34 = _coconut_match_args[1]  #512 (line in Coconut source)
                _coconut_match_set_name_warning = _coconut_match_args[2]  #512 (line in Coconut source)
                _coconut_match_temp_35 = _coconut_match_args[3]  #512 (line in Coconut source)
                if (  #512 (line in Coconut source)
                    _coconut.isinstance(_coconut_match_temp_34,  #513 (line in Coconut source)
                    Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just))) and (  #514 (line in Coconut source)
                    _coconut.isinstance(_coconut_match_temp_35,  #515 (line in Coconut source)
                    FormSuccess if TYPE_CHECKING or _coconut_type(FormSuccess) is _coconut_type else _coconut_checkable(FormSuccess))):  #516 (line in Coconut source)
                    _coconut_match_temp_36 = _coconut_match_fields(_coconut_match_temp_34, Just, 'Just', 1)  # type: _coconut_matched_fields  #512 (line in Coconut source)
                    _coconut_match_temp_37 = _coconut_match_fields(_coconut_match_temp_35, FormSuccess, 'FormSuccess', 1)  # type: _coconut_matched_fields  #512 (line in Coconut source)
                    if (_coconut_match_temp_36 is not None) and (_coconut_match_temp_37 is not None):  #512 (line in Coconut source)
                        _coconut_match_temp_38 = _coconut_match_temp_36[0]  #512 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_38, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_38, _coconut.list) or _coconut.isinstance(_coconut_match_temp_38, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_38, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_38) == 2):  #512 (line in Coconut source)
                            _coconut_match_set_name_params = _coconut_match_temp_38[0]  #512 (line in Coconut source)
                            if not _coconut_match_kwargs:  #512 (line in Coconut source)
                                _coconut_match_check_4 = True  #512 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_36 is None:  #512 (line in Coconut source)
                        _coconut_match_check_4 = None  #512 (line in Coconut source)
                        _coconut_match_left_out_4 = (_coconut_match_temp_34, Just, 'Just', 1, ())  #512 (line in Coconut source)
            if _coconut_match_check_4:  #512 (line in Coconut source)
                token = _coconut_match_set_name_token  #512 (line in Coconut source)
                params = _coconut_match_set_name_params  #512 (line in Coconut source)
                warning = _coconut_match_set_name_warning  #512 (line in Coconut source)
                if not _same_token(params.get(defaultCsrfParamName), token):  #517 (line in Coconut source)
                    if _coconut_match_check_4 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_38, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_38, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_38, _coconut.str_like_types)):  #512 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(token, Just((params, _)), warning, FormSuccess(_), if not _same_token(params.get(defaultCsrfParamName), token))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #512 (line in Coconut source)

                    return _coconut_tail_call_of(FormFailure)([warning,])  #518 (line in Coconut source)
                else:  #517 (line in Coconut source)
                    _coconut_match_check_4 = False  #512 (line in Coconut source)

        if not _coconut_match_check_4:  #519 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ((_coconut_match_args_len > 3) != ("result" in _coconut_match_kwargs)):  #519 (line in Coconut source)
                _coconut_match_temp_39 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("result")  #519 (line in Coconut source)
                _coconut_match_set_name_result = _coconut_match_temp_39  #519 (line in Coconut source)
                if not _coconut_match_kwargs:  #519 (line in Coconut source)
                    _coconut_match_check_4 = True  #519 (line in Coconut source)
            if _coconut_match_check_4:  #519 (line in Coconut source)
                result = _coconut_match_set_name_result  #519 (line in Coconut source)

                return result  #519 (line in Coconut source)



        if not _coconut_match_check_4:  #503 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _if_real', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_4 is None and _coconut_match_left_out_4)  #503 (line in Coconut source)




if TYPE_CHECKING:  #522 (line in Coconut source)
    @_coconut_tco  #522 (line in Coconut source)
    def _same_token(sent: _coconut.typing.Optional[_coconut.typing.Sequence[str]], token: Maybe[str]) -> bool:  #522 (line in Coconut source)

        _coconut_case_fields_12 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #524 (line in Coconut source)
        _coconut_case_fields_13 = _coconut_match_fields(None, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #525 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((sent,)))  #524 (line in Coconut source)
        _coconut_case_item_8 = sent  #524 (line in Coconut source)
        if _coconut.isinstance(token, Just) and _coconut.bool():  #524 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_8, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_8, (_coconut.str, _coconut.bytes))  #524 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_8) == 1  #524 (line in Coconut source)
            _coconut_case_sent_0 = _coconut_case_item_8[0]  # pyright: ignore[reportGeneralTypeIssues]  #524 (line in Coconut source)
            _coconut_case_token_0 = _coconut.data_fields_tuple(_coconut.fields_of(Just)(token))[0]  #524 (line in Coconut source)
            return _secrets.compare_digest(_coconut_case_sent_0.encode(), _coconut_case_token_0.encode())  #524 (line in Coconut source)
        _coconut_case_instance_2 = _coconut.instance_of(Nothing, _coconut.typing.cast(Nothing, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #525 (line in Coconut source)
        if sent is None and _coconut.is_instance(token, _coconut_case_instance_2):  #525 (line in Coconut source)
            return True  #525 (line in Coconut source)
        return False  #526 (line in Coconut source)


else:  #522 (line in Coconut source)
    @_coconut_tco  #522 (line in Coconut source)
    @_coconut_match_params('2 sent, token', {"sent": '_coconut.typing.Optional[_coconut.typing.Sequence[str]]', "token": 'Maybe[str]', "return": 'bool'})  #522 (line in Coconut source)
    def _same_token(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #522 (line in Coconut source)

        _coconut_match_check_5 = False  # type: _coconut.bool  #522 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #522 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #522 (line in Coconut source)
        if not _coconut_match_check_5:  #524 (line in Coconut source)
            if _coconut_match_args_len == 2:  #524 (line in Coconut source)
                _coconut_match_temp_40 = _coconut_match_args[0]  #524 (line in Coconut source)
                _coconut_match_temp_41 = _coconut_match_args[1]  #524 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_40, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_40, _coconut.list) or _coconut.isinstance(_coconut_match_temp_40, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_40, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_40) == 1) and (_coconut.isinstance(_coconut_match_temp_41, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just))):  #524 (line in Coconut source)
                    _coconut_match_set_name_sent = _coconut_match_temp_40[0]  #524 (line in Coconut source)
                    _coconut_match_temp_42 = _coconut_match_fields(_coconut_match_temp_41, Just, 'Just', 1)  # type: _coconut_matched_fields  #524 (line in Coconut source)
                    if _coconut_match_temp_42 is not None:  #524 (line in Coconut source)
                        _coconut_match_set_name_token = _coconut_match_temp_42[0]  #524 (line in Coconut source)
                        if not _coconut_match_kwargs:  #524 (line in Coconut source)
                            _coconut_match_check_5 = True  #524 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_42 is None:  #524 (line in Coconut source)
                        _coconut_match_check_5 = None  #524 (line in Coconut source)
                        _coconut_match_left_out_5 = (_coconut_match_temp_41, Just, 'Just', 1, ())  #524 (line in Coconut source)
            if _coconut_match_check_5:  #524 (line in Coconut source)
                sent = _coconut_match_set_name_sent  #524 (line in Coconut source)
                token = _coconut_match_set_name_token  #524 (line in Coconut source)
                if _coconut_match_check_5 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_40, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_40, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_40, _coconut.str_like_types)):  #524 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case([sent], Just(token))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #524 (line in Coconut source)

                return _coconut_tail_call_of(_secrets.compare_digest)(sent.encode(), token.encode())  #524 (line in Coconut source)

        if not _coconut_match_check_5:  #525 (line in Coconut source)
            if _coconut_match_args_len == 2:  #525 (line in Coconut source)
                if _coconut_match_args[0] is None:  #525 (line in Coconut source)
                    _coconut_match_temp_43 = _coconut_match_args[1]  #525 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_43, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #525 (line in Coconut source)
                        _coconut_match_temp_44 = _coconut_match_fields(_coconut_match_temp_43, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #525 (line in Coconut source)
                        if _coconut_match_temp_44 is not None:  #525 (line in Coconut source)
                            if not _coconut_match_kwargs:  #525 (line in Coconut source)
                                _coconut_match_check_5 = True  #525 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_44 is None:  #525 (line in Coconut source)
                            _coconut_match_check_5 = None  #525 (line in Coconut source)
                            _coconut_match_left_out_5 = (_coconut_match_temp_43, Nothing, 'Nothing', 0, ())  #525 (line in Coconut source)
            if _coconut_match_check_5:  #525 (line in Coconut source)

                return True  #525 (line in Coconut source)

        if not _coconut_match_check_5:  #526 (line in Coconut source)
            if _coconut_match_args_len == 2:  #526 (line in Coconut source)
                if not _coconut_match_kwargs:  #526 (line in Coconut source)
                    _coconut_match_check_5 = True  #526 (line in Coconut source)
            if _coconut_match_check_5:  #526 (line in Coconut source)

                return False  #526 (line in Coconut source)



        if not _coconut_match_check_5:  #522 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _same_token', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_5 is None and _coconut_match_left_out_5)  #522 (line in Coconut source)




_coconut_typevar_A_11 = _coconut.typing.TypeVar("_coconut_typevar_A_11", infer_variance=True)  #529 (line in Coconut source)
_coconut_typevar_X_0 = _coconut.typing.TypeVar("_coconut_typevar_X_0", infer_variance=True)  #529 (line in Coconut source)

@_coconut_tco  #540 (line in Coconut source)
def runFormPost(  #529 (line in Coconut source)
    form: _coconut.typing.Callable[[Html], MForm[T.Any, (_coconut.typing.Tuple[FormResult[_coconut_typevar_A_11], _coconut_typevar_X_0])]]  #530 (line in Coconut source)
    ) -> HandlerFor[T.Any, (_coconut.typing.Tuple[(_coconut.typing.Tuple[FormResult[_coconut_typevar_A_11], _coconut_typevar_X_0]), Enctype])]:  #531 (line in Coconut source)
    """
    runFormPost ::
        (RenderMessage (HandlerSite m) FormMessage, MonadResource m, MonadHandler m)
        => (Html -> MForm m (FormResult a, xml)) -> m ((FormResult a, xml), Enctype)
    -- what was POSTed, and the form, to show it (again):
    --      (result, widget), enctype = await runFormPost(renderDivs$(personForm()))
    --  The HTML that the form is given has to be in it: it's a token that only
    --  this site's own pages have.
    """  #540 (line in Coconut source)
    return _coconut_tail_call_of((bind))(T.cast(T.Any, _post_env()), _coconut_partial(_post, form))  #541 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runFormPost)  #529 (line in Coconut source)


_coconut_typevar_A_12 = _coconut.typing.TypeVar("_coconut_typevar_A_12", infer_variance=True)  #544 (line in Coconut source)
_coconut_typevar_X_1 = _coconut.typing.TypeVar("_coconut_typevar_X_1", infer_variance=True)  #544 (line in Coconut source)

@_coconut_tco  #552 (line in Coconut source)
def generateFormPost(  #544 (line in Coconut source)
    form: _coconut.typing.Callable[[Html], MForm[T.Any, (_coconut.typing.Tuple[FormResult[_coconut_typevar_A_12], _coconut_typevar_X_1])]]  #545 (line in Coconut source)
    ) -> HandlerFor[T.Any, (_coconut.typing.Tuple[_coconut_typevar_X_1, Enctype])]:  #546 (line in Coconut source)
    """
    generateFormPost ::
        (RenderMessage (HandlerSite m) FormMessage, MonadHandler m)
        => (Html -> MForm m (FormResult a, xml)) -> m (xml, Enctype)
    -- a form that will be POSTed, as it is before anything was
    """  #552 (line in Coconut source)
    if TYPE_CHECKING:  #553 (line in Coconut source)
        _coconut_lambda_6 = (lambda _coconut_lambda_arg_0: ([((view, enctype)) for [_coconut_lambda_arg_0_0, enctype] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ()) for [_coconut_wildcard, view] in ((_coconut_lambda_arg_0_0,) if _coconut.isinstance(_coconut_lambda_arg_0_0, _coconut.abc.Iterable) else ())][0]))  #553 (line in Coconut source)
    else:  #553 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #553 (line in Coconut source)
        def _coconut_lambda_6(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #553 (line in Coconut source)
            if TYPE_CHECKING:  #553 (line in Coconut source)
                _coconut_match_set_name_view = _coconut.unmatched  #553 (line in Coconut source)
                _coconut_match_set_name_enctype = _coconut.unmatched  #553 (line in Coconut source)
                view = _coconut.unmatched  #553 (line in Coconut source)
                enctype = _coconut.unmatched  #553 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #553 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #553 (line in Coconut source)
            if not (_coconut_match_args_len == 1):  #553 (line in Coconut source)
                raise _coconut_FunctionMatchError('def (((_, view), enctype))', _coconut_match_args, _coconut_match_kwargs)  #553 (line in Coconut source)
            _coconut_match_temp_45 = _coconut_match_args[0]  #553 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_45, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_45, _coconut.list) or _coconut.isinstance(_coconut_match_temp_45, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_45, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_45) == 2)):  #553 (line in Coconut source)
                raise _coconut_FunctionMatchError('def (((_, view), enctype))', _coconut_match_args, _coconut_match_kwargs)  #553 (line in Coconut source)
            _coconut_match_temp_46 = _coconut_match_temp_45[0]  #553 (line in Coconut source)
            _coconut_match_set_name_enctype = _coconut_match_temp_45[1]  #553 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_46, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_46, _coconut.list) or _coconut.isinstance(_coconut_match_temp_46, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_46, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_46) == 2)):  #553 (line in Coconut source)
                raise _coconut_FunctionMatchError('def (((_, view), enctype))', _coconut_match_args, _coconut_match_kwargs)  #553 (line in Coconut source)
            _coconut_match_set_name_view = _coconut_match_temp_46[1]  #553 (line in Coconut source)
            if _coconut_match_kwargs:  #553 (line in Coconut source)
                raise _coconut_FunctionMatchError('def (((_, view), enctype))', _coconut_match_args, _coconut_match_kwargs)  #553 (line in Coconut source)
            view = _coconut_match_set_name_view  #553 (line in Coconut source)
            enctype = _coconut_match_set_name_enctype  #553 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_45, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_45, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_45, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_46, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_46, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_46, _coconut.str_like_types)):  #553 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def (((_, view), enctype))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #553 (line in Coconut source)
            return (view, enctype)  #553 (line in Coconut source)

    return _coconut_tail_call_of(_post(form, nothing).__fmap__)(((lambda _coconut_lambda_arg_0: ([((view, enctype)) for [_coconut_lambda_arg_0_0, enctype] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ()) for [_coconut_wildcard, view] in ((_coconut_lambda_arg_0_0,) if _coconut.isinstance(_coconut_lambda_arg_0_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_6))  #553 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(generateFormPost)  #544 (line in Coconut source)


class _PRGStash(_coconut.NamedTuple("_PRGStash", [("env", 'Maybe[Env]')])):  #556 (line in Coconut source)
    """newtype PRGStash = PRGStash (Maybe Env)"""  #557 (line in Coconut source)


    __slots__ = ()  #556 (line in Coconut source)
    _coconut_is_data = True  #556 (line in Coconut source)
    __match_args__ = ('env',)  #556 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #556 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #556 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #556 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #556 (line in Coconut source)
    def __eq__(self, other):  #556 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #556 (line in Coconut source)
    def __hash__(self):  #556 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #556 (line in Coconut source)
    if not TYPE_CHECKING:  #556 (line in Coconut source)
        env: Maybe[Env]  #556 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #556 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #556 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #556 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #556 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #556 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (env,) = _coconut.data_field_getters(1)  #556 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #556 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('env',))  #556 (line in Coconut source)

_coconut_typevar_A_13 = _coconut.typing.TypeVar("_coconut_typevar_A_13", infer_variance=True)  #561 (line in Coconut source)
_coconut_typevar_X_2 = _coconut.typing.TypeVar("_coconut_typevar_X_2", infer_variance=True)  #561 (line in Coconut source)

@do  #560 (line in Coconut source)
@_coconut_lazy_annotated  #561 (line in Coconut source)
async def runFormPRG(  #561 (line in Coconut source)
    form: _coconut.typing.Callable[[Html], MForm[T.Any, (_coconut.typing.Tuple[FormResult[_coconut_typevar_A_13], _coconut_typevar_X_2])]]  #562 (line in Coconut source)
    ) -> HandlerFor[T.Any, (_coconut.typing.Tuple[(_coconut.typing.Tuple[FormResult[_coconut_typevar_A_13], _coconut_typevar_X_2]), Enctype])]:  #563 (line in Coconut source)
    """
    runFormPRG ::
        (RenderMessage (HandlerSite m) FormMessage, MonadResource m, MonadHandler m)
        => (Html -> MForm m (FormResult a, xml)) -> m ((FormResult a, xml), Enctype)
    -- runFormPost for a page that always redirects after a POST, to itself if
    --  something was wrong, so that reloading it doesn't send the form again.
    --  What was sent is kept in the session until the page is shown.
    """  #571 (line in Coconut source)
    req = await getRequest  #572 (line in Coconut source)
    wai = req.reqWaiRequest  #573 (line in Coconut source)
    key = _prg_session_key(wai)  #574 (line in Coconut source)
    if wai.requestMethod in (b"GET", b"HEAD"):  #575 (line in Coconut source)
        stash = await cachedBy(  #576 (line in Coconut source)
            _PRGStash, key.encode(), _take_stash(key, wai.requestMethod))  #577 (line in Coconut source)
        return maybe(  #579 (line in Coconut source)
            _post(form, nothing),  #580 (line in Coconut source)
            lambda env: _run(form(_token(req)), Just((env, _coconut_frozendict()))),  #581 (line in Coconut source)
            stash.env)  #582 (line in Coconut source)
    env = await _post_env()  #584 (line in Coconut source)
    found = await _post(form, env)  #585 (line in Coconut source)
    await _stash(key, found[0][0], env)  #586 (line in Coconut source)
    return HandlerFor.__pure__(found)  #587 (line in Coconut source)



@do  #590 (line in Coconut source)
@_coconut_lazy_annotated  #591 (line in Coconut source)
async def _take_stash(key: str, method: bytes) -> HandlerFor[T.Any, _PRGStash]:  #591 (line in Coconut source)
    saved = await lookupSessionBS(key)  #592 (line in Coconut source)
    await when(method != b"HEAD", deleteSession(key))  #593 (line in Coconut source)
    return HandlerFor.__pure__(  #594 (line in Coconut source)
        _PRGStash(saved.__bind__(_coconut_partial(decode, T.Dict[str, T.List[str]]))))  #595 (line in Coconut source)



if TYPE_CHECKING:  #599 (line in Coconut source)
    @_coconut_tco  #599 (line in Coconut source)
    def _stash(key: str, result: FormResult[T.Any], env: Maybe[(_coconut.typing.Tuple[Env, FileEnv])]) -> HandlerFor[T.Any, Unit]:  #599 (line in Coconut source)

        _coconut_case_fields_14 = _coconut_match_fields(None, FormSuccess, 'FormSuccess', 1)  # type: _coconut_matched_fields  #605 (line in Coconut source)
        _coconut_case_fields_15 = _coconut_match_fields(None, FormFailure, 'FormFailure', 1)  # type: _coconut_matched_fields  #606 (line in Coconut source)
        _coconut_case_fields_16 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #606 (line in Coconut source)
        if _coconut.isinstance(result, FormSuccess):  #605 (line in Coconut source)
            return deleteSession(key)  #605 (line in Coconut source)
        _coconut_case_item_9 = result  #606 (line in Coconut source)
        if _coconut.isinstance(env, Just) and _coconut.bool():  #606 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_9, FormFailure)  #606 (line in Coconut source)
            _coconut_case_item_10 = _coconut.data_fields_tuple(_coconut.fields_of(Just)(env))[0]  #606 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_10, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_10, (_coconut.str, _coconut.bytes))  #606 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_10) == 2  #606 (line in Coconut source)
            params = _coconut_case_item_10[0]  # pyright: ignore[reportGeneralTypeIssues]  #606 (line in Coconut source)
            return setSessionBS(  #606 (line in Coconut source)
                key,  #607 (line in Coconut source)
                encode({  #608 (line in Coconut source)
                    k: list(v) for k, v in params.items() if k != defaultCsrfParamName}))  #609 (line in Coconut source)
        return HandlerFor.__pure__(())  #612 (line in Coconut source)


else:  #599 (line in Coconut source)
    @_coconut_tco  #599 (line in Coconut source)
    @_coconut_match_params('3 key, result, env', {"key": 'str', "result": 'FormResult[T.Any]', "env": 'Maybe[(_coconut.typing.Tuple[Env, FileEnv])]', "return": 'HandlerFor[T.Any, Unit]'})  #599 (line in Coconut source)
    def _stash(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #599 (line in Coconut source)

        _coconut_match_check_6 = False  # type: _coconut.bool  #599 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #599 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #599 (line in Coconut source)
        if not _coconut_match_check_6:  #605 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("key" not in _coconut_match_kwargs):  #605 (line in Coconut source)
                _coconut_match_set_name_key = _coconut_match_args[0]  #605 (line in Coconut source)
                _coconut_match_temp_47 = _coconut_match_args[1]  #605 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_47, FormSuccess if TYPE_CHECKING or _coconut_type(FormSuccess) is _coconut_type else _coconut_checkable(FormSuccess)):  #605 (line in Coconut source)
                    _coconut_match_temp_48 = _coconut_match_fields(_coconut_match_temp_47, FormSuccess, 'FormSuccess', 1)  # type: _coconut_matched_fields  #605 (line in Coconut source)
                    if _coconut_match_temp_48 is not None:  #605 (line in Coconut source)
                        if not _coconut_match_kwargs:  #605 (line in Coconut source)
                            _coconut_match_check_6 = True  #605 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_48 is None:  #605 (line in Coconut source)
                        _coconut_match_check_6 = None  #605 (line in Coconut source)
                        _coconut_match_left_out_6 = (_coconut_match_temp_47, FormSuccess, 'FormSuccess', 1, ())  #605 (line in Coconut source)
            if _coconut_match_check_6:  #605 (line in Coconut source)
                key = _coconut_match_set_name_key  #605 (line in Coconut source)

                return _coconut_tail_call_of(deleteSession)(key)  #605 (line in Coconut source)

        if not _coconut_match_check_6:  #606 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("key" not in _coconut_match_kwargs):  #606 (line in Coconut source)
                _coconut_match_set_name_key = _coconut_match_args[0]  #606 (line in Coconut source)
                _coconut_match_temp_49 = _coconut_match_args[1]  #606 (line in Coconut source)
                _coconut_match_temp_50 = _coconut_match_args[2]  #606 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_temp_49, FormFailure if TYPE_CHECKING or _coconut_type(FormFailure) is _coconut_type else _coconut_checkable(FormFailure))) and (_coconut.isinstance(_coconut_match_temp_50, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just))):  #606 (line in Coconut source)
                    _coconut_match_temp_51 = _coconut_match_fields(_coconut_match_temp_49, FormFailure, 'FormFailure', 1)  # type: _coconut_matched_fields  #606 (line in Coconut source)
                    _coconut_match_temp_52 = _coconut_match_fields(_coconut_match_temp_50, Just, 'Just', 1)  # type: _coconut_matched_fields  #606 (line in Coconut source)
                    if (_coconut_match_temp_51 is not None) and (_coconut_match_temp_52 is not None):  #606 (line in Coconut source)
                        _coconut_match_temp_53 = _coconut_match_temp_52[0]  #606 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_53, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_53, _coconut.list) or _coconut.isinstance(_coconut_match_temp_53, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_53, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_53) == 2):  #606 (line in Coconut source)
                            _coconut_match_set_name_params = _coconut_match_temp_53[0]  #606 (line in Coconut source)
                            if not _coconut_match_kwargs:  #606 (line in Coconut source)
                                _coconut_match_check_6 = True  #606 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_51 is None:  #606 (line in Coconut source)
                        _coconut_match_check_6 = None  #606 (line in Coconut source)
                        _coconut_match_left_out_6 = (_coconut_match_temp_49, FormFailure, 'FormFailure', 1, ())  #606 (line in Coconut source)
            if _coconut_match_check_6:  #606 (line in Coconut source)
                key = _coconut_match_set_name_key  #606 (line in Coconut source)
                params = _coconut_match_set_name_params  #606 (line in Coconut source)
                if _coconut_match_check_6 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_53, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_53, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_53, _coconut.str_like_types)):  #606 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(key, FormFailure(_), Just((params, _)))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #606 (line in Coconut source)

                return _coconut_tail_call_of(setSessionBS)(  #606 (line in Coconut source)
                    key,  #607 (line in Coconut source)
                    encode({  #608 (line in Coconut source)
                        k: list(v) for k, v in params.items() if k != defaultCsrfParamName}))  #609 (line in Coconut source)

        if not _coconut_match_check_6:  #612 (line in Coconut source)
            if _coconut_match_args_len == 3:  #612 (line in Coconut source)
                if not _coconut_match_kwargs:  #612 (line in Coconut source)
                    _coconut_match_check_6 = True  #612 (line in Coconut source)
            if _coconut_match_check_6:  #612 (line in Coconut source)

                return _coconut_tail_call_of(HandlerFor.__pure__)(())  #612 (line in Coconut source)



        if not _coconut_match_check_6:  #599 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _stash', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_6 is None and _coconut_match_left_out_6)  #599 (line in Coconut source)




def _prg_session_key(req: Request) -> str:  #615 (line in Coconut source)
    return "_PRG:" + req.rawPathInfo.decode("utf-8", "replace")  #616 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_prg_session_key)  #615 (line in Coconut source)


_coconut_typevar_A_14 = _coconut.typing.TypeVar("_coconut_typevar_A_14", infer_variance=True)  #619 (line in Coconut source)

@_coconut_tco  #625 (line in Coconut source)
def runFormPostNoToken(  #619 (line in Coconut source)
    form: _coconut.typing.Callable[[Html], MForm[T.Any, _coconut_typevar_A_14]]  #620 (line in Coconut source)
    ) -> HandlerFor[T.Any, (_coconut.typing.Tuple[_coconut_typevar_A_14, Enctype])]:  #621 (line in Coconut source)
    """
    runFormPostNoToken :: MonadHandler m => (Html -> MForm m a) -> m (a, Enctype)
    -- without the token, so any other site's page can send the form too
    """  #625 (line in Coconut source)
    return _coconut_tail_call_of((bind))(T.cast(T.Any, _post_env()), (lambda env: _run(form(toHtml("")), env)))  #626 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runFormPostNoToken)  #619 (line in Coconut source)


_GET_KEY = "_hasdata"  #629 (line in Coconut source)


@_coconut_tco  #632 (line in Coconut source)
def _get_form(  #632 (line in Coconut source)
    form: _coconut.typing.Callable[[Html], MForm[T.Any, T.Any]],  #633 (line in Coconut source)
    env: Maybe[(_coconut.typing.Tuple[Env, FileEnv])]  #634 (line in Coconut source)
    ) -> HandlerFor[T.Any, (_coconut.typing.Tuple[T.Any, Enctype])]:  #635 (line in Coconut source)
    return _coconut_tail_call_of(_run)(form(shamlet("<input type=hidden name=#{key}>", key=_GET_KEY)), env)  #636 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_get_form)  #632 (line in Coconut source)


_coconut_typevar_A_15 = _coconut.typing.TypeVar("_coconut_typevar_A_15", infer_variance=True)  #640 (line in Coconut source)

@do  #639 (line in Coconut source)
@_coconut_lazy_annotated  #640 (line in Coconut source)
async def runFormGet(  #640 (line in Coconut source)
    form: _coconut.typing.Callable[[Html], MForm[T.Any, _coconut_typevar_A_15]]  #641 (line in Coconut source)
    ) -> HandlerFor[T.Any, (_coconut.typing.Tuple[_coconut_typevar_A_15, Enctype])]:  #642 (line in Coconut source)
    """
    runFormGet :: MonadHandler m => (Html -> MForm m a) -> m (a, Enctype)
    -- a form whose values are in the page's query. The HTML that it's given
    --  says that it was sent.
    """  #647 (line in Coconut source)
    params = (await getRequest).reqGetParams  #648 (line in Coconut source)
    return _get_form(  #649 (line in Coconut source)
        form,  #650 (line in Coconut source)
        Just((_grouped(params), _coconut_frozendict()))  #651 (line in Coconut source)
        if any((key == _GET_KEY for key, _ in params))  #652 (line in Coconut source)
        else nothing)  #653 (line in Coconut source)



_coconut_typevar_A_16 = _coconut.typing.TypeVar("_coconut_typevar_A_16", infer_variance=True)  #657 (line in Coconut source)
_coconut_typevar_X_3 = _coconut.typing.TypeVar("_coconut_typevar_X_3", infer_variance=True)  #657 (line in Coconut source)

@_coconut_tco  #662 (line in Coconut source)
def generateFormGet_(  #657 (line in Coconut source)
    form: _coconut.typing.Callable[[Html], MForm[T.Any, (_coconut.typing.Tuple[FormResult[_coconut_typevar_A_16], _coconut_typevar_X_3])]]  #658 (line in Coconut source)
    ) -> HandlerFor[T.Any, (_coconut.typing.Tuple[_coconut_typevar_X_3, Enctype])]:  #659 (line in Coconut source)
    """
    generateFormGet' :: MonadHandler m => (Html -> MForm m (FormResult a, xml)) -> m (xml, Enctype)
    """  #662 (line in Coconut source)
    if TYPE_CHECKING:  #663 (line in Coconut source)
        _coconut_lambda_7 = (lambda _coconut_lambda_arg_0: ([((view, enctype)) for [_coconut_lambda_arg_0_0, enctype] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ()) for [_coconut_wildcard, view] in ((_coconut_lambda_arg_0_0,) if _coconut.isinstance(_coconut_lambda_arg_0_0, _coconut.abc.Iterable) else ())][0]))  #664 (line in Coconut source)
    else:  #663 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #663 (line in Coconut source)
        def _coconut_lambda_7(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #663 (line in Coconut source)
            if TYPE_CHECKING:  #663 (line in Coconut source)
                _coconut_match_set_name_view = _coconut.unmatched  #663 (line in Coconut source)
                _coconut_match_set_name_enctype = _coconut.unmatched  #663 (line in Coconut source)
                view = _coconut.unmatched  #664 (line in Coconut source)
                enctype = _coconut.unmatched  #664 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #663 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #663 (line in Coconut source)
            if not (_coconut_match_args_len == 1):  #663 (line in Coconut source)
                raise _coconut_FunctionMatchError('def (((_, view), enctype))', _coconut_match_args, _coconut_match_kwargs)  #663 (line in Coconut source)
            _coconut_match_temp_54 = _coconut_match_args[0]  #663 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_54, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_54, _coconut.list) or _coconut.isinstance(_coconut_match_temp_54, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_54, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_54) == 2)):  #663 (line in Coconut source)
                raise _coconut_FunctionMatchError('def (((_, view), enctype))', _coconut_match_args, _coconut_match_kwargs)  #663 (line in Coconut source)
            _coconut_match_temp_55 = _coconut_match_temp_54[0]  #663 (line in Coconut source)
            _coconut_match_set_name_enctype = _coconut_match_temp_54[1]  #663 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_55, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_55, _coconut.list) or _coconut.isinstance(_coconut_match_temp_55, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_55, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_55) == 2)):  #663 (line in Coconut source)
                raise _coconut_FunctionMatchError('def (((_, view), enctype))', _coconut_match_args, _coconut_match_kwargs)  #663 (line in Coconut source)
            _coconut_match_set_name_view = _coconut_match_temp_55[1]  #663 (line in Coconut source)
            if _coconut_match_kwargs:  #663 (line in Coconut source)
                raise _coconut_FunctionMatchError('def (((_, view), enctype))', _coconut_match_args, _coconut_match_kwargs)  #663 (line in Coconut source)
            view = _coconut_match_set_name_view  #663 (line in Coconut source)
            enctype = _coconut_match_set_name_enctype  #663 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_54, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_54, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_54, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_55, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_55, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_55, _coconut.str_like_types)):  #663 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def (((_, view), enctype))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #663 (line in Coconut source)
            return (view, enctype)  #664 (line in Coconut source)

    return _coconut_tail_call_of(_get_form(form, nothing).__fmap__)(  #663 (line in Coconut source)
        ((lambda _coconut_lambda_arg_0: ([((view, enctype)) for [_coconut_lambda_arg_0_0, enctype] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ()) for [_coconut_wildcard, view] in ((_coconut_lambda_arg_0_0,) if _coconut.isinstance(_coconut_lambda_arg_0_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_7))  #664 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(generateFormGet_)  #657 (line in Coconut source)


_coconut_typevar_A_17 = _coconut.typing.TypeVar("_coconut_typevar_A_17", infer_variance=True)  #668 (line in Coconut source)

@_coconut_tco  #673 (line in Coconut source)
def generateFormGet(  #668 (line in Coconut source)
    form: _coconut.typing.Callable[[Html], MForm[T.Any, _coconut_typevar_A_17]]  #669 (line in Coconut source)
    ) -> HandlerFor[T.Any, (_coconut.typing.Tuple[_coconut_typevar_A_17, Enctype])]:  #670 (line in Coconut source)
    """
    generateFormGet :: MonadHandler m => (Html -> MForm m a) -> m (a, Enctype)
    """  #673 (line in Coconut source)
    return _coconut_tail_call_of(_get_form)(form, nothing)  #674 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(generateFormGet)  #668 (line in Coconut source)


_IDENTIFY_KEY = "_formid"  #677 (line in Coconut source)


_coconut_typevar_A_18 = _coconut.typing.TypeVar("_coconut_typevar_A_18", infer_variance=True)  #681 (line in Coconut source)

@do  #680 (line in Coconut source)
@_coconut_lazy_annotated  #681 (line in Coconut source)
async def identifyForm(  #681 (line in Coconut source)
    name: str,  #682 (line in Coconut source)
    form: _coconut.typing.Callable[[Html], MForm[T.Any, (_coconut.typing.Tuple[FormResult[_coconut_typevar_A_18], WidgetFor[T.Any, Unit]])]],  #683 (line in Coconut source)
    fragment: Html  #684 (line in Coconut source)
    ) -> RWST[FormEnv, Enctype, Ints, T.Any, (_coconut.typing.Tuple[FormResult[_coconut_typevar_A_18], WidgetFor[T.Any, Unit]])]:  #685 (line in Coconut source)
    """
    identifyForm ::
        Monad m
        => Text -> (Html -> MForm m (FormResult a, WidgetFor (HandlerSite m) ()))
        -> (Html -> MForm m (FormResult a, WidgetFor (HandlerSite m) ()))
    -- tells the forms of a page apart, by a name for each, which is sent along:
    --      runFormPost(identifyForm$("login", renderDivs$(loginForm)))
    --  The others' results are FormMissing.
    """  #694 (line in Coconut source)
    params = await askParams  #695 (line in Coconut source)
    is_missing = (  #696 (line in Coconut source)
        params.__fmap__(_coconut.operator.methodcaller("get", _IDENTIFY_KEY)) != Just(["identify-" + name,]))  #697 (line in Coconut source)
    inside = form(shamlet(  #699 (line in Coconut source)
        "<input type=hidden name=#{key} value=identify-#{name}>\n#{fragment}",  #700 (line in Coconut source)
        key=_IDENTIFY_KEY,  #701 (line in Coconut source)
        name=name,  #702 (line in Coconut source)
        fragment=fragment))  #703 (line in Coconut source)
    @_coconut_match_params('1 _coconut_match_arg_0')  #705 (line in Coconut source)
    def _coconut_lambda_8(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #705 (line in Coconut source)
        if TYPE_CHECKING:  #705 (line in Coconut source)
            _coconut_match_set_name_site = _coconut.unmatched  #705 (line in Coconut source)
            site = _coconut.unmatched  #706 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #706 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #705 (line in Coconut source)
        if not (_coconut_match_args_len == 1):  #705 (line in Coconut source)
            raise _coconut_FunctionMatchError('def ((_, *site))', _coconut_match_args, _coconut_match_kwargs)  #705 (line in Coconut source)
        if not ((not TYPE_CHECKING and _coconut_type(_coconut_match_args[0]) in _coconut_iterable_types or _coconut.isinstance(_coconut_match_args[0], _coconut.abc.Iterable) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_args[0], "ndim", 1) != 0))):  #705 (line in Coconut source)
            raise _coconut_FunctionMatchError('def ((_, *site))', _coconut_match_args, _coconut_match_kwargs)  #705 (line in Coconut source)
        _coconut_match_temp_56 = _coconut.list(_coconut_match_args[0]) if TYPE_CHECKING or _coconut_type(_coconut_match_args[0]) is not _coconut.list else _coconut_match_args[0]  #705 (line in Coconut source)
        if not (_coconut.len(_coconut_match_temp_56) >= 1):  #705 (line in Coconut source)
            raise _coconut_FunctionMatchError('def ((_, *site))', _coconut_match_args, _coconut_match_kwargs)  #705 (line in Coconut source)
        _coconut_match_temp_57 = _coconut_match_temp_56[1:]  #705 (line in Coconut source)
        _coconut_match_set_name_site = _coconut_match_temp_57  #705 (line in Coconut source)
        if _coconut_match_kwargs:  #705 (line in Coconut source)
            raise _coconut_FunctionMatchError('def ((_, *site))', _coconut_match_args, _coconut_match_kwargs)  #705 (line in Coconut source)
        site = _coconut_match_set_name_site  #705 (line in Coconut source)
        if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_args[0], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[0], _coconut.list)) and (not _coconut.isinstance(_coconut_match_args[0], _coconut.abc.Sequence) or _coconut.isinstance(_coconut_match_args[0], _coconut.str_like_types))):  #705 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((_, *site))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #705 (line in Coconut source)
        return (nothing, *site)  #706 (line in Coconut source)

    result, widget = await (  #705 (line in Coconut source)
        local((_coconut_lambda_8), inside) if is_missing else inside)  #706 (line in Coconut source)
    return RWST.__pure__((FormMissing() if is_missing else result, widget))  #708 (line in Coconut source)


# Showing forms:


#: type FormRender m a = AForm m a -> Html -> MForm m (FormResult a, WidgetFor (HandlerSite m) ())

_coconut_typevar_M_0 = _coconut.typing.TypeVar("_coconut_typevar_M_0", infer_variance=True)  #715 (line in Coconut source)
_coconut_typevar_A_19 = _coconut.typing.TypeVar("_coconut_typevar_A_19", infer_variance=True)  #715 (line in Coconut source)
if TYPE_CHECKING:  #715 (line in Coconut source)
    FormRender = _coconut.TypeAliasType("FormRender", '_coconut.typing.Callable[[AForm[_coconut_typevar_M_0, _coconut_typevar_A_19], Html], MForm[_coconut_typevar_M_0, (_coconut.typing.Tuple[FormResult[_coconut_typevar_A_19], WidgetFor[T.Any, Unit]])]]', type_params=(_coconut_typevar_M_0, _coconut_typevar_A_19,))  # type: _coconut.typing.TypeAlias  #715 (line in Coconut source)
else:  #715 (line in Coconut source)
    FormRender = _coconut_type_alias('FormRender', '_coconut.typing.Callable[[AForm[_coconut_typevar_M_0, _coconut_typevar_A_19], Html], MForm[_coconut_typevar_M_0, (_coconut.typing.Tuple[FormResult[_coconut_typevar_A_19], WidgetFor[T.Any, Unit]])]]', _coconut.globals(), None, None, (_coconut_typevar_M_0, _coconut_typevar_A_19,))  #715 (line in Coconut source)



_coconut_typevar_A_20 = _coconut.typing.TypeVar("_coconut_typevar_A_20", infer_variance=True)  #721 (line in Coconut source)

@do  #720 (line in Coconut source)
@_coconut_lazy_annotated  #721 (line in Coconut source)
async def renderWith(  #721 (line in Coconut source)
    template: str,  #722 (line in Coconut source)
    form: AForm[T.Any, _coconut_typevar_A_20],  #723 (line in Coconut source)
    fragment: Html,  #724 (line in Coconut source)
    names: T.Mapping[str, T.Any]=_coconut_frozendict()  #725 (line in Coconut source)
    ) -> RWST[FormEnv, Enctype, Ints, T.Any, (_coconut.typing.Tuple[FormResult[_coconut_typevar_A_20], WidgetFor[T.Any, Unit]])]:  #726 (line in Coconut source)
    """
    renderWith -- (not in Haskell: what the functions after this have in common)
    -- a form as a template shows it, in which views are its fields' FieldViews,
    --  and fragment has to be somewhere. It can have other names in it as well.
    """  #731 (line in Coconut source)
    result, views = await aFormToForm(form)  #732 (line in Coconut source)
    return RWST.__pure__((  #733 (line in Coconut source)
        result, whamlet(template, names, views=views, fragment=fragment)))  #734 (line in Coconut source)



_TABLE = r"""
$newline never
$if null views
    \#{fragment}
$forall (isFirst, view) <- addIsFirst views
    <tr :fvRequired view:.required :not $ fvRequired view:.optional>
        <td>
            $if isFirst
                \#{fragment}
            <label for=#{fvId view}>#{fvLabel view}
            $maybe tt <- fvTooltip view
                <div .tooltip>#{tt}
        <td>^{fvInput view}
        $maybe err <- fvErrors view
            <td .errors>#{err}
"""  #753 (line in Coconut source)

_DIVS = r"""
$newline never
\#{fragment}
$forall view <- views
    <div :fvRequired view:.required :not $ fvRequired view:.optional>
        $if withLabels
            <label for=#{fvId view}>#{fvLabel view}
        $maybe tt <- fvTooltip view
            <div .tooltip>#{tt}
        ^{fvInput view}
        $maybe err <- fvErrors view
            <div .errors>#{err}
"""  #767 (line in Coconut source)

_BOOTSTRAP_2 = r"""
$newline never
\#{fragment}
$forall view <- views
    <div .control-group .clearfix :fvRequired view:.required :not $ fvRequired view:.optional :isJust $ fvErrors view:.error>
        <label .control-label for=#{fvId view}>#{fvLabel view}
        <div .controls .input>
            ^{fvInput view}
            $maybe tt <- fvTooltip view
                <span .help-block>#{tt}
            $maybe err <- fvErrors view
                <span .help-block>#{err}
"""  #781 (line in Coconut source)


_coconut_typevar_A_21 = _coconut.typing.TypeVar("_coconut_typevar_A_21", infer_variance=True)  #784 (line in Coconut source)

@_coconut_tco  #791 (line in Coconut source)
def renderTable(  #784 (line in Coconut source)
    form: AForm[T.Any, _coconut_typevar_A_21],  #785 (line in Coconut source)
    fragment: Html  #786 (line in Coconut source)
    ) -> MForm[T.Any, (_coconut.typing.Tuple[FormResult[_coconut_typevar_A_21], WidgetFor[T.Any, Unit]])]:  #787 (line in Coconut source)
    """
    renderTable :: Monad m => FormRender m a
    -- as a table's rows, for a <table> to have around them
    """  #791 (line in Coconut source)
    return _coconut_tail_call_of(renderWith)(_TABLE, form, fragment,  #792 (line in Coconut source)
        _coconut_frozendict({"addIsFirst": lambda views: [(i == 0, view) for i, view in enumerate(views)]}))  #793 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(renderTable)  #784 (line in Coconut source)


_coconut_typevar_A_22 = _coconut.typing.TypeVar("_coconut_typevar_A_22", infer_variance=True)  #797 (line in Coconut source)

@_coconut_tco  #803 (line in Coconut source)
def renderDivs(  #797 (line in Coconut source)
    form: AForm[T.Any, _coconut_typevar_A_22],  #798 (line in Coconut source)
    fragment: Html  #799 (line in Coconut source)
    ) -> MForm[T.Any, (_coconut.typing.Tuple[FormResult[_coconut_typevar_A_22], WidgetFor[T.Any, Unit]])]:  #800 (line in Coconut source)
    """
    renderDivs :: Monad m => FormRender m a
    """  #803 (line in Coconut source)
    return _coconut_tail_call_of(renderWith)(_DIVS, form, fragment, _coconut_frozendict({"withLabels": True}))  #804 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(renderDivs)  #797 (line in Coconut source)


_coconut_typevar_A_23 = _coconut.typing.TypeVar("_coconut_typevar_A_23", infer_variance=True)  #807 (line in Coconut source)

@_coconut_tco  #813 (line in Coconut source)
def renderDivsNoLabels(  #807 (line in Coconut source)
    form: AForm[T.Any, _coconut_typevar_A_23],  #808 (line in Coconut source)
    fragment: Html  #809 (line in Coconut source)
    ) -> MForm[T.Any, (_coconut.typing.Tuple[FormResult[_coconut_typevar_A_23], WidgetFor[T.Any, Unit]])]:  #810 (line in Coconut source)
    """
    renderDivsNoLabels :: Monad m => FormRender m a
    """  #813 (line in Coconut source)
    return _coconut_tail_call_of(renderWith)(_DIVS, form, fragment, _coconut_frozendict({"withLabels": False}))  #814 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(renderDivsNoLabels)  #807 (line in Coconut source)


_coconut_typevar_A_24 = _coconut.typing.TypeVar("_coconut_typevar_A_24", infer_variance=True)  #817 (line in Coconut source)

@_coconut_tco  #824 (line in Coconut source)
def renderBootstrap2(  #817 (line in Coconut source)
    form: AForm[T.Any, _coconut_typevar_A_24],  #818 (line in Coconut source)
    fragment: Html  #819 (line in Coconut source)
    ) -> MForm[T.Any, (_coconut.typing.Tuple[FormResult[_coconut_typevar_A_24], WidgetFor[T.Any, Unit]])]:  #820 (line in Coconut source)
    """
    renderBootstrap2 :: Monad m => FormRender m a
    -- for version 2 of Bootstrap: Yesod.Form.Bootstrap3 is for the next one
    """  #824 (line in Coconut source)
    return _coconut_tail_call_of(renderWith)(_BOOTSTRAP_2, form, fragment, _coconut_frozendict({"isJust": isJust}))  #825 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(renderBootstrap2)  #817 (line in Coconut source)


renderBootstrap = renderBootstrap2  #828 (line in Coconut source)


# Other kinds of fields, from ones that there are:


_coconut_typevar_A_25 = _coconut.typing.TypeVar("_coconut_typevar_A_25", infer_variance=True)  #834 (line in Coconut source)

@_coconut_tco  #841 (line in Coconut source)
def check(  #834 (line in Coconut source)
    func: _coconut.typing.Callable[[_coconut_typevar_A_25], Either[T.Any, _coconut_typevar_A_25]],  #835 (line in Coconut source)
    field: Field[T.Any, _coconut_typevar_A_25]  #836 (line in Coconut source)
    ) -> Field[T.Any, _coconut_typevar_A_25]:  #837 (line in Coconut source)
    """
    check :: (Monad m, RenderMessage (HandlerSite m) msg) => (a -> Either msg a) -> Field m a -> Field m a
    -- a field whose values have to pass another test, whose Left is a message
    """  #841 (line in Coconut source)
    return _coconut_tail_call_of(checkM)(lambda x: pure(func(x)), field)  #842 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(check)  #834 (line in Coconut source)


_coconut_typevar_A_26 = _coconut.typing.TypeVar("_coconut_typevar_A_26", infer_variance=True)  #845 (line in Coconut source)

@_coconut_tco  #852 (line in Coconut source)
def checkBool(  #845 (line in Coconut source)
    pred: _coconut.typing.Callable[[_coconut_typevar_A_26], bool],  #846 (line in Coconut source)
    msg: T.Any,  #847 (line in Coconut source)
    field: Field[T.Any, _coconut_typevar_A_26]  #848 (line in Coconut source)
    ) -> Field[T.Any, _coconut_typevar_A_26]:  #849 (line in Coconut source)
    """
    checkBool :: (Monad m, RenderMessage (HandlerSite m) msg) => (a -> Bool) -> msg -> Field m a -> Field m a
    """  #852 (line in Coconut source)
    return _coconut_tail_call_of(check)(lambda x: Right(x) if pred(x) else Left(msg), field)  #853 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(checkBool)  #845 (line in Coconut source)


_coconut_typevar_A_27 = _coconut.typing.TypeVar("_coconut_typevar_A_27", infer_variance=True)  #856 (line in Coconut source)

@_coconut_tco  #860 (line in Coconut source)
def checkM(func: _coconut.typing.Callable[[_coconut_typevar_A_27], T.Any], field: Field[T.Any, _coconut_typevar_A_27]) -> Field[T.Any, _coconut_typevar_A_27]:  #856 (line in Coconut source)
    """
    checkM :: (Monad m, RenderMessage (HandlerSite m) msg) => (a -> m (Either msg a)) -> Field m a -> Field m a
    -- check, with a handler, such as one that looks something up
    """  #860 (line in Coconut source)
    return _coconut_tail_call_of(checkMMap)(func, ident, field)  #861 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(checkM)  #856 (line in Coconut source)


_coconut_typevar_A_28 = _coconut.typing.TypeVar("_coconut_typevar_A_28", infer_variance=True)  #864 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #864 (line in Coconut source)

@_coconut_tco  #873 (line in Coconut source)
def checkMMap(  #864 (line in Coconut source)
    func: _coconut.typing.Callable[[_coconut_typevar_A_28], T.Any],  #865 (line in Coconut source)
    inverse: _coconut.typing.Callable[[_coconut_typevar_B_0], _coconut_typevar_A_28],  #866 (line in Coconut source)
    field: Field[T.Any, _coconut_typevar_A_28]  #867 (line in Coconut source)
    ) -> Field[T.Any, _coconut_typevar_B_0]:  #868 (line in Coconut source)
    """
    checkMMap ::
        (Monad m, RenderMessage (HandlerSite m) msg)
        => (a -> m (Either msg b)) -> (b -> a) -> Field m a -> Field m b
    """  #873 (line in Coconut source)
    return _coconut_tail_call_of(Field)(  #874 (line in Coconut source)
        lambda values, files: (bind)(field.fieldParse(values, files),  #875 (line in Coconut source)
            (lambda found: pure(found) if not _has_value(found) else fmap(  #876 (line in Coconut source)
                ((lambda _coconut_obj: _coconut_obj.__fmap__(Just)) if TYPE_CHECKING else _coconut.operator.methodcaller("__fmap__", Just)), func(found.x.x)))),  #877 (line in Coconut source)
        _viewed_as(inverse, field),  #880 (line in Coconut source)
        field.fieldEnctype)  #881 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(checkMMap)  #864 (line in Coconut source)


def _has_value(found: Either[T.Any, Maybe[T.Any]]) -> bool:  #885 (line in Coconut source)
    return (isinstance)(found, Right) and (isinstance)(found.x, Just)  #886 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_has_value)  #885 (line in Coconut source)


def _viewed_as(  #889 (line in Coconut source)
    inverse: _coconut.typing.Callable[[T.Any], T.Any],  #890 (line in Coconut source)
    field: Field[T.Any, T.Any]  #891 (line in Coconut source)
    ) -> T.Any:  #892 (line in Coconut source)
    return lambda theId, name, attrs, value, isReq: field.fieldView(  #893 (line in Coconut source)
        theId, name, attrs, value.__fmap__(inverse), isReq)  #894 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_viewed_as)  #889 (line in Coconut source)


_coconut_typevar_A_29 = _coconut.typing.TypeVar("_coconut_typevar_A_29", infer_variance=True)  #898 (line in Coconut source)

@_coconut_tco  #902 (line in Coconut source)
def customErrorMessage(msg: T.Any, field: Field[T.Any, _coconut_typevar_A_29]) -> Field[T.Any, _coconut_typevar_A_29]:  #898 (line in Coconut source)
    """
    customErrorMessage :: Monad m => SomeMessage (HandlerSite m) -> Field m a -> Field m a
    -- says something else about what's wrong
    """  #902 (line in Coconut source)
    return _coconut_tail_call_of(field._replace)(  #903 (line in Coconut source)
        fieldParse=lambda values, files: fmap(  #904 (line in Coconut source)
            _coconut_partial(either, const(Left(msg)), Right), field.fieldParse(values, files)))  #905 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(customErrorMessage)  #898 (line in Coconut source)


@_coconut_tco  #910 (line in Coconut source)
def fieldSettingsLabel(msg: T.Any) -> FieldSettings:  #910 (line in Coconut source)
    """
    fieldSettingsLabel :: RenderMessage site msg => msg -> FieldSettings site
    """  #913 (line in Coconut source)
    return _coconut_tail_call_of(FieldSettings)(msg)  #914 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fieldSettingsLabel)  #910 (line in Coconut source)


if TYPE_CHECKING:  #917 (line in Coconut source)
    @_coconut_tco  #917 (line in Coconut source)
    def parseHelper(func: _coconut.typing.Callable[[str], Either[T.Any, T.Any]], values: _coconut.typing.Sequence[str], files: _coconut.typing.Sequence[FileInfo]) -> T.Any:  #917 (line in Coconut source)
        """
    parseHelper ::
        (Monad m, RenderMessage site FormMessage)
        => (Text -> Either FormMessage a) -> [Text] -> [FileInfo] -> m (Either (SomeMessage site) (Maybe a))
    -- a fieldParse from a function of the first value, if it isn't empty:
    --  Field(parseHelper$(func), view)
    """  #917 (line in Coconut source)

        _coconut.must_not_be_text(_coconut.matched_text((values,)))  #926 (line in Coconut source)
        _coconut_case_item_11 = values  #926 (line in Coconut source)
        if _coconut.bool():  #926 (line in Coconut source)
            assert (_coconut.isinstance(_coconut_case_item_11, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_11, (_coconut.str, _coconut.bytes)) and _coconut.len(_coconut_case_item_11) == 0 or _coconut.isinstance(_coconut_case_item_11, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_11, (_coconut.str, _coconut.bytes)) and _coconut.len(_coconut_case_item_11) >= 1)  #926 (line in Coconut source)
            return pure(Right(nothing))  #926 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((values,)))  #927 (line in Coconut source)
        _coconut_case_item_12 = values  #927 (line in Coconut source)
        if _coconut.bool():  #927 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_12, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_12, (_coconut.str, _coconut.bytes))  #927 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_12) >= 1  #927 (line in Coconut source)
            x = _coconut_case_item_12[0]  # pyright: ignore[reportGeneralTypeIssues]  #927 (line in Coconut source)
            return pure(func(x).__fmap__(Just))  #927 (line in Coconut source)


        #: parseHelperGen ::
        #:     (Monad m, RenderMessage site msg)
        #:     => (Text -> Either msg a) -> [Text] -> [FileInfo] -> m (Either (SomeMessage site) (Maybe a))
        raise _coconut.NotImplementedError  #917 (line in Coconut source)
else:  #917 (line in Coconut source)
    @_coconut_tco  #917 (line in Coconut source)
    @_coconut_match_params('3 func, values, files', {"func": '_coconut.typing.Callable[[str], Either[T.Any, T.Any]]', "values": '_coconut.typing.Sequence[str]', "files": '_coconut.typing.Sequence[FileInfo]', "return": 'T.Any'})  #917 (line in Coconut source)
    def parseHelper(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #917 (line in Coconut source)
        """
    parseHelper ::
        (Monad m, RenderMessage site FormMessage)
        => (Text -> Either FormMessage a) -> [Text] -> [FileInfo] -> m (Either (SomeMessage site) (Maybe a))
    -- a fieldParse from a function of the first value, if it isn't empty:
    --  Field(parseHelper$(func), view)
    """  #917 (line in Coconut source)

        _coconut_match_check_7 = False  # type: _coconut.bool  #917 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #917 (line in Coconut source)

        _coconut_match_iterators_0 = _coconut_match_iterators()  #917 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #917 (line in Coconut source)
        if not _coconut_match_check_7:  #926 (line in Coconut source)
            if _coconut_match_args_len == 3:  #926 (line in Coconut source)
                _coconut_match_temp_58 = _coconut_match_args[1]  #926 (line in Coconut source)
                if not _coconut_match_kwargs:  #926 (line in Coconut source)
                    _coconut_match_check_7 = True  #926 (line in Coconut source)
            _coconut_match_temp_59 = False  #926 (line in Coconut source)
            _coconut_match_temp_60 = False  #926 (line in Coconut source)
            if _coconut_match_check_7:  #926 (line in Coconut source)
                _coconut_match_check_7 = False  #926 (line in Coconut source)
                if not _coconut_match_check_7:  #926 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_58, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_58, _coconut.list) or _coconut.isinstance(_coconut_match_temp_58, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_58, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_58) == 0):  #926 (line in Coconut source)
                        _coconut_match_check_7 = True  #926 (line in Coconut source)
                    if _coconut_match_check_7 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_58, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_58, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_58, _coconut.str_like_types)):  #926 (line in Coconut source)
                        _coconut_match_temp_59 = True  #926 (line in Coconut source)

                if not _coconut_match_check_7:  #926 (line in Coconut source)
                    if (not TYPE_CHECKING and _coconut_type(_coconut_match_temp_58) in _coconut_iterable_types or _coconut.isinstance(_coconut_match_temp_58, _coconut.abc.Iterable) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_58, "ndim", 1) != 0)):  #926 (line in Coconut source)
                        _coconut_match_temp_61 = _coconut.list(_coconut_match_iterators_0.take(_coconut.iter(_coconut_match_temp_58), _coconut_match_temp_58)) if TYPE_CHECKING or _coconut_type(_coconut_match_temp_58) is not _coconut.list else _coconut_match_temp_58  #926 (line in Coconut source)
                        if (_coconut.len(_coconut_match_temp_61) >= 1) and (_coconut_match_temp_61[0] == ""):  #926 (line in Coconut source)
                            _coconut_match_check_7 = True  #926 (line in Coconut source)
                    if _coconut_match_check_7 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_58, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_58, _coconut.list)) and (not _coconut.isinstance(_coconut_match_temp_58, _coconut.abc.Sequence) or _coconut.isinstance(_coconut_match_temp_58, _coconut.str_like_types))):  #926 (line in Coconut source)
                        _coconut_match_temp_60 = True  #926 (line in Coconut source)

            if _coconut_match_check_7:  #926 (line in Coconut source)
                if _coconut_match_iterators_0 and not TYPE_CHECKING:  #926 (line in Coconut source)
                    _coconut_match_iterators_0.clear()  #926 (line in Coconut source)
                if _coconut_match_check_7 and not TYPE_CHECKING and (_coconut_match_temp_59 or _coconut_match_temp_60):  #926 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(_, [] | ["", *_], _)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #926 (line in Coconut source)

                return _coconut_tail_call_of(pure)(Right(nothing))  #926 (line in Coconut source)

        if not _coconut_match_check_7:  #927 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("func" not in _coconut_match_kwargs):  #927 (line in Coconut source)
                if (not TYPE_CHECKING and _coconut_type(_coconut_match_args[1]) in _coconut_iterable_types or _coconut.isinstance(_coconut_match_args[1], _coconut.abc.Iterable) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_args[1], "ndim", 1) != 0)):  #927 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_match_args[0]  #927 (line in Coconut source)
                    _coconut_match_temp_62 = _coconut.list(_coconut_match_iterators_0.take(_coconut.iter(_coconut_match_args[1]), _coconut_match_args[1])) if TYPE_CHECKING or _coconut_type(_coconut_match_args[1]) is not _coconut.list else _coconut_match_args[1]  #927 (line in Coconut source)
                    if _coconut.len(_coconut_match_temp_62) >= 1:  #927 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_62[0]  #927 (line in Coconut source)
                        if not _coconut_match_kwargs:  #927 (line in Coconut source)
                            _coconut_match_check_7 = True  #927 (line in Coconut source)
            if _coconut_match_check_7:  #927 (line in Coconut source)
                func = _coconut_match_set_name_func  #927 (line in Coconut source)
                x = _coconut_match_set_name_x  #927 (line in Coconut source)
                if _coconut_match_iterators_0 and not TYPE_CHECKING:  #927 (line in Coconut source)
                    _coconut_match_iterators_0.clear()  #927 (line in Coconut source)
                if _coconut_match_check_7 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_args[1], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[1], _coconut.list)) and (not _coconut.isinstance(_coconut_match_args[1], _coconut.abc.Sequence) or _coconut.isinstance(_coconut_match_args[1], _coconut.str_like_types))):  #927 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(func, [x, *_], _)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #927 (line in Coconut source)

                return _coconut_tail_call_of(pure)(func(x).__fmap__(Just))  #927 (line in Coconut source)






        if _coconut_match_check_7 is False:  #917 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def parseHelper', _coconut_match_args, _coconut_match_kwargs)  #917 (line in Coconut source)




parseHelperGen = parseHelper  #933 (line in Coconut source)


_coconut_typevar_A_30 = _coconut.typing.TypeVar("_coconut_typevar_A_30", infer_variance=True)  #936 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #936 (line in Coconut source)

@_coconut_tco  #944 (line in Coconut source)
def convertField(  #936 (line in Coconut source)
    to: _coconut.typing.Callable[[_coconut_typevar_A_30], _coconut_typevar_B_1],  #937 (line in Coconut source)
    from_: _coconut.typing.Callable[[_coconut_typevar_B_1], _coconut_typevar_A_30],  #938 (line in Coconut source)
    field: Field[T.Any, _coconut_typevar_A_30]  #939 (line in Coconut source)
    ) -> Field[T.Any, _coconut_typevar_B_1]:  #940 (line in Coconut source)
    """
    convertField :: Functor m => (a -> b) -> (b -> a) -> Field m a -> Field m b
    -- a field for a type that's like another one, such as a newtype
    """  #944 (line in Coconut source)
    return _coconut_tail_call_of(Field)(  #945 (line in Coconut source)
        lambda values, files: fmap(  #946 (line in Coconut source)
            _coconut.operator.methodcaller("__fmap__", _coconut.operator.methodcaller("__fmap__", to)), field.fieldParse(values, files)),  #947 (line in Coconut source)
        _viewed_as(from_, field),  #949 (line in Coconut source)
        field.fieldEnctype)  #950 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(convertField)  #936 (line in Coconut source)


@_coconut_tco  #954 (line in Coconut source)
def removeClass(klass: str, attrs: _coconut.typing.Sequence[(_coconut.typing.Tuple[str, str])]) -> _coconut.typing.Sequence[(_coconut.typing.Tuple[str, str])]:  #954 (line in Coconut source)
    """
    removeClass :: Text -> [(Text, Text)] -> [(Text, Text)]
    -- fsAttrs without a class
    """  #958 (line in Coconut source)
    return _coconut_tail_call_of(_with_class)(_coconut.operator.methodcaller("replace", klass, " "), attrs)  #959 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(removeClass)  #954 (line in Coconut source)


@_coconut_tco  #962 (line in Coconut source)
def addClass(klass: str, attrs: _coconut.typing.Sequence[(_coconut.typing.Tuple[str, str])]) -> _coconut.typing.Sequence[(_coconut.typing.Tuple[str, str])]:  #962 (line in Coconut source)
    """
    addClass :: Text -> [(Text, Text)] -> [(Text, Text)]
    -- fsAttrs with another class
    """  #966 (line in Coconut source)
    if any((name == "class" for name, _ in attrs)):  #969 (line in Coconut source)
        return _coconut_tail_call_of(_with_class)((_coconut_complex_partial(_coconut.operator.add, {1: (" " + klass)}, 2, ())), attrs)  #968 (line in Coconut source)
    return [*attrs, ("class", klass)]  #970 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(addClass)  #962 (line in Coconut source)


if TYPE_CHECKING:  #974 (line in Coconut source)
    def _with_class(func: _coconut.typing.Callable[[str], str], attrs: _coconut.typing.Sequence[(_coconut.typing.Tuple[str, str])]) -> _coconut.typing.Sequence[(_coconut.typing.Tuple[str, str])]:  #974 (line in Coconut source)
        """Changes the first class attribute."""  #974 (line in Coconut source)

        _coconut.must_not_be_text(_coconut.matched_text((attrs,)))  #977 (line in Coconut source)
        _coconut_case_item_13 = attrs  #977 (line in Coconut source)
        if _coconut.bool():  #977 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_13, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_13, (_coconut.str, _coconut.bytes))  #977 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_13) >= 1  #977 (line in Coconut source)
            _coconut_case_item_14 = _coconut_case_item_13[0]  # pyright: ignore[reportGeneralTypeIssues]  #977 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_14, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_14, (_coconut.str, _coconut.bytes))  #977 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_14) == 2  #977 (line in Coconut source)
            _coconut_case_item_15 = _coconut_case_item_14[0]  # pyright: ignore[reportGeneralTypeIssues]  #977 (line in Coconut source)
            assert _coconut_case_item_15 == "class"  #977 (line in Coconut source)
            old = _coconut_case_item_14[1]  # pyright: ignore[reportGeneralTypeIssues]  #977 (line in Coconut source)
            _coconut_case_rest_0 = _coconut.list(_coconut_case_item_13)[1:]  #977 (line in Coconut source)
            return [("class", func(old)), *_coconut_case_rest_0]  #977 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((attrs,)))  #978 (line in Coconut source)
        _coconut_case_item_16 = attrs  #978 (line in Coconut source)
        if _coconut.bool():  #978 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_16, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_16, (_coconut.str, _coconut.bytes))  #978 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_16) >= 1  #978 (line in Coconut source)
            other = _coconut_case_item_16[0]  # pyright: ignore[reportGeneralTypeIssues]  #978 (line in Coconut source)
            _coconut_case_rest_1 = _coconut.list(_coconut_case_item_16)[1:]  #978 (line in Coconut source)
            return [other, *_with_class(func, _coconut_case_rest_1)]  #978 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((attrs,)))  #979 (line in Coconut source)
        if _coconut.isinstance(attrs, _coconut.abc.Sequence) and not _coconut.isinstance(attrs, (_coconut.str, _coconut.bytes)) and _coconut.len(attrs) == 0:  #979 (line in Coconut source)
            return []  #979 (line in Coconut source)


        raise _coconut.NotImplementedError  #974 (line in Coconut source)
else:  #974 (line in Coconut source)
    @_coconut_match_params('2 func, attrs', {"func": '_coconut.typing.Callable[[str], str]', "attrs": '_coconut.typing.Sequence[(_coconut.typing.Tuple[str, str])]', "return": '_coconut.typing.Sequence[(_coconut.typing.Tuple[str, str])]'})  #974 (line in Coconut source)
    def _with_class(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #974 (line in Coconut source)
        """Changes the first class attribute."""  #974 (line in Coconut source)

        _coconut_match_check_8 = False  # type: _coconut.bool  #974 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #974 (line in Coconut source)

        _coconut_match_iterators_1 = _coconut_match_iterators()  #974 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #974 (line in Coconut source)
        if not _coconut_match_check_8:  #977 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("func" not in _coconut_match_kwargs):  #977 (line in Coconut source)
                if (not TYPE_CHECKING and _coconut_type(_coconut_match_args[1]) in _coconut_iterable_types or _coconut.isinstance(_coconut_match_args[1], _coconut.abc.Iterable) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_args[1], "ndim", 1) != 0)):  #977 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_match_args[0]  #977 (line in Coconut source)
                    _coconut_match_temp_63 = _coconut.list(_coconut_match_iterators_1.take(_coconut.iter(_coconut_match_args[1]), _coconut_match_args[1])) if TYPE_CHECKING or _coconut_type(_coconut_match_args[1]) is not _coconut.list else _coconut_match_args[1]  #977 (line in Coconut source)
                    if _coconut.len(_coconut_match_temp_63) >= 1:  #977 (line in Coconut source)
                        _coconut_match_temp_64 = _coconut_match_temp_63[0]  #977 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_64, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_64, _coconut.list) or _coconut.isinstance(_coconut_match_temp_64, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_64, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_64) == 2) and (_coconut_match_temp_64[0] == "class"):  #977 (line in Coconut source)
                            _coconut_match_set_name_old = _coconut_match_temp_64[1]  #977 (line in Coconut source)
                            _coconut_match_temp_65 = _coconut_match_temp_63[1:]  #977 (line in Coconut source)
                            _coconut_match_set_name_rest = _coconut_match_temp_65  #977 (line in Coconut source)
                            if not _coconut_match_kwargs:  #977 (line in Coconut source)
                                _coconut_match_check_8 = True  #977 (line in Coconut source)
            if _coconut_match_check_8:  #977 (line in Coconut source)
                func = _coconut_match_set_name_func  #977 (line in Coconut source)
                old = _coconut_match_set_name_old  #977 (line in Coconut source)
                rest = _coconut_match_set_name_rest  #977 (line in Coconut source)
                if _coconut_match_iterators_1 and not TYPE_CHECKING:  #977 (line in Coconut source)
                    _coconut_match_iterators_1.clear()  #977 (line in Coconut source)
                if _coconut_match_check_8 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_args[1], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[1], _coconut.list)) and (not _coconut.isinstance(_coconut_match_args[1], _coconut.abc.Sequence) or _coconut.isinstance(_coconut_match_args[1], _coconut.str_like_types)) or not (_coconut.isinstance(_coconut_match_temp_64, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_64, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_64, _coconut.str_like_types)):  #977 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(func, [("class", old), *rest])\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #977 (line in Coconut source)

                return [("class", func(old)), *rest]  #977 (line in Coconut source)

        if not _coconut_match_check_8:  #978 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("func" not in _coconut_match_kwargs):  #978 (line in Coconut source)
                if (not TYPE_CHECKING and _coconut_type(_coconut_match_args[1]) in _coconut_iterable_types or _coconut.isinstance(_coconut_match_args[1], _coconut.abc.Iterable) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_args[1], "ndim", 1) != 0)):  #978 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_match_args[0]  #978 (line in Coconut source)
                    _coconut_match_temp_66 = _coconut.list(_coconut_match_iterators_1.take(_coconut.iter(_coconut_match_args[1]), _coconut_match_args[1])) if TYPE_CHECKING or _coconut_type(_coconut_match_args[1]) is not _coconut.list else _coconut_match_args[1]  #978 (line in Coconut source)
                    if _coconut.len(_coconut_match_temp_66) >= 1:  #978 (line in Coconut source)
                        _coconut_match_set_name_other = _coconut_match_temp_66[0]  #978 (line in Coconut source)
                        _coconut_match_temp_67 = _coconut_match_temp_66[1:]  #978 (line in Coconut source)
                        _coconut_match_set_name_rest = _coconut_match_temp_67  #978 (line in Coconut source)
                        if not _coconut_match_kwargs:  #978 (line in Coconut source)
                            _coconut_match_check_8 = True  #978 (line in Coconut source)
            if _coconut_match_check_8:  #978 (line in Coconut source)
                func = _coconut_match_set_name_func  #978 (line in Coconut source)
                other = _coconut_match_set_name_other  #978 (line in Coconut source)
                rest = _coconut_match_set_name_rest  #978 (line in Coconut source)
                if _coconut_match_iterators_1 and not TYPE_CHECKING:  #978 (line in Coconut source)
                    _coconut_match_iterators_1.clear()  #978 (line in Coconut source)
                if _coconut_match_check_8 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_args[1], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[1], _coconut.list)) and (not _coconut.isinstance(_coconut_match_args[1], _coconut.abc.Sequence) or _coconut.isinstance(_coconut_match_args[1], _coconut.str_like_types))):  #978 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(func, [other, *rest])\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #978 (line in Coconut source)

                return [other, *_with_class(func, rest)]  #978 (line in Coconut source)

        if not _coconut_match_check_8:  #979 (line in Coconut source)
            if _coconut_match_args_len == 2:  #979 (line in Coconut source)
                _coconut_match_temp_68 = _coconut_match_args[1]  #979 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_68, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_68, _coconut.list) or _coconut.isinstance(_coconut_match_temp_68, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_68, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_68) == 0):  #979 (line in Coconut source)
                    if not _coconut_match_kwargs:  #979 (line in Coconut source)
                        _coconut_match_check_8 = True  #979 (line in Coconut source)
            if _coconut_match_check_8:  #979 (line in Coconut source)
                if _coconut_match_iterators_1 and not TYPE_CHECKING:  #979 (line in Coconut source)
                    _coconut_match_iterators_1.clear()  #979 (line in Coconut source)
                if _coconut_match_check_8 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_68, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_68, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_68, _coconut.str_like_types)):  #979 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(_, [])\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #979 (line in Coconut source)

                return []  #979 (line in Coconut source)



        if _coconut_match_check_8 is False:  #974 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _with_class', _coconut_match_args, _coconut_match_kwargs)  #974 (line in Coconut source)




__all__ = [  #982 (line in Coconut source)
    "newFormIdent",  #983 (line in Coconut source)
    "askParams",  #984 (line in Coconut source)
    "askFiles",  #985 (line in Coconut source)
    "formToAForm",  #986 (line in Coconut source)
    "aFormToForm",  #987 (line in Coconut source)
    "mFormToWForm",  #988 (line in Coconut source)
    "wFormToAForm",  #989 (line in Coconut source)
    "wFormToMForm",  #990 (line in Coconut source)
    "wreq",  #991 (line in Coconut source)
    "wreqMsg",  #992 (line in Coconut source)
    "wopt",  #993 (line in Coconut source)
    "mreq",  #994 (line in Coconut source)
    "mreqMsg",  #995 (line in Coconut source)
    "mopt",  #996 (line in Coconut source)
    "areq",  #997 (line in Coconut source)
    "areqMsg",  #998 (line in Coconut source)
    "aopt",  #999 (line in Coconut source)
    "runFormPost",  #1000 (line in Coconut source)
    "runFormPostNoToken",  #1001 (line in Coconut source)
    "runFormGet",  #1002 (line in Coconut source)
    "runFormPRG",  #1003 (line in Coconut source)
    "generateFormPost",  #1004 (line in Coconut source)
    "generateFormGet_",  #1005 (line in Coconut source)
    "generateFormGet",  #1006 (line in Coconut source)
    "identifyForm",  #1007 (line in Coconut source)
    "FormRender",  #1008 (line in Coconut source)
    "renderWith",  #1009 (line in Coconut source)
    "renderTable",  #1010 (line in Coconut source)
    "renderDivs",  #1011 (line in Coconut source)
    "renderDivsNoLabels",  #1012 (line in Coconut source)
    "renderBootstrap",  #1013 (line in Coconut source)
    "renderBootstrap2",  #1014 (line in Coconut source)
    "check",  #1015 (line in Coconut source)
    "checkBool",  #1016 (line in Coconut source)
    "checkM",  #1017 (line in Coconut source)
    "checkMMap",  #1018 (line in Coconut source)
    "customErrorMessage",  #1019 (line in Coconut source)
    "fieldSettingsLabel",  #1020 (line in Coconut source)
    "parseHelper",  #1021 (line in Coconut source)
    "parseHelperGen",  #1022 (line in Coconut source)
    "convertField",  #1023 (line in Coconut source)
    "addClass",  #1024 (line in Coconut source)
    "removeClass",  #1025 (line in Coconut source)
    "lookupRawFieldInput"]  #1026 (line in Coconut source)
