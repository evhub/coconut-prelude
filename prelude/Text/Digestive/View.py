#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x4354c321

# Compiled with Coconut version 3.4.0-post_dev141
# This file was compiled from ../../../prelude-source/Text/Digestive/View.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Text.Digestive.View (the digestive-functors package): a form as it's shown,
with its defaults or what was sent for it, and what's wrong with that.

    view = await getForm("user", userForm)                 # to show it
    view, user = await postForm("user", userForm, getEnv)  # when it's sent

user is nothing if there are errors, which the view has then, so that the
same page can show it again. Text.Digestive.Lucid.Html5 has the elements of
such a page, and Text.Digestive.Scotty does all of this in a web application.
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
if TYPE_CHECKING:
    from __coconut__ import TYPE_CHECKING, Expected, reduce, takewhile, dropwhile, tee, count, makedata, derive_data_methods, consume, process_map, thread_map, addpattern, recursive_generator, starmap, reiterable, scan, groupsof, memoize, zip_longest, override, flatten, ident, call, safe_call, flip, const, lift, lift_apart, all_equal, collectby, mapreduce, multi_enumerate, cartesian_product, multiset, frozendict, sentinel, cycle, iterate, unfold, windowsof, and_then, and_then_await, async_map, py_bytes, py_chr, py_dict, py_hex, py_input, py_int, py_map, py_object, py_oct, py_open, py_print, py_range, py_str, py_super, py_zip, py_filter, py_reversed, py_enumerate, py_repr, py_breakpoint, py_min, py_max, py_sum, py_pow, py_round, py_isinstance, py_issubclass, MatchError, CoconutWarning, MYPY, enumerate, filter, isinstance, issubclass, map, max, min, reversed, zip, concurrent_map, datamaker, of, parallel_map, prepattern, recursive_iterator  # pyright: ignore[reportAssignmentType, reportWildcardImportFromLibrary]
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



if TYPE_CHECKING:  #13 (line in Coconut source)
    import typing as T  #13 (line in Coconut source)
else:  #13 (line in Coconut source)
    try:  #13 (line in Coconut source)
        T = _coconut.typing  #13 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #13 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #13 (line in Coconut source)

from prelude.base.classes import bind  #15 (line in Coconut source)
from prelude.base.classes import fmap  #15 (line in Coconut source)
from prelude.base.show import show  #16 (line in Coconut source)
from prelude.base.types import Just  #17 (line in Coconut source)
from prelude.base.types import Maybe  #17 (line in Coconut source)
from prelude.base.types import error  #17 (line in Coconut source)
from prelude.base.types import nothing  #17 (line in Coconut source)
from prelude.Text.Digestive.Form.Encoding import FormEncType  #18 (line in Coconut source)
from prelude.Text.Digestive.Form.Encoding import formTreeEncType  #18 (line in Coconut source)
from prelude.Text.Digestive.Form.Field import Bool  #19 (line in Coconut source)
from prelude.Text.Digestive.Form.Field import Choice  #19 (line in Coconut source)
from prelude.Text.Digestive.Form.Field import Field  #19 (line in Coconut source)
from prelude.Text.Digestive.Form.Field import File  #19 (line in Coconut source)
from prelude.Text.Digestive.Form.Field import Groups  #19 (line in Coconut source)
from prelude.Text.Digestive.Form.Field import Text  #19 (line in Coconut source)
from prelude.Text.Digestive.Form.Field import evalField  #19 (line in Coconut source)
from prelude.Text.Digestive.Form.Internal import Disabled  #22 (line in Coconut source)
from prelude.Text.Digestive.Form.Internal import Form  #22 (line in Coconut source)
from prelude.Text.Digestive.Form.Internal import Inputs  #22 (line in Coconut source)
from prelude.Text.Digestive.Form.Internal import _Missing  #22 (line in Coconut source)
from prelude.Text.Digestive.Form.Internal import children  #22 (line in Coconut source)
from prelude.Text.Digestive.Form.Internal import debugFormPaths  #22 (line in Coconut source)
from prelude.Text.Digestive.Form.Internal import eval_  #22 (line in Coconut source)
from prelude.Text.Digestive.Form.Internal import formMapView  #22 (line in Coconut source)
from prelude.Text.Digestive.Form.Internal import getRef  #22 (line in Coconut source)
from prelude.Text.Digestive.Form.Internal import itemOf  #22 (line in Coconut source)
from prelude.Text.Digestive.Form.Internal import lookupForm  #22 (line in Coconut source)
from prelude.Text.Digestive.Form.Internal import lookupFormMetadata  #22 (line in Coconut source)
from prelude.Text.Digestive.Form.Internal import lookupList  #22 (line in Coconut source)
from prelude.Text.Digestive.Form.Internal import queryField  #22 (line in Coconut source)
from prelude.Text.Digestive.Form.Internal import toFormTree  #22 (line in Coconut source)
from prelude.Text.Digestive.Form.List import indicesRef  #39 (line in Coconut source)
from prelude.Text.Digestive.Form.List import parseIndices  #39 (line in Coconut source)
from prelude.Text.Digestive.Types import Error  #40 (line in Coconut source)
from prelude.Text.Digestive.Types import Get  #40 (line in Coconut source)
from prelude.Text.Digestive.Types import Method  #40 (line in Coconut source)
from prelude.Text.Digestive.Types import Path  #40 (line in Coconut source)
from prelude.Text.Digestive.Types import Post  #40 (line in Coconut source)
from prelude.Text.Digestive.Types import Result  #40 (line in Coconut source)
from prelude.Text.Digestive.Types import fromPath  #40 (line in Coconut source)
from prelude.Text.Digestive.Types import toPath  #40 (line in Coconut source)


_coconut_typevar_V_0 = _coconut.typing.TypeVar("_coconut_typevar_V_0", infer_variance=True)  #45 (line in Coconut source)
_coconut_typevar_W_0 = _coconut.typing.TypeVar("_coconut_typevar_W_0", infer_variance=True)  #65 (line in Coconut source)
if TYPE_CHECKING:  #45 (line in Coconut source)
    class _coconut_data_fields_View(_coconut.typing.Tuple['str', 'Path', 'Form', 'Inputs', 'T.List[(_coconut.typing.Tuple[Path, _coconut_typevar_V_0])]', 'Method'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_V_0]):  #45 (line in Coconut source)
        __match_args__ = ('viewName', 'viewContext', 'viewForm', 'viewInput', 'viewErrors', 'viewMethod')  #45 (line in Coconut source)
        def __new__(cls,  #45 (line in Coconut source)
            viewName: 'str',  #46 (line in Coconut source)
            viewContext: 'Path',  #47 (line in Coconut source)
            viewForm: 'Form',  #48 (line in Coconut source)
            viewInput: 'Inputs',  #49 (line in Coconut source)
            viewErrors: 'T.List[(_coconut.typing.Tuple[Path, _coconut_typevar_V_0])]',  #50 (line in Coconut source)
            viewMethod: 'Method'):  #51 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #45 (line in Coconut source)
        @_coconut.property  #45 (line in Coconut source)
        def viewName(self) -> 'str':  #45 (line in Coconut source)
            raise _coconut.NotImplementedError()  #45 (line in Coconut source)
        @_coconut.property  #45 (line in Coconut source)
        def viewContext(self) -> 'Path':  #45 (line in Coconut source)
            raise _coconut.NotImplementedError()  #45 (line in Coconut source)
        @_coconut.property  #45 (line in Coconut source)
        def viewForm(self) -> 'Form':  #45 (line in Coconut source)
            raise _coconut.NotImplementedError()  #45 (line in Coconut source)
        @_coconut.property  #45 (line in Coconut source)
        def viewInput(self) -> 'Inputs':  #45 (line in Coconut source)
            raise _coconut.NotImplementedError()  #45 (line in Coconut source)
        @_coconut.property  #45 (line in Coconut source)
        def viewErrors(self) -> 'T.List[(_coconut.typing.Tuple[Path, _coconut_typevar_V_0])]':  #45 (line in Coconut source)
            raise _coconut.NotImplementedError()  #45 (line in Coconut source)
        @_coconut.property  #45 (line in Coconut source)
        def viewMethod(self) -> 'Method':  #45 (line in Coconut source)
            raise _coconut.NotImplementedError()  #45 (line in Coconut source)
else:  #45 (line in Coconut source)
    class _coconut_data_fields_View(_coconut.NamedTuple("View", [("viewName", 'str'), ("viewContext", 'Path'), ("viewForm", 'Form'), ("viewInput", 'Inputs'), ("viewErrors", 'T.List[(_coconut.typing.Tuple[Path, _coconut_typevar_V_0])]'), ("viewMethod", 'Method')]), _coconut.typing.Generic[_coconut_typevar_V_0]):  #45 (line in Coconut source)
        __slots__ = ()  #45 (line in Coconut source)
class View(_coconut_data_fields_View[_coconut_typevar_V_0], _coconut.typing.Generic[_coconut_typevar_V_0]):  #45 (line in Coconut source)
    """
    data View v = forall a m. Monad m => View
        { viewName :: Text
        , viewContext :: Path
        , viewForm :: FormTree Identity v m a
        , viewInput :: [(Path, FormInput)]
        , viewErrors :: [(Path, v)]
        , viewMethod :: Method
        }
    -- fmap changes the errors, and how choices are shown
    """  #63 (line in Coconut source)

    __slots__ = ()  #45 (line in Coconut source)
    _coconut_is_data = True  #45 (line in Coconut source)
    __match_args__ = ('viewName', 'viewContext', 'viewForm', 'viewInput', 'viewErrors', 'viewMethod')  #45 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #45 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #45 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #45 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #45 (line in Coconut source)
    def __eq__(self, other):  #45 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #45 (line in Coconut source)
    def __hash__(self):  #45 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #45 (line in Coconut source)
    if not TYPE_CHECKING:  #45 (line in Coconut source)
        viewName: str  #45 (line in Coconut source)
        viewContext: Path  #45 (line in Coconut source)
        viewForm: Form  #45 (line in Coconut source)
        viewInput: Inputs  #45 (line in Coconut source)
        viewErrors: T.List[(_coconut.typing.Tuple[Path, _coconut_typevar_V_0])]  #45 (line in Coconut source)
        viewMethod: Method  #45 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #45 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #45 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #45 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #45 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #45 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #45 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (viewName, viewContext, viewForm, viewInput, viewErrors, viewMethod,) = _coconut.data_field_getters(6)  #45 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #45 (line in Coconut source)

    def __fmap__(self, func: _coconut.typing.Callable[[_coconut_typevar_V_0], _coconut_typevar_W_0]) -> View[_coconut_typevar_W_0]:  #65 (line in Coconut source)
        return View(  #65 (line in Coconut source)
            self.viewName,  #66 (line in Coconut source)
            self.viewContext,  #67 (line in Coconut source)
            formMapView(func, self.viewForm),  #68 (line in Coconut source)
            self.viewInput,  #69 (line in Coconut source)
            [(path, func(err)) for path, err in self.viewErrors],  #70 (line in Coconut source)
            self.viewMethod)  #71 (line in Coconut source)


    def __show__(self) -> str:  #74 (line in Coconut source)
        return "View " + " ".join(map(show, self))  #74 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('viewName', 'viewContext', 'viewForm', 'viewInput', 'viewErrors', 'viewMethod'))  #74 (line in Coconut source)

@_coconut_tco  #77 (line in Coconut source)
def getForm(name: str, form: Form) -> T.Any:  #77 (line in Coconut source)
    """
    getForm :: Monad m => Text -> Form v m a -> m (View v)
    -- a form that nothing has been sent for yet
    """  #81 (line in Coconut source)
    return _coconut_tail_call_of(fmap)(lambda tree: View(name, (), tree, [], [], Get()), toFormTree(form))  #82 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getForm)  #77 (line in Coconut source)


@_coconut_tco  #85 (line in Coconut source)
def postForm(name: str, form: Form, makeEnv: _coconut.typing.Callable[[FormEncType], T.Any]) -> T.Any:  #85 (line in Coconut source)
    """
    postForm :: Monad m => Text -> Form v m a -> (FormEncType -> m (Env m)) -> m (View v, Maybe a)
    -- a form with what was sent, and its value if that's right
    """  #89 (line in Coconut source)
    return _coconut_tail_call_of((bind))(toFormTree(form), (lambda tree:  #90 (line in Coconut source)
        ((bind)(makeEnv(formTreeEncType(tree)), (lambda env: fmap(  #91 (line in Coconut source)
            _coconut_partial(_posted, name, tree),  #92 (line in Coconut source)
            eval_(Post(), lambda path: env((name, *path)), tree)))))))  #93 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(postForm)  #85 (line in Coconut source)


def _posted(  #98 (line in Coconut source)
    name: str,  #99 (line in Coconut source)
    tree: Form,  #100 (line in Coconut source)
    evaluated: (_coconut.typing.Tuple[Result[T.Any, T.Any], Inputs])) -> (  #101 (line in Coconut source)
    _coconut.typing.Tuple[View[T.Any], Maybe[T.Any]]):  #102 (line in Coconut source)
    _coconut_where_result_0 = evaluated[0]  #107 (line in Coconut source)
    _coconut_where_errs_0 = _coconut_where_result_0.error if (isinstance)(_coconut_where_result_0, Error) else []  #108 (line in Coconut source)


    return (  #103 (line in Coconut source)
        View(name, (), tree, evaluated[1], _coconut_where_errs_0, Post()),  #104 (line in Coconut source)
        nothing if (isinstance)(_coconut_where_result_0, Error) else Just(_coconut_where_result_0.x))  #105 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_posted)  #98 (line in Coconut source)


_coconut_typevar_V_1 = _coconut.typing.TypeVar("_coconut_typevar_V_1", infer_variance=True)  #111 (line in Coconut source)

@_coconut_tco  #115 (line in Coconut source)
def subView(ref: str, view: View[_coconut_typevar_V_1]) -> View[_coconut_typevar_V_1]:  #111 (line in Coconut source)
    """
    subView :: Text -> View v -> View v
    -- the view of a part of the form
    """  #115 (line in Coconut source)
    _coconut_where_path_0 = toPath(ref)  #122 (line in Coconut source)
    _coconut_where_forms_0 = lookupForm(_coconut_where_path_0, view.viewForm)  #123 (line in Coconut source)


    return _coconut_tail_call_of(view._replace)(  #116 (line in Coconut source)
        viewContext=(*view.viewContext, *_coconut_where_path_0),  #117 (line in Coconut source)
        viewForm=_coconut_where_forms_0[0] if _coconut_where_forms_0 else _Missing(f"subView: no such subView: {ref}"),  #118 (line in Coconut source)
        viewInput=_below(_coconut_where_path_0, view.viewInput),  #119 (line in Coconut source)
        viewErrors=_below(_coconut_where_path_0, view.viewErrors))  #120 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(subView)  #111 (line in Coconut source)


def _below(path: Path, xs: T.List[T.Any]) -> T.List[T.Any]:  #126 (line in Coconut source)
    return [(p[len(path):], x) for p, x in xs if p[:len(path)] == path]  #127 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_below)  #126 (line in Coconut source)


_coconut_typevar_V_2 = _coconut.typing.TypeVar("_coconut_typevar_V_2", infer_variance=True)  #130 (line in Coconut source)

def subViews(view: View[_coconut_typevar_V_2]) -> T.List[View[_coconut_typevar_V_2]]:  #130 (line in Coconut source)
    """
    subViews :: View v -> [View v]
    -- the views of the parts right below it that have names
    """  #134 (line in Coconut source)
    return [subView(ref, view) for ref in _refs(view.viewForm)]  #135 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(subViews)  #130 (line in Coconut source)


def _refs(form: Form) -> T.List[str]:  #138 (line in Coconut source)
    _coconut_where_found_0 = getRef(form)  #143 (line in Coconut source)


    return ([_coconut_where_found_0.x,] if  #139 (line in Coconut source)
        (isinstance)(_coconut_where_found_0, Just)  #140 (line in Coconut source)
        else [ref for child in children(form) for ref in _refs(child)])  #141 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_refs)  #138 (line in Coconut source)


def absolutePath(ref: str, view: View[T.Any]) -> Path:  #146 (line in Coconut source)
    """
    absolutePath :: Text -> View v -> Path
    """  #149 (line in Coconut source)
    return (view.viewName, *view.viewContext, *toPath(ref))  #150 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(absolutePath)  #146 (line in Coconut source)


@_coconut_tco  #153 (line in Coconut source)
def absoluteRef(ref: str, view: View[T.Any]) -> str:  #153 (line in Coconut source)
    """
    absoluteRef :: Text -> View v -> Text
    -- the name that an element has in the page
    """  #157 (line in Coconut source)
    return _coconut_tail_call_of(fromPath)(absolutePath(ref, view))  #158 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(absoluteRef)  #153 (line in Coconut source)


@_coconut_tco  #161 (line in Coconut source)
def viewEncType(view: View[T.Any]) -> FormEncType:  #161 (line in Coconut source)
    """
    viewEncType :: View v -> FormEncType
    """  #164 (line in Coconut source)
    return _coconut_tail_call_of(formTreeEncType)(view.viewForm)  #165 (line in Coconut source)


# What's in a field:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(viewEncType)  #161 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #171 (line in Coconut source)

@_coconut_tco  #172 (line in Coconut source)
def _input(kind: T.Any, ref: str, view: View[T.Any], use: _coconut.typing.Callable[[Field, T.Any], _coconut_typevar_A_0]) -> _coconut_typevar_A_0:  #171 (line in Coconut source)
    """Uses a field and its value, which has to be of one kind."""  #172 (line in Coconut source)
    _coconut_where_path_1 = toPath(ref)  #178 (line in Coconut source)
    _coconut_where_field_0 = queryField(_coconut_where_path_1, view.viewForm)  #179 (line in Coconut source)
    _coconut_where_given_0 = [sent for p, sent in view.viewInput if p == _coconut_where_path_1]  #180 (line in Coconut source)


    if (isinstance)(_coconut_where_field_0, kind):  #175 (line in Coconut source)
        return _coconut_tail_call_of(use)(_coconut_where_field_0, evalField(view.viewMethod, _coconut_where_given_0, _coconut_where_field_0))  #174 (line in Coconut source)
    return _coconut_tail_call_of(error)(f"{ref}: expected {kind.__name__}, but got: ({show(_coconut_where_field_0)})")  #176 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_input)  #171 (line in Coconut source)


@_coconut_tco  #183 (line in Coconut source)
def fieldInputText(ref: str, view: View[T.Any]) -> str:  #183 (line in Coconut source)
    """
    fieldInputText :: Text -> View v -> Text
    """  #186 (line in Coconut source)
    return _coconut_tail_call_of(_input)(Text, ref, view, lambda _, s: s)  #187 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fieldInputText)  #183 (line in Coconut source)


_coconut_typevar_V_3 = _coconut.typing.TypeVar("_coconut_typevar_V_3", infer_variance=True)  #190 (line in Coconut source)

def fieldInputChoice(ref: str, view: View[_coconut_typevar_V_3]) -> T.List[(_coconut.typing.Tuple[str, _coconut_typevar_V_3, bool])]:  #190 (line in Coconut source)
    """
    fieldInputChoice :: Text -> View v -> [(Text, v, Bool)]
    -- each choice's name, how it's shown, and whether it's chosen
    """  #194 (line in Coconut source)
    return [item for _, items in fieldInputChoiceGroup(ref, view) for item in items]  #195 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fieldInputChoice)  #190 (line in Coconut source)


_coconut_typevar_V_4 = _coconut.typing.TypeVar("_coconut_typevar_V_4", infer_variance=True)  #198 (line in Coconut source)

@_coconut_tco  #204 (line in Coconut source)
def fieldInputChoiceGroup(  #198 (line in Coconut source)
    ref: str,  #199 (line in Coconut source)
    view: View[_coconut_typevar_V_4]) -> T.List[(_coconut.typing.Tuple[str, T.List[(_coconut.typing.Tuple[str, _coconut_typevar_V_4, bool])]])]:  #200 (line in Coconut source)
    """
    fieldInputChoiceGroup :: Text -> View v -> [(Text, [(Text, v, Bool)])]
    """  #204 (line in Coconut source)
    return _coconut_tail_call_of(_input)(Choice, ref, view, lambda field, found: _marked(  #205 (line in Coconut source)
        T.cast(Choice, field).groups, {i for _, i in found}))  #206 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fieldInputChoiceGroup)  #198 (line in Coconut source)


def _marked(  #210 (line in Coconut source)
    groups: Groups,  #211 (line in Coconut source)
    chosen: T.AbstractSet[int]) -> T.List[(_coconut.typing.Tuple[str, T.List[(_coconut.typing.Tuple[str, T.Any, bool])]])]:  #212 (line in Coconut source)
    _coconut_where_starts_0 = scan((_coconut.operator.add), [len(items) for _, items in groups], 0)  #221 (line in Coconut source)


    return [  #214 (line in Coconut source)
        (group, [  #215 (line in Coconut source)
            (name, shown, start + i in chosen)  #216 (line in Coconut source)
            for i, (name, (_, shown)) in enumerate(items)])  #217 (line in Coconut source)
        for (group, items), start in zip(groups, _coconut_where_starts_0)]  #219 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_marked)  #210 (line in Coconut source)


@_coconut_tco  #224 (line in Coconut source)
def fieldInputBool(ref: str, view: View[T.Any]) -> bool:  #224 (line in Coconut source)
    """
    fieldInputBool :: Text -> View v -> Bool
    """  #227 (line in Coconut source)
    return _coconut_tail_call_of(_input)(Bool, ref, view, lambda _, b: b)  #228 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fieldInputBool)  #224 (line in Coconut source)


@_coconut_tco  #231 (line in Coconut source)
def fieldInputFile(ref: str, view: View[T.Any]) -> T.List[str]:  #231 (line in Coconut source)
    """
    fieldInputFile :: Text -> View v -> [FilePath]
    """  #234 (line in Coconut source)
    return _coconut_tail_call_of(_input)(File, ref, view, lambda _, paths: paths)  #235 (line in Coconut source)


# Lists:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fieldInputFile)  #231 (line in Coconut source)


_coconut_typevar_V_5 = _coconut.typing.TypeVar("_coconut_typevar_V_5", infer_variance=True)  #241 (line in Coconut source)

def listSubViews(ref: str, view: View[_coconut_typevar_V_5]) -> T.List[View[_coconut_typevar_V_5]]:  #241 (line in Coconut source)
    """
    listSubViews :: Text -> View v -> [View v]
    -- the views of the items of a listOf
    """  #245 (line in Coconut source)
    return [  #246 (line in Coconut source)
        makeListSubView(ref, i, view)  #247 (line in Coconut source)
        for i in parseIndices(fieldInputText(fromPath((*toPath(ref), indicesRef)), view))]  #248 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(listSubViews)  #241 (line in Coconut source)


_coconut_typevar_V_6 = _coconut.typing.TypeVar("_coconut_typevar_V_6", infer_variance=True)  #252 (line in Coconut source)

@_coconut_tco  #257 (line in Coconut source)
def makeListSubView(ref: str, i: int, view: View[_coconut_typevar_V_6]) -> View[_coconut_typevar_V_6]:  #252 (line in Coconut source)
    """
    makeListSubView :: Text -> Int -> View v -> View v
    -- the view of one, also of one that isn't there yet, for a page that can
    --  add some
    """  #257 (line in Coconut source)
    return _coconut_tail_call_of(subView(fromPath((*toPath(ref), str(i))), view)._replace)(  #258 (line in Coconut source)
        viewForm=itemOf(lookupList(toPath(ref), view.viewForm), i))  #259 (line in Coconut source)


# Errors:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(makeListSubView)  #252 (line in Coconut source)


_coconut_typevar_V_7 = _coconut.typing.TypeVar("_coconut_typevar_V_7", infer_variance=True)  #266 (line in Coconut source)

def errors(ref: str, view: View[_coconut_typevar_V_7]) -> T.List[_coconut_typevar_V_7]:  #266 (line in Coconut source)
    """
    errors :: Text -> View v -> [v]
    -- what's wrong with just this part
    """  #270 (line in Coconut source)
    return [err for path, err in view.viewErrors if path == toPath(ref)]  #271 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(errors)  #266 (line in Coconut source)


_coconut_typevar_V_8 = _coconut.typing.TypeVar("_coconut_typevar_V_8", infer_variance=True)  #274 (line in Coconut source)

def childErrors(ref: str, view: View[_coconut_typevar_V_8]) -> T.List[_coconut_typevar_V_8]:  #274 (line in Coconut source)
    """
    childErrors :: Text -> View v -> [v]
    -- what's wrong with this part, or anything in it; "" is the whole view
    """  #278 (line in Coconut source)
    return [err for _, err in _below(toPath(ref), view.viewErrors)]  #279 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(childErrors)  #274 (line in Coconut source)


def viewDisabled(ref: str, view: View[T.Any]) -> bool:  #282 (line in Coconut source)
    """
    viewDisabled :: Text -> View v -> Bool
    """  #285 (line in Coconut source)
    return any(  #286 (line in Coconut source)
        (Disabled() in metadata  #287 (line in Coconut source)
        for _, metadata in lookupFormMetadata(toPath(ref), view.viewForm)))  #288 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(viewDisabled)  #282 (line in Coconut source)


@_coconut_tco  #292 (line in Coconut source)
def debugViewPaths(view: View[T.Any]) -> T.List[Path]:  #292 (line in Coconut source)
    """
    debugViewPaths :: Monoid v => View v -> [Path]
    """  #295 (line in Coconut source)
    return _coconut_tail_call_of(debugFormPaths)(view.viewForm)  #296 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(debugViewPaths)  #292 (line in Coconut source)


__all__ = [  #299 (line in Coconut source)
    "View",  #300 (line in Coconut source)
    "getForm",  #301 (line in Coconut source)
    "postForm",  #302 (line in Coconut source)
    "subView",  #303 (line in Coconut source)
    "subViews",  #304 (line in Coconut source)
    "absolutePath",  #305 (line in Coconut source)
    "absoluteRef",  #306 (line in Coconut source)
    "viewEncType",  #307 (line in Coconut source)
    "fieldInputText",  #308 (line in Coconut source)
    "fieldInputChoice",  #309 (line in Coconut source)
    "fieldInputChoiceGroup",  #310 (line in Coconut source)
    "fieldInputBool",  #311 (line in Coconut source)
    "fieldInputFile",  #312 (line in Coconut source)
    "listSubViews",  #313 (line in Coconut source)
    "makeListSubView",  #314 (line in Coconut source)
    "errors",  #315 (line in Coconut source)
    "childErrors",  #316 (line in Coconut source)
    "viewDisabled",  #317 (line in Coconut source)
    "debugViewPaths"]  #318 (line in Coconut source)
